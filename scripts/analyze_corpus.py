#!/usr/bin/env python3
"""
Empirical corpus audit across all published Living Wiki Library Parquet packs.

Measures:
  1. Corpus overview (rows, raw bytes, Parquet bytes, page types: redirects, broken redirects, stubs, meta/tags)
  2. Article length distribution (count share vs byte share, Gini/top-K concentration, mega-article taxonomy)
  3. Cross-subwiki exact & near-duplicate overlap (exact normalized body hashes + shared >=200B paragraphs)
  4. Multilingual wiki family footprint (N distinct subwikis vs family/lang hierarchy)
  5. Within-article byte breakdown (YAML frontmatter, redundant [[subwiki/X|X]] link prefixes,
     URLs, tables, callouts, code blocks, and normalized section headings like References/External links/See also)
  6. Repeated-block / template transclusion opportunity (blocks/callouts/tables occurring >=5, >=20, >=100 times)
  7. Empirical Zstd compression experiment (before vs after slim frontmatter + bare links + template transclusion)
"""

import argparse
import hashlib
import json
import re
import time
from collections import Counter, defaultdict
from pathlib import Path

import pyarrow.parquet as pq
import zstandard as zstd


FM_RE = re.compile(r"^---\n(.*?)\n---\n?", re.DOTALL)
HEADING_RE = re.compile(r"(?m)^(#{2,4})\s+(.+?)\s*$")
WIKILINK_RE = re.compile(r"\[\[([^\]|]+)(?:\|([^\]]+))?\]\]")
URL_RE = re.compile(r"https?://[^\s\])>\"']+")
CODE_BLOCK_RE = re.compile(r"```.*?```", re.DOTALL)
CALLOUT_RE = re.compile(r"(?m)(^>\s*\[!([a-zA-Z0-9_-]+)\][^\n]*(?:\n>[^\n]*)*)")
TABLE_RE = re.compile(r"(?m)(^\|[^\n]+\|\n\|[\s:|-]+\|(?:\n\|[^\n]+\|)*)")

# Multilingual heading normalization buckets for low-novelty / apparatus sections
HEADING_BUCKETS = {
    "references_notes": {
        "references", "notes", "footnotes", "citations", "sources", "notes and references",
        "references and notes", "références", "notes et références", "sources", "bibliographie",
        "referencias", "notas", "notas y referencias", "fuentes", "referanser", "noter", "kilder",
        "quellen", "einzelnachweise", "anmerkungen", "fußnoten", "belege",
        "note", "fonti", "riferimenti", "bibliografia",
        "примечания", "источники", "ссылки и примечания", "сноски",
        "heimildir", "tilvísanir", "marejeo", "tanbihi", "vire", "referències", "referências",
        "przypisy", "źródła", "biblio", "kjelder", "referanser og noter", "erreferentziak",
        "notak", "参考文献", "脚注", "出典", "参考資料", "參考資料", "注釋",
    },
    "external_links": {
        "external links", "links", "web links", "websites", "useful links",
        "liens externes", "voir aussi / liens externes", "weblinks", "externe links",
        "enlaces externos", "eksterne lenker", "eksterne lenkjer", "collegamenti esterni",
        "внешние ссылки", "ссылки", "tenglar", "ytri tenglar", "viungo vya nje",
        "ligações externas", "enllaços externs", "kanpo estekak", "linki zewnętrzne",
        "外部リンク", "外部連結", "外部链接",
    },
    "see_also": {
        "see also", "related articles", "related pages", "related topics", "related",
        "voir aussi", "articles connexes", "siehe auch", "véase también", "ver también",
        "se også", "sjå òg", "voci correlate", "см. также", "смотрите также",
        "sjá einnig", "tazama pia", "veja também", "ver também", "vegeu també",
        "ikus, gainera", "zobacz też", "関連項目", "參見", "参见", "bot-suggested topics",
    },
    "further_reading_biblio": {
        "further reading", "bibliography", "literature", "literatur", "litteratur",
        "bibliografía", "bibliografia", "bibliographie", "литература", "leseforlag",
        "readings", "recommended reading", "books",
    },
    "gallery_media": {
        "gallery", "images", "photos", "pictures", "media", "galerie", "galería",
        "galleria", "galleri", "галерея", "myndasafn", "galeria",
    },
    "navigation_index_meta": {
        "navigation", "contents", "table of contents", "index", "categories",
        "templates", "portals", "other languages", "interwiki", "meta", "history",
    },
    "travel_listings_boilerplate": {
        "get in", "get around", "see", "do", "buy", "eat", "drink", "sleep", "connect",
        "go next", "stay safe", "understand", "cope", "respect",
        "aller", "circuler", "voir", "faire", "acheter", "manger", "boire", "se loger",
        "comprendre", "sécurité", "aux environs",
        "come arrivare", "come spostarsi", "cosa vedere", "cosa fare", "acquisti", "dove mangiare", "dove alloggiare",
        "понять", "как добраться", "транспорт", "достопримечательности", "чем заняться", "покупки", "еда", "ночлег",
        "着く", "動く", "観る", "遊ぶ", "買う", "食べる", "飲む", "泊まる", "分かる",
    },
}

HEADING_LOOKUP: dict[str, str] = {}
for bucket, names in HEADING_BUCKETS.items():
    for nm in names:
        HEADING_LOOKUP[nm] = bucket


def classify_heading(raw_h: str) -> str:
    h = re.sub(r"\s+", " ", raw_h.strip().lower()).strip(":. -–—")
    # Strip wikilink syntax inside heading if any
    h = re.sub(r"\[\[[^\]|]+\|([^\]]+)\]\]", r"\1", h)
    h = re.sub(r"\[\[([^\]]+)\]\]", r"\1", h)
    return HEADING_LOOKUP.get(h, "substantive_other")


def wiki_family(subwiki: str) -> str:
    if subwiki.startswith("vikidia-"):
        return "vikidia"
    if subwiki.endswith("wikivoyage"):
        return "wikivoyage"
    if subwiki.endswith("wikibooks"):
        return "wikibooks"
    if subwiki.endswith("wiktionary"):
        return "wiktionary"
    if subwiki.endswith("wikiversity"):
        return "wikiversity"
    if subwiki.endswith("wiki") and subwiki in ("iswiki", "swwiki", "scowiki", "gdwiki", "fowiki", "mtwiki", "kwwiki"):
        return "wikipedia"
    if subwiki in ("archlinux", "archlinuxcn"):
        return "archlinux"
    if subwiki.endswith("-se"):
        return "stackexchange"
    return subwiki


def length_bucket(b: int) -> str:
    if b < 250:
        return "<250 B"
    if b < 500:
        return "250-500 B"
    if b < 1000:
        return "500 B-1 KB"
    if b < 2000:
        return "1-2 KB"
    if b < 5000:
        return "2-5 KB"
    if b < 15000:
        return "5-15 KB"
    if b < 50000:
        return "15-50 KB"
    if b < 150000:
        return "50-150 KB"
    return ">150 KB"


BUCKET_ORDER = [
    "<250 B", "250-500 B", "500 B-1 KB", "1-2 KB",
    "2-5 KB", "5-15 KB", "15-50 KB", "50-150 KB", ">150 KB",
]


def main():
    ap = argparse.ArgumentParser(description="Analyze Living Wiki Library 5-pack Parquet corpus.")
    ap.add_argument("--pack", action="append", required=True, help="pack_name:parquet_dir")
    ap.add_argument("--out-json", required=True, help="Output JSON report path")
    args = ap.parse_args()

    t0 = time.time()

    total_rows = 0
    total_raw_bytes = 0
    total_pq_bytes = 0

    page_types = Counter()
    page_type_bytes = Counter()
    len_bucket_cnt = Counter()
    len_bucket_bytes = Counter()
    all_article_lengths: list[int] = []

    per_pack = {}
    per_wiki = {}
    family_stats = defaultdict(lambda: {"subwikis": [], "rows": 0, "raw_bytes": 0, "pq_bytes": 0, "langs": set()})

    # Structural byte totals
    fm_bytes_total = 0
    fm_field_bytes = Counter()
    wikilink_total_count = 0
    wikilink_redundant_prefix_bytes = 0
    wikilink_redundant_pipe_bytes = 0
    url_bytes_total = 0
    table_bytes_total = 0
    code_bytes_total = 0
    callout_bytes_total = 0
    callout_kind_bytes = Counter()
    callout_kind_counts = Counter()

    # Section heading byte totals
    section_bucket_bytes = Counter()
    section_bucket_counts = Counter()
    raw_heading_bytes = Counter()
    raw_heading_counts = Counter()
    lead_bytes_total = 0
    body_bytes_total = 0

    # Duplication & template analysis
    # Exact normalized body hash -> list of (subwiki, title, body_len)
    exact_body_seen: dict[str, tuple[str, str, int]] = {}
    exact_dup_cross_pairs = Counter()
    exact_dup_cross_bytes = 0
    exact_dup_cross_count = 0
    exact_dup_within_count = 0
    exact_dup_within_bytes = 0
    exact_dup_samples: list[dict] = []

    # Repeated block / paragraph hashing (blocks >= 100 bytes)
    block_counts = Counter()
    block_bytes_len: dict[str, int] = {}
    block_subwikis: dict[str, set[str]] = defaultdict(set)
    block_sample: dict[str, str] = {}

    # Cross-subwiki paragraph overlap (>= 200 bytes)
    para_first_subwiki: dict[str, str] = {}
    cross_para_pairs = Counter()
    cross_para_bytes = Counter()

    # Top mega-articles
    mega_articles: list[tuple[int, str, str, str]] = []  # (bytes, pack, subwiki, title)
    # Sample pages for empirical Zstd compression test
    zstd_sample_before: list[bytes] = []
    zstd_sample_after_links_fm: list[bytes] = []
    zstd_sample_raw_tuples: list[tuple[str, str, str]] = []  # (subwiki, title, md)

    for spec in args.pack:
        pname, pdir_s = spec.split(":", 1)
        pdir = Path(pdir_s)
        files = sorted(pdir.glob("*.parquet"))
        p_rows = 0
        p_raw = 0
        p_pq = 0

        for fp in files:
            fsize = fp.stat().st_size
            p_pq += fsize
            total_pq_bytes += fsize
            tbl = pq.read_table(fp, columns=["subwiki", "title", "markdown", "language", "license", "bytes"])
            subwikis = tbl["subwiki"].to_pylist()
            titles = tbl["title"].to_pylist()
            mds = tbl["markdown"].to_pylist()
            langs = tbl["language"].to_pylist()
            n = len(titles)
            p_rows += n
            total_rows += n

            w_slug = fp.stem
            w_raw = 0
            w_types = Counter()
            w_lang = ""

            for i in range(n):
                sub = subwikis[i] or w_slug
                title = titles[i] or ""
                md = mds[i] or ""
                if not w_lang and langs[i]:
                    w_lang = langs[i]
                b = len(md.encode("utf-8"))
                w_raw += b
                p_raw += b
                total_raw_bytes += b

                # Frontmatter split
                m_fm = FM_RE.match(md)
                if m_fm:
                    fm_str = m_fm.group(0)
                    fm_inner = m_fm.group(1)
                    body = md[m_fm.end():]
                    fmb = len(fm_str.encode("utf-8"))
                    fm_bytes_total += fmb
                    for ln in fm_inner.splitlines():
                        if ":" in ln and not ln.startswith(" "):
                            k = ln.split(":", 1)[0].strip()
                            fm_field_bytes[k] += len(ln.encode("utf-8")) + 1
                else:
                    fm_inner = ""
                    body = md

                body_b = len(body.encode("utf-8"))
                body_bytes_total += body_b

                # Page type classification
                is_meta = title.startswith(("t:", "d:")) or "/" not in title
                is_broken_redir = "broken-redirect" in fm_inner
                is_redir = (not is_broken_redir) and (
                    "tags: [redirect]" in fm_inner or body.lstrip().lower().startswith(("redirect to [[", "#redirect"))
                )
                if is_meta:
                    ptype = "meta_tag_page"
                elif is_broken_redir:
                    ptype = "broken_redirect"
                elif is_redir:
                    ptype = "redirect"
                elif body_b < 500:
                    ptype = "stub_lt_500B"
                else:
                    ptype = "article_ge_500B"

                page_types[ptype] += 1
                page_type_bytes[ptype] += b
                w_types[ptype] += 1

                lb = length_bucket(b)
                len_bucket_cnt[lb] += 1
                len_bucket_bytes[lb] += b
                all_article_lengths.append(b)

                if b >= 50000:
                    mega_articles.append((b, pname, sub, title))

                # Keep deterministic ~1% sample (every 100th page) for empirical Zstd test
                if (total_rows + i) % 100 == 0 and not is_meta:
                    zstd_sample_raw_tuples.append((sub, title, md))

                if is_meta or is_redir or is_broken_redir:
                    # Still count broken-redirect / redirect boilerplate blocks in repeated blocks!
                    if is_broken_redir:
                        bh = hashlib.blake2b(body.strip().encode("utf-8"), digest_size=12).hexdigest()
                        block_counts[bh] += 1
                        if bh not in block_bytes_len:
                            block_bytes_len[bh] = len(body.strip().encode("utf-8"))
                            block_sample[bh] = body.strip()[:140].replace("\n", " ")
                        block_subwikis[bh].add(sub)
                    continue

                # 1. Redundant wikilink prefix & pipe measurement (fast string guard)
                if "[[" in body:
                    prefix_slash = sub + "/"
                    for m_wl in WIKILINK_RE.finditer(body):
                        wikilink_total_count += 1
                        tgt = m_wl.group(1)
                        disp = m_wl.group(2)
                        if tgt.startswith(prefix_slash):
                            wikilink_redundant_prefix_bytes += len(prefix_slash.encode("utf-8"))
                            bare_tgt = tgt[len(prefix_slash):]
                            if disp is not None and disp == bare_tgt:
                                wikilink_redundant_pipe_bytes += len(disp.encode("utf-8")) + 1
                        elif disp is not None and disp == tgt:
                            wikilink_redundant_pipe_bytes += len(disp.encode("utf-8")) + 1

                # 2 & 3. Single-pass O(N) line scanner for code blocks, callouts, tables, URLs & sections
                if "http" in body:
                    for m_u in URL_RE.finditer(body):
                        url_bytes_total += len(m_u.group(0).encode("utf-8"))

                in_code = False
                in_callout_kind = ""
                cur_sec_bucket = ""
                cur_sec_raw_h = ""
                cur_sec_bytes = 0
                saw_heading = False
                for raw_ln in body.splitlines(True):
                    ln_b = len(raw_ln.encode("utf-8"))
                    s_ln = raw_ln.lstrip()
                    if s_ln.startswith("```"):
                        in_code = not in_code
                        code_bytes_total += ln_b
                    elif in_code:
                        code_bytes_total += ln_b
                    else:
                        if s_ln.startswith("> [!"):
                            end_k = s_ln.find("]", 4)
                            if end_k > 4:
                                in_callout_kind = s_ln[4:end_k].strip().lower()
                                callout_kind_counts[in_callout_kind] += 1
                                callout_kind_bytes[in_callout_kind] += ln_b
                                callout_bytes_total += ln_b
                            else:
                                in_callout_kind = ""
                        elif in_callout_kind and s_ln.startswith(">"):
                            callout_kind_bytes[in_callout_kind] += ln_b
                            callout_bytes_total += ln_b
                        else:
                            in_callout_kind = ""
                            if s_ln.startswith("|") and "|" in s_ln[1:]:
                                table_bytes_total += ln_b

                        if raw_ln.startswith(("## ", "### ", "#### ")):
                            if saw_heading:
                                section_bucket_bytes[cur_sec_bucket] += cur_sec_bytes
                                section_bucket_counts[cur_sec_bucket] += 1
                                if cur_sec_bucket != "substantive_other" or cur_sec_bytes > 500:
                                    raw_heading_bytes[cur_sec_raw_h] += cur_sec_bytes
                                    raw_heading_counts[cur_sec_raw_h] += 1
                            saw_heading = True
                            cur_sec_raw_h = raw_ln.split(" ", 1)[1].strip().lower()[:60]
                            cur_sec_bucket = classify_heading(cur_sec_raw_h)
                            cur_sec_bytes = ln_b
                            continue

                    if saw_heading:
                        cur_sec_bytes += ln_b
                    else:
                        lead_bytes_total += ln_b

                if saw_heading:
                    section_bucket_bytes[cur_sec_bucket] += cur_sec_bytes
                    section_bucket_counts[cur_sec_bucket] += 1
                    if cur_sec_bucket != "substantive_other" or cur_sec_bytes > 500:
                        raw_heading_bytes[cur_sec_raw_h] += cur_sec_bytes
                        raw_heading_counts[cur_sec_raw_h] += 1

                # 4. Exact normalized body duplication (skip tiny <200B bodies)
                if body_b >= 200:
                    norm_body = body.replace(f"[[{sub}/", "[[")
                    norm_body = " ".join(norm_body.split())
                    if len(norm_body) >= 180:
                        eh = hashlib.blake2b(norm_body.encode("utf-8"), digest_size=12).digest()
                        prev = exact_body_seen.get(eh)
                        if prev is None:
                            exact_body_seen[eh] = (sub, title, body_b)
                        else:
                            p_sub, p_title, _ = prev
                            if p_sub == sub:
                                exact_dup_within_count += 1
                                exact_dup_within_bytes += body_b
                            else:
                                exact_dup_cross_count += 1
                                exact_dup_cross_bytes += body_b
                                pair = (p_sub, sub) if p_sub < sub else (sub, p_sub)
                                exact_dup_cross_pairs[f"{pair[0]} <-> {pair[1]}"] += 1
                                if len(exact_dup_samples) < 15:
                                    exact_dup_samples.append({
                                        "a": p_title, "b": title, "bytes": body_b,
                                        "snippet": norm_body[:120],
                                    })

                # 5. Repeated blocks / paragraphs (>= 100 bytes) — store sample only when count >= 2!
                for blk in body.split("\n\n"):
                    sblk = blk.strip()
                    if len(sblk) < 60:
                        continue
                    bl = len(sblk.encode("utf-8"))
                    if bl < 100:
                        continue
                    bh = hashlib.blake2b(sblk.encode("utf-8"), digest_size=12).hexdigest()
                    new_cnt = block_counts[bh] + 1
                    block_counts[bh] = new_cnt
                    if new_cnt == 1:
                        block_bytes_len[bh] = bl
                        if bl >= 200:
                            para_first_subwiki[bh] = sub
                    else:
                        if new_cnt == 2:
                            block_sample[bh] = sblk[:160].replace("\n", " ")
                        block_subwikis[bh].add(sub)
                        if bl >= 200:
                            first_s = para_first_subwiki.get(bh)
                            if first_s is not None and first_s != sub:
                                block_subwikis[bh].add(first_s)
                                pair = (first_s, sub) if first_s < sub else (sub, first_s)
                                pk = f"{pair[0]} <-> {pair[1]}"
                                cross_para_pairs[pk] += 1
                                cross_para_bytes[pk] += bl

            per_wiki[w_slug] = {
                "pack": pname,
                "family": wiki_family(w_slug),
                "language": w_lang,
                "rows": n,
                "raw_bytes": w_raw,
                "pq_bytes": fsize,
                "raw_b_per_row": round(w_raw / max(n, 1), 1),
                "pq_b_per_row": round(fsize / max(n, 1), 1),
                "types": dict(w_types),
            }
            fam = wiki_family(w_slug)
            family_stats[fam]["subwikis"].append(w_slug)
            family_stats[fam]["rows"] += n
            family_stats[fam]["raw_bytes"] += w_raw
            family_stats[fam]["pq_bytes"] += fsize
            if w_lang:
                family_stats[fam]["langs"].add(w_lang)

        per_pack[pname] = {
            "wikis": len(files),
            "rows": p_rows,
            "raw_bytes": p_raw,
            "pq_bytes": p_pq,
            "compression_ratio": round(p_pq / max(p_raw, 1), 4),
        }
        print(f"  scanned {pname}: {len(files)} wikis, {p_rows:,} rows, {p_raw/1e6:.1f} MB raw ({time.time()-t0:.1f}s)", flush=True)

    # Concentration (Lorenz curve)
    all_article_lengths.sort(reverse=True)
    n_all = len(all_article_lengths)
    tot_all = sum(all_article_lengths) or 1
    concentration = {}
    for pct in (0.1, 1, 5, 10, 20, 50):
        k = max(1, int(n_all * pct / 100.0))
        share = sum(all_article_lengths[:k]) / tot_all
        concentration[f"top_{pct}pct_articles"] = {
            "count": k,
            "min_bytes_in_tier": all_article_lengths[k - 1],
            "bytes_share_pct": round(100.0 * share, 2),
        }

    # Repeated-block transclusion savings analysis
    transclude_tiers = {}
    top_repeated_blocks = []
    # Build set of hashes for empirical Zstd test (count >= 10 and bytes >= 120)
    transcludable_hashes: set[str] = set()
    for min_cnt, min_len, label in [
        (5, 100, "ge5_ge100B"),
        (10, 120, "ge10_ge120B"),
        (20, 150, "ge20_ge150B"),
        (100, 100, "ge100_ge100B"),
        (5, 500, "ge5_ge500B"),
    ]:
        n_templates = 0
        total_occ = 0
        gross_bytes = 0
        net_saved = 0
        cross_wiki_templates = 0
        for bh, cnt in block_counts.items():
            bl = block_bytes_len[bh]
            if cnt >= min_cnt and bl >= min_len:
                n_templates += 1
                total_occ += cnt
                gross_bytes += cnt * bl
                # Storing template once + ~28B `![[d:template/t_xxxxxxxx]]` per occurrence
                saved = (cnt - 1) * bl - cnt * 28
                if saved > 0:
                    net_saved += saved
                    if label == "ge10_ge120B":
                        transcludable_hashes.add(bh)
                if len(block_subwikis[bh]) >= 2:
                    cross_wiki_templates += 1
        transclude_tiers[label] = {
            "unique_templates": n_templates,
            "cross_wiki_templates": cross_wiki_templates,
            "total_occurrences": total_occ,
            "gross_bytes": gross_bytes,
            "net_raw_bytes_saved": net_saved,
            "net_raw_pct_of_corpus": round(100.0 * net_saved / max(total_raw_bytes, 1), 2),
        }

    # Top 30 repeated blocks by net raw savings
    ranked_blocks = []
    for bh, cnt in block_counts.items():
        if cnt < 5:
            continue
        bl = block_bytes_len[bh]
        saved = (cnt - 1) * bl - cnt * 28
        if saved > 10000:
            ranked_blocks.append((saved, cnt, bl, sorted(block_subwikis[bh]), block_sample[bh]))
    ranked_blocks.sort(reverse=True)
    for saved, cnt, bl, subs, snip in ranked_blocks[:30]:
        top_repeated_blocks.append({
            "net_saved_bytes": saved,
            "count": cnt,
            "block_bytes": bl,
            "subwikis": subs[:8],
            "n_subwikis": len(subs),
            "snippet": snip,
        })

    # Empirical Zstd-6 compression test (simulating NPK2 128-page blocks) on the 1% sample (~5,000 pages)
    cctx = zstd.ZstdCompressor(level=6)
    sample_orig_raw = 0
    sample_orig_zst = 0
    sample_opt_raw = 0
    sample_opt_zst = 0
    sample_opt_tpl_raw = 0
    sample_opt_tpl_zst = 0

    for bi in range(0, len(zstd_sample_raw_tuples), 128):
        chunk = zstd_sample_raw_tuples[bi : bi + 128]
        orig_buf = []
        opt_buf = []
        opt_tpl_buf = []
        for sub, title, md in chunk:
            orig_buf.append(md)
            # Strip redundant source/license from frontmatter (inherited from d/source/<subwiki>)
            m_fm = FM_RE.match(md)
            if m_fm:
                kept = [
                    ln for ln in m_fm.group(1).splitlines()
                    if not ln.startswith(("source:", "license:"))
                ]
                fm_new = ("---\n" + "\n".join(kept) + "\n---\n") if kept else ""
                body = md[m_fm.end():]
            else:
                fm_new = ""
                body = md
            # Bare internal links: [[sub/Foo|Foo]] -> [[Foo]], [[sub/Foo|Bar]] -> [[Foo|Bar]]
            p_esc = re.escape(sub + "/")
            body_opt = re.sub(
                r"\[\[" + p_esc + r"([^\]|]+)\|([^\]]+)\]\]",
                lambda m: f"[[{m.group(1)}]]" if m.group(1) == m.group(2) else f"[[{m.group(1)}|{m.group(2)}]]",
                body,
            )
            body_opt = re.sub(r"\[\[" + p_esc + r"([^\]|]+)\]\]", r"[[\1]]", body_opt)
            opt_buf.append(fm_new + body_opt)

            # Also apply template transclusion on matching repeated blocks
            blks = body_opt.split("\n\n")
            new_blks = []
            for blk in blks:
                sblk = blk.strip()
                if len(sblk.encode("utf-8")) >= 100:
                    bh = hashlib.blake2b(sblk.encode("utf-8"), digest_size=12).hexdigest()
                    if bh in transcludable_hashes:
                        new_blks.append(f"![[d:template/t_{bh[:10]}]]")
                        continue
                new_blks.append(blk)
            opt_tpl_buf.append(fm_new + "\n\n".join(new_blks))

        b_orig = "\n\x1e\n".join(orig_buf).encode("utf-8")
        b_opt = "\n\x1e\n".join(opt_buf).encode("utf-8")
        b_tpl = "\n\x1e\n".join(opt_tpl_buf).encode("utf-8")
        sample_orig_raw += len(b_orig)
        sample_orig_zst += len(cctx.compress(b_orig))
        sample_opt_raw += len(b_opt)
        sample_opt_zst += len(cctx.compress(b_opt))
        sample_opt_tpl_raw += len(b_tpl)
        sample_opt_tpl_zst += len(cctx.compress(b_tpl))

    # Multi-subwiki families
    multi_families = {}
    for fam, fd in sorted(family_stats.items(), key=lambda kv: -len(kv[1]["subwikis"])):
        if len(fd["subwikis"]) >= 2:
            multi_families[fam] = {
                "n_subwikis": len(fd["subwikis"]),
                "subwikis": sorted(fd["subwikis"]),
                "languages": sorted(fd["langs"]),
                "rows": fd["rows"],
                "raw_bytes": fd["raw_bytes"],
                "pq_bytes": fd["pq_bytes"],
            }

    mega_articles.sort(reverse=True)
    top_mega = [
        {"bytes": b, "pack": p, "subwiki": s, "title": t}
        for b, p, s, t in mega_articles[:35]
    ]

    report = {
        "elapsed_s": round(time.time() - t0, 2),
        "totals": {
            "packs": len(per_pack),
            "wikis": len(per_wiki),
            "rows": total_rows,
            "raw_bytes": total_raw_bytes,
            "pq_bytes": total_pq_bytes,
            "raw_b_per_row": round(total_raw_bytes / max(total_rows, 1), 1),
            "pq_b_per_row": round(total_pq_bytes / max(total_rows, 1), 1),
        },
        "per_pack": per_pack,
        "page_types": {
            k: {
                "count": page_types[k],
                "count_pct": round(100.0 * page_types[k] / max(total_rows, 1), 2),
                "raw_bytes": page_type_bytes[k],
                "bytes_pct": round(100.0 * page_type_bytes[k] / max(total_raw_bytes, 1), 2),
            }
            for k in sorted(page_types.keys(), key=lambda x: -page_type_bytes[x])
        },
        "length_distribution": [
            {
                "bucket": bk,
                "count": len_bucket_cnt[bk],
                "count_pct": round(100.0 * len_bucket_cnt[bk] / max(total_rows, 1), 2),
                "raw_bytes": len_bucket_bytes[bk],
                "bytes_pct": round(100.0 * len_bucket_bytes[bk] / max(total_raw_bytes, 1), 2),
            }
            for bk in BUCKET_ORDER
        ],
        "concentration": concentration,
        "top_mega_articles": top_mega,
        "multilingual_families": multi_families,
        "structural_overhead": {
            "frontmatter_bytes": fm_bytes_total,
            "frontmatter_pct_of_raw": round(100.0 * fm_bytes_total / max(total_raw_bytes, 1), 2),
            "frontmatter_fields": dict(fm_field_bytes.most_common(12)),
            "wikilinks_total": wikilink_total_count,
            "redundant_subwiki_prefix_bytes": wikilink_redundant_prefix_bytes,
            "redundant_pipe_text_bytes": wikilink_redundant_pipe_bytes,
            "redundant_wikilink_total_bytes": wikilink_redundant_prefix_bytes + wikilink_redundant_pipe_bytes,
            "redundant_wikilink_pct_of_raw": round(
                100.0 * (wikilink_redundant_prefix_bytes + wikilink_redundant_pipe_bytes) / max(total_raw_bytes, 1), 2
            ),
            "url_bytes": url_bytes_total,
            "url_pct_of_raw": round(100.0 * url_bytes_total / max(total_raw_bytes, 1), 2),
            "table_bytes": table_bytes_total,
            "table_pct_of_raw": round(100.0 * table_bytes_total / max(total_raw_bytes, 1), 2),
            "code_block_bytes": code_bytes_total,
            "code_block_pct_of_raw": round(100.0 * code_bytes_total / max(total_raw_bytes, 1), 2),
            "callout_bytes": callout_bytes_total,
            "callout_pct_of_raw": round(100.0 * callout_bytes_total / max(total_raw_bytes, 1), 2),
            "callout_kinds": {
                k: {"count": callout_kind_counts[k], "bytes": callout_kind_bytes[k]}
                for k, _ in callout_kind_bytes.most_common(12)
            },
        },
        "section_breakdown": {
            "lead_bytes": lead_bytes_total,
            "lead_pct_of_body": round(100.0 * lead_bytes_total / max(body_bytes_total, 1), 2),
            "buckets": {
                k: {
                    "sections": section_bucket_counts[k],
                    "bytes": section_bucket_bytes[k],
                    "pct_of_body": round(100.0 * section_bucket_bytes[k] / max(body_bytes_total, 1), 2),
                }
                for k, _ in section_bucket_bytes.most_common()
            },
            "top_30_headings_by_bytes": [
                {"heading": h, "sections": raw_heading_counts[h], "bytes": b, "pct_of_body": round(100.0 * b / max(body_bytes_total, 1), 2)}
                for h, b in raw_heading_bytes.most_common(30)
            ],
        },
        "duplication": {
            "exact_dup_cross_subwiki_count": exact_dup_cross_count,
            "exact_dup_cross_subwiki_bytes": exact_dup_cross_bytes,
            "exact_dup_within_subwiki_count": exact_dup_within_count,
            "exact_dup_within_subwiki_bytes": exact_dup_within_bytes,
            "top_cross_exact_pairs": exact_dup_cross_pairs.most_common(15),
            "exact_dup_samples": exact_dup_samples,
            "top_cross_paragraph_pairs_ge200B": [
                {"pair": p, "shared_paragraphs": cnt, "shared_bytes": cross_para_bytes[p]}
                for p, cnt in cross_para_pairs.most_common(20)
            ],
        },
        "template_transclusion": {
            "tiers": transclude_tiers,
            "top_30_repeated_blocks": top_repeated_blocks,
        },
        "empirical_zstd_experiment_1pct_sample": {
            "sample_pages": len(zstd_sample_raw_tuples),
            "orig_raw_bytes": sample_orig_raw,
            "orig_zstd6_bytes": sample_orig_zst,
            "slim_fm_and_bare_links_raw_bytes": sample_opt_raw,
            "slim_fm_and_bare_links_zstd6_bytes": sample_opt_zst,
            "raw_reduction_pct": round(100.0 * (1.0 - sample_opt_raw / max(sample_orig_raw, 1)), 2),
            "zstd6_reduction_pct": round(100.0 * (1.0 - sample_opt_zst / max(sample_orig_zst, 1)), 2),
            "plus_template_transclusion_raw_bytes": sample_opt_tpl_raw,
            "plus_template_transclusion_zstd6_bytes": sample_opt_tpl_zst,
            "plus_tpl_raw_reduction_pct": round(100.0 * (1.0 - sample_opt_tpl_raw / max(sample_orig_raw, 1)), 2),
            "plus_tpl_zstd6_reduction_pct": round(100.0 * (1.0 - sample_opt_tpl_zst / max(sample_orig_zst, 1)), 2),
        },
        "per_wiki_top15_by_raw_bytes": sorted(
            [{"slug": k, **v} for k, v in per_wiki.items()],
            key=lambda x: -x["raw_bytes"],
        )[:15],
        "per_wiki_top15_by_bytes_per_row": sorted(
            [{"slug": k, **v} for k, v in per_wiki.items()],
            key=lambda x: -x["raw_b_per_row"],
        )[:15],
        "per_wiki_all": per_wiki,
    }

    Path(args.out_json).write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Audit complete in {report['elapsed_s']}s -> {args.out_json}")
    print(json.dumps({
        "totals": report["totals"],
        "page_types": report["page_types"],
        "concentration": report["concentration"],
        "structural_overhead": {k: v for k, v in report["structural_overhead"].items() if k != "callout_kinds"},
        "section_buckets": report["section_breakdown"]["buckets"],
        "duplication_summary": {
            "cross_exact_cnt": exact_dup_cross_count,
            "cross_exact_MB": round(exact_dup_cross_bytes / 1e6, 2),
            "within_exact_cnt": exact_dup_within_count,
            "within_exact_MB": round(exact_dup_within_bytes / 1e6, 2),
        },
        "transclusion_tiers": transclude_tiers,
        "zstd_experiment": report["empirical_zstd_experiment_1pct_sample"],
    }, indent=2))


if __name__ == "__main__":
    main()
