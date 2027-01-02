#!/usr/bin/env python3
"""
Build a Concordance topic index and Naiad Cold-Pack (`feat/cold-packs` NPK1) JSONL stream
directly from Living Wiki Library per-wiki Parquet shards.

Outputs (all deterministic, zero live scraping):
  1. concordance_index.parquet  — Cross-wiki topic concordance table (folded_bare_title -> sources[])
  2. concordance_npk.jsonl.gz   — Ready for `naiad cold build` (topic:<folded_bare> JSON records)
  3. cold_pages.jsonl.gz        — Optional full-corpus `{"title","text"}` stream for `naiad cold build`
  4. concordance_stats.json     — Empirical overlap, boilerplate filtering, and size summary

Designed for Step A (metasj/living-wiki-library) -> Step B (Concordance org) federation
and Newpedia v.0 on-the-fly compilation with write-only-on-demand (hot SQLite + cold packs).
"""

import argparse
import gzip
import json
import math
import re
import time
from collections import defaultdict
from pathlib import Path

import pyarrow as pa
import pyarrow.parquet as pq


# Wiki-meta / boilerplate bare titles excluded from cross-wiki topic compilation
# so Newpedia v.0 /<Title> does not merge unrelated wiki homepages or sandboxes.
BOILERPLATE_TITLES = frozenset({
    "main page",
    "index",
    "home",
    "homepage",
    "contents",
    "table of contents",
    "sandbox",
    "help",
    "faq",
    "about",
    "contact",
    "contributing",
    "contribute",
    "community portal",
    "current events",
    "recent changes",
    "welcome",
    "start",
    "sidebar",
    "navigation",
    "template",
    "templates",
    "style guide",
    "rules",
    "guidelines",
    "disclaimer",
    "privacy policy",
    "copyright",
    "license",
    "licensing",
})

_REDIRECT_RE = re.compile(
    r"^\s*(?:#redirect\s+\[\[([^\]]+)\]\]|redirect\s+to\s+\[\[([^\]]+)\]\])",
    re.IGNORECASE,
)
_FM_SPLIT_RE = re.compile(r"^---\n(.*?)\n---\n?", re.DOTALL)
_FORMAT_SUFFIX_RE = re.compile(
    r"(?:-(?:zim|dw|git|xml|ia|hf|parquet|dokuwiki|mediawiki|kiwix|dump))+$",
    re.I,
)


def fold_title(s: str) -> str:
    return re.sub(r"\s+", " ", s.replace("_", " ").strip()).lower()


def extract_brief(markdown: str) -> tuple[str, bool]:
    """Return (first_prose_line_or_empty, is_redirect) mirroring Naiad FORMAT.md ?brief."""
    m_fm = _FM_SPLIT_RE.match(markdown)
    fm = m_fm.group(1) if m_fm else ""
    body = markdown[m_fm.end():] if m_fm else markdown
    if "tags: [redirect]" in fm or "broken-redirect" in fm or _REDIRECT_RE.match(body.lstrip()):
        return "", True
    for raw_line in body.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        if line.startswith(("#", ">", "|", "![[", "![", "```", "---", "***", "[^")):
            continue
        if line.startswith("*") and line.endswith("*") and len(line) < 200:
            continue
        if line.startswith("_") and line.endswith("_") and len(line) < 200:
            continue
        # Strip simple wikilink/markdown noise for compact concordance preview
        clean = re.sub(r"\[\[[^\]|]+\|([^\]]+)\]\]", r"\1", line)
        clean = re.sub(r"\[\[([^\]]+)\]\]", r"\1", clean)
        clean = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", clean)
        return clean[:240], False
    return "", False


def salience_score(byte_len: int) -> float:
    """Matches Naiad mod_subwikis salience: max(0, log10(bytes) - 2)."""
    if byte_len <= 100:
        return 0.0
    return round(max(0.0, math.log10(byte_len) - 2.0), 3)


def main():
    ap = argparse.ArgumentParser(description="Build Concordance index & Naiad cold-pack streams from Parquet shards.")
    ap.add_argument("--parquet-dir", required=True, help="Directory containing per-wiki *.parquet files")
    ap.add_argument("--out-dir", required=True, help="Output directory for concordance artifacts")
    ap.add_argument("--emit-cold-pages", action="store_true", help="Also emit cold_pages.jsonl.gz for `naiad cold build`")
    ap.add_argument("--subwikis", default="", help="Optional comma-separated subwiki filter")
    args = ap.parse_args()

    t0 = time.time()
    pdir = Path(args.parquet_dir)
    out = Path(args.out_dir)
    out.mkdir(parents=True, exist_ok=True)

    allow = {s.strip() for s in args.subwikis.split(",") if s.strip()} if args.subwikis else None
    files = sorted(pdir.glob("*.parquet"))
    if allow:
        files = [f for f in files if f.stem in allow]
    if not files:
        raise SystemExit(f"No parquet files found in {pdir}")

    # topic_key -> list of entry dicts
    topics: dict[str, list[dict]] = defaultdict(list)
    total_rows = 0
    indexed_articles = 0
    skipped_redirects = 0
    skipped_boilerplate = 0
    skipped_meta = 0
    cold_pages_written = 0

    cold_fh = gzip.open(out / "cold_pages.jsonl.gz", "wt", encoding="utf-8", compresslevel=6) if args.emit_cold_pages else None
    global_meta_seen: set[str] = set()
    case_collisions_resolved = 0
    warned_suffixes: set[str] = set()
    try:
        for fp in files:
            if _FORMAT_SUFFIX_RE.search(fp.stem) and fp.stem not in warned_suffixes:
                warned_suffixes.add(fp.stem)
                print(f"[warn] Parquet file '{fp.name}' has a format suffix; expected canonical subwiki slug.", flush=True)
            tbl = pq.read_table(
                fp,
                columns=["subwiki", "title", "markdown", "license", "language", "source_date", "bytes"],
            )
            cols = {c: tbl[c].to_pylist() for c in tbl.column_names}
            n = len(cols["title"])
            total_rows += n
            # Per-file folded dedup for cold_pages.jsonl.gz:
            # MediaWiki is case-sensitive (e.g. `osdev/QEMU` + redirect `osdev/Qemu`), whereas Naiad
            # cold packs index by fold(title). Always keep substantive articles over case-variant redirects.
            per_file_cold: dict[str, tuple[bool, int, str, str]] = {}
            for i in range(n):
                title = cols["title"][i]
                md = cols["markdown"][i]
                brief_line, is_redir = extract_brief(md)
                b = int(cols["bytes"][i] or len(md.encode("utf-8")))

                if cold_fh is not None:
                    ft = fold_title(title)
                    if title.startswith(("t:", "d:")):
                        if ft not in global_meta_seen:
                            global_meta_seen.add(ft)
                            cold_fh.write(json.dumps({"title": title, "text": md}, ensure_ascii=False) + "\n")
                            cold_pages_written += 1
                    else:
                        prev = per_file_cold.get(ft)
                        if prev is None:
                            per_file_cold[ft] = (is_redir, b, title, md)
                        else:
                            case_collisions_resolved += 1
                            prev_redir, prev_b, _, _ = prev
                            # Prefer non-redirect over redirect; among equal kind prefer larger body.
                            if (prev_redir and not is_redir) or (prev_redir == is_redir and b > prev_b):
                                per_file_cold[ft] = (is_redir, b, title, md)

                if "/" not in title or title.startswith(("t:", "d:")):
                    skipped_meta += 1
                    continue
                subwiki = cols["subwiki"][i]
                if _FORMAT_SUFFIX_RE.search(subwiki) and subwiki not in warned_suffixes:
                    warned_suffixes.add(subwiki)
                    print(f"[warn] subwiki '{subwiki}' has a format suffix; expected canonical slug.", flush=True)
                bare = title.split("/", 1)[1]
                key = fold_title(bare)
                if not key or key in BOILERPLATE_TITLES:
                    skipped_boilerplate += 1
                    continue

                if is_redir:
                    skipped_redirects += 1
                    continue

                topics[key].append({
                    "subwiki": subwiki,
                    "title": title,
                    "bare": bare,
                    "lang": cols["language"][i] or "",
                    "license": cols["license"][i] or "",
                    "bytes": b,
                    "salience": salience_score(b),
                    "date": cols["source_date"][i] or "",
                    "brief": brief_line,
                })
                indexed_articles += 1

            if cold_fh is not None:
                for _, _, t_out, md_out in per_file_cold.values():
                    cold_fh.write(json.dumps({"title": t_out, "text": md_out}, ensure_ascii=False) + "\n")
                    cold_pages_written += 1
    finally:
        if cold_fh is not None:
            cold_fh.close()

    # Sort each topic's sources by descending salience then bytes, deduplicating by subwiki (keep largest)
    pq_keys = []
    pq_canonical = []
    pq_n_sources = []
    pq_total_bytes = []
    pq_langs = []
    pq_licenses = []
    pq_sources_json = []

    multi_topics = 0
    hist: dict[int, int] = defaultdict(int)

    npk_path = out / "concordance_npk.jsonl.gz"
    with gzip.open(npk_path, "wt", encoding="utf-8", compresslevel=6) as nfh:
        for key in sorted(topics.keys()):
            by_sub: dict[str, dict] = {}
            for item in topics[key]:
                prev = by_sub.get(item["subwiki"])
                if prev is None or item["bytes"] > prev["bytes"]:
                    by_sub[item["subwiki"]] = item
            ranked = sorted(by_sub.values(), key=lambda x: (-x["salience"], -x["bytes"], x["subwiki"]))
            n_src = len(ranked)
            hist[n_src] += 1
            if n_src >= 2:
                multi_topics += 1

            # Determine Newpedia v.0 default view mode (matching mod_subwikis.go heuristic)
            if n_src == 1:
                mode = "single"
            elif ranked[0]["salience"] >= 4.0 * max(ranked[1]["salience"], 0.01):
                mode = "dominant"
            else:
                mode = "composite"

            payload = {
                "topic": key,
                "canonical": ranked[0]["bare"],
                "mode": mode,
                "sources": ranked,
            }
            payload_str = json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
            # Reserved key prefix inside standard Naiad NPK1 cold packs: zero new binary format needed.
            nfh.write(json.dumps({"title": f"d:concordance/{key}", "text": payload_str}, ensure_ascii=False) + "\n")

            pq_keys.append(key)
            pq_canonical.append(ranked[0]["bare"])
            pq_n_sources.append(n_src)
            pq_total_bytes.append(sum(x["bytes"] for x in ranked))
            pq_langs.append(sorted({x["lang"] for x in ranked if x["lang"]}))
            pq_licenses.append(sorted({x["license"] for x in ranked if x["license"]}))
            pq_sources_json.append(payload_str)

    conc_pq = out / "concordance_index.parquet"
    table = pa.table({
        "folded_topic": pa.array(pq_keys, type=pa.string()),
        "canonical_title": pa.array(pq_canonical, type=pa.string()),
        "n_sources": pa.array(pq_n_sources, type=pa.int32()),
        "total_bytes": pa.array(pq_total_bytes, type=pa.int64()),
        "languages": pa.array(pq_langs, type=pa.list_(pa.string())),
        "licenses": pa.array(pq_licenses, type=pa.list_(pa.string())),
        "sources_json": pa.array(pq_sources_json, type=pa.large_string()),
    })
    pq.write_table(table, conc_pq, compression="zstd", compression_level=6, row_group_size=20000)

    elapsed = round(time.time() - t0, 2)
    stats = {
        "parquet_files": len(files),
        "total_rows_scanned": total_rows,
        "indexed_articles": indexed_articles,
        "skipped_redirects": skipped_redirects,
        "skipped_boilerplate": skipped_boilerplate,
        "skipped_meta": skipped_meta,
        "unique_topics": len(pq_keys),
        "multi_wiki_topics": multi_topics,
        "multi_wiki_pct": round(100.0 * multi_topics / max(len(pq_keys), 1), 2),
        "sources_per_topic_histogram": {str(k): v for k, v in sorted(hist.items())},
        "concordance_parquet_bytes": conc_pq.stat().st_size,
        "concordance_npk_jsonl_gz_bytes": npk_path.stat().st_size,
        "cold_pages_written": cold_pages_written,
        "case_collisions_resolved": case_collisions_resolved,
        "elapsed_s": elapsed,
    }
    (out / "concordance_stats.json").write_text(json.dumps(stats, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(stats, indent=2))


if __name__ == "__main__":
    main()
