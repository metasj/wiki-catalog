#!/usr/bin/env python3
"""
Export catalog shards to:
  1. Compact gzipped JSONL snapshots (for Git-backed versioned archival)
  2. Naiad FORMAT.md-compliant `source:<wiki_id>.md` pages so the catalog itself
     can be opened, browsed, searched, and edited inside Naiad (`./naiad import`).
"""

import argparse
import gzip
import json
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SHARDS_DIR = ROOT / "shards"
DATA_DIR = ROOT / "data"


def export_jsonl_gz(db_path: Path, out_path: Path, top_n: int | None = None):
    conn = sqlite3.connect(str(db_path))
    conn.row_factory = sqlite3.Row
    sql = "SELECT * FROM wikis ORDER BY good_pages DESC, wiki_id ASC"
    if top_n:
        sql += f" LIMIT {int(top_n)}"
    rows = conn.execute(sql).fetchall()

    # Prefetch sources grouped by wiki_id
    src_by_wiki: dict[str, list[dict]] = {}
    for s in conn.execute("SELECT wiki_id, source_type, url, label, format, snapshot_date, size_bytes FROM wiki_sources"):
        src_by_wiki.setdefault(s["wiki_id"], []).append(dict(s))

    count = 0
    with gzip.open(out_path, "wt", encoding="utf-8", compresslevel=9) as gz:
        for r in rows:
            rec = dict(r)
            rec["endangered_reasons"] = json.loads(rec["endangered_reasons"] or "[]")
            rec["engagement"] = json.loads(rec.pop("engagement_json") or "{}")
            rec["sources"] = src_by_wiki.get(rec["wiki_id"], [])
            gz.write(json.dumps(rec, ensure_ascii=False, separators=(",", ":")) + "\n")
            count += 1
    conn.close()
    return count, out_path.stat().st_size


def sanitize_filename(wiki_id: str) -> str:
    return wiki_id.replace("/", "_").replace(":", "_")


def export_naiad_md(db_path: Path, out_dir: Path, limit: int = 200):
    """Export top N entries of a shard as Naiad FORMAT.md `source:<wiki_id>.md` pages."""
    out_dir.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(db_path))
    conn.row_factory = sqlite3.Row
    rows = conn.execute(
        "SELECT * FROM wikis ORDER BY good_pages DESC, wiki_id ASC LIMIT ?",
        (limit,),
    ).fetchall()

    written = 0
    for r in rows:
        wid = r["wiki_id"]
        srcs = conn.execute(
            "SELECT source_type, url, label, format, snapshot_date FROM wiki_sources WHERE wiki_id=? ORDER BY source_type, url",
            (wid,),
        ).fetchall()
        reasons = json.loads(r["endangered_reasons"] or "[]")
        eng = json.loads(r["engagement_json"] or "{}")

        tags = [f"tier:{r['tier']}", f"farm:{r['farm']}", f"engine:{r['engine']}", f"endangered:{r['endangered_level']}"]
        if r["language"]:
            tags.append(f"lang:{r['language']}")

        lines = [
            "---",
            f"source: {r['canonical_url']}",
            f"license: {r['license_spdx']}",
        ]
        if r["wikidata_qid"]:
            lines.append(f"qid: {r['wikidata_qid']}")
        lines.append(f"tags: [{', '.join(tags)}]")
        lines.append("---")
        lines.append(f"# {r['canonical_name']}")
        lines.append("")
        if r["topic"]:
            lines.append(r["topic"])
            lines.append("")
        lines.append(":::infobox")
        lines.append(f"wiki_id: {wid}")
        lines.append(f"tier: {r['tier']}")
        lines.append(f"kind: {r['project_kind']}")
        lines.append(f"engine: {r['engine_version'] or r['engine']}")
        lines.append(f"farm: {r['farm']}")
        lines.append(f"license: {r['license_spdx']} ({r['license_confidence']})")
        lines.append(f"good_pages: {r['good_pages']:,}")
        lines.append(f"total_pages: {r['total_pages']:,}")
        lines.append(f"files: {r['files_count']:,}")
        lines.append(f"endangered: {r['endangered_level']} ({r['endangered_score']}/100, rescue_priority={r['rescue_priority']})")
        lines.append(f"engagement_mode: {r['engagement_mode']}")
        if r["superseded_by"]:
            lines.append(f"superseded_by: [[source:{r['superseded_by']}]]")
        lines.append(":::")
        lines.append("")
        lines.append("## Known Sources & Mirrors")
        for s in srcs:
            fmt = f" (`{s['format']}`)" if s["format"] else ""
            dt = f" — {s['snapshot_date']}" if s["snapshot_date"] else ""
            lines.append(f"- **{s['source_type']}**: [{s['label'] or s['url']}]({s['url']}){fmt}{dt}")
        lines.append("")
        lines.append("## Endangered Status & Archival Priority")
        lines.append(f"- Score: **{r['endangered_score']}/100** (`{r['endangered_level']}`), Rescue priority: **{r['rescue_priority']}**")
        if reasons:
            lines.append(f"- Risk factors: {', '.join(f'`{x}`' for x in reasons)}")
        lines.append("")
        lines.append("## Healthiest Engagement Policy")
        lines.append(f"- Preferred channel: `{r['engagement_mode']}`")
        if eng.get("recommended_rps"):
            lines.append(f"- Recommended rate limit: `{eng['recommended_rps']} req/s`" + (" with `maxlag=5`" if eng.get("use_maxlag") else ""))
        if eng.get("notes"):
            lines.append(f"- Notes: {eng['notes']}")
        if r["tier"] in (2, 3):
            lines.append("")
            lines.append("## Future Public Domain / Cultural Snapshot Readiness")
            lines.append(f"- Cultural snapshot coverage: `{r['cultural_snapshot_status']}`")
            lines.append(f"- Integration readiness: `{r['integration_readiness']}`")
            if r["estimated_pd_year"]:
                lines.append(f"- Estimated PD horizon: `{r['estimated_pd_year']}`")
            if r["pd_horizon_notes"]:
                lines.append(f"- Notes: {r['pd_horizon_notes']}")
        lines.append("")

        fname = f"source:{sanitize_filename(wid)}.md"
        (out_dir / fname).write_text("\n".join(lines), encoding="utf-8")
        written += 1

    conn.close()
    return written


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--naiad-sample", type=int, default=50, help="Export top N pages per shard as Naiad source:*.md files")
    args = ap.parse_args()

    for name in ("tier1", "tier2", "tier3"):
        dbp = SHARDS_DIR / f"{name}.db"
        if not dbp.exists():
            continue
        out_gz = DATA_DIR / f"{name}.jsonl.gz"
        cnt, sz = export_jsonl_gz(dbp, out_gz)
        print(f"Exported {out_gz.name}: {cnt:,} entries ({sz / 1e6:.2f} MB)")
        md_dir = DATA_DIR / "naiad_sample" / name
        nw = export_naiad_md(dbp, md_dir, limit=args.naiad_sample)
        print(f"  Exported {nw} Naiad source:*.md pages -> {md_dir}")


if __name__ == "__main__":
    main()
