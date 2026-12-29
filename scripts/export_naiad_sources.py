#!/usr/bin/env python3
"""
Export catalog shards to:
  1. Compact gzipped JSONL snapshots for default-listed wikis (`tier1/2/3.jsonl.gz`)
  2. Minimal deduplication longlist (`suppressed_longlist.jsonl.gz`) for risky/noisy items
     (default_listed = 0) — strictly omitting outbound URLs/mirrors so we don't point people
     to risky/spammy/malware domains while preserving completeness and avoiding duplicate work.
  3. Naiad FORMAT.md (db45034) sample pages (`d/source/<wiki_id>.md`) using Obsidian callout
     `> [!infobox]`, clean global tags, and `copy: no` for Tier 3 external archives.
"""

import argparse
import gzip
import json
import shutil
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SHARDS_DIR = ROOT / "shards"
DATA_DIR = ROOT / "data"


def export_jsonl_gz(db_path: Path, out_path: Path, top_n: int | None = None):
    """Export ONLY default_listed=1 entries for public shard snapshots."""
    conn = sqlite3.connect(str(db_path))
    conn.row_factory = sqlite3.Row
    sql = "SELECT * FROM wikis WHERE default_listed = 1 ORDER BY good_pages DESC, wiki_id ASC"
    if top_n:
        sql += f" LIMIT {int(top_n)}"
    rows = conn.execute(sql).fetchall()

    src_by_wiki: dict[str, list[dict]] = {}
    for s in conn.execute("SELECT wiki_id, source_type, url, label, format, snapshot_date, size_bytes FROM wiki_sources"):
        src_by_wiki.setdefault(s["wiki_id"], []).append(dict(s))

    count = 0
    with gzip.open(out_path, "wt", encoding="utf-8", compresslevel=9) as gz:
        for r in rows:
            rec = dict(r)
            rec["endangered_reasons"] = json.loads(rec["endangered_reasons"] or "[]")
            rec["risk_noise_signals"] = json.loads(rec["risk_noise_signals"] or "[]")
            rec["engagement"] = json.loads(rec.pop("engagement_json") or "{}")
            rec["sources"] = src_by_wiki.get(rec["wiki_id"], [])
            gz.write(json.dumps(rec, ensure_ascii=False, separators=(",", ":")) + "\n")
            count += 1
    conn.close()
    return count, out_path.stat().st_size


def export_suppressed_longlist(all_db: Path, out_path: Path):
    """Export suppressed (default_listed=0) deduplication longlist with NO outbound URLs/mirrors."""
    conn = sqlite3.connect(str(all_db))
    conn.row_factory = sqlite3.Row
    rows = conn.execute(
        """
        SELECT wiki_id, host, tier, farm, risk_noise_score, risk_noise_level,
               risk_noise_signals, risk_noise_eval_version, updated_at
        FROM wikis
        WHERE default_listed = 0
        ORDER BY risk_noise_score DESC, wiki_id ASC
        """
    ).fetchall()
    count = 0
    with gzip.open(out_path, "wt", encoding="utf-8", compresslevel=9) as gz:
        for r in rows:
            rec = dict(r)
            rec["risk_noise_signals"] = json.loads(rec["risk_noise_signals"] or "[]")
            gz.write(json.dumps(rec, ensure_ascii=False, separators=(",", ":")) + "\n")
            count += 1
    conn.close()
    return count, out_path.stat().st_size


def sanitize_filename(wiki_id: str) -> str:
    return wiki_id.replace("/", "_").replace(":", "_")


def export_naiad_md(db_path: Path, out_dir: Path, limit: int = 25):
    """Export top N default-listed entries as Naiad FORMAT.md `d/source/<wiki_id>.md` pages."""
    if out_dir.exists():
        shutil.rmtree(out_dir)
    src_dir = out_dir / "d" / "source"
    src_dir.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(db_path))
    conn.row_factory = sqlite3.Row
    rows = conn.execute(
        "SELECT * FROM wikis WHERE default_listed = 1 ORDER BY good_pages DESC, wiki_id ASC LIMIT ?",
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
        rn_signals = json.loads(r["risk_noise_signals"] or "[]")
        eng = json.loads(r["engagement_json"] or "{}")

        # Latest FORMAT.md (db45034): clean global tag names (no colons)
        tags = [f"tier-{r['tier']}", f"farm-{r['farm']}", f"engine-{r['engine']}", f"risk-{r['risk_noise_level']}"]
        if r["language"]:
            tags.append(f"lang-{r['language']}")

        lines = [
            "---",
            f"title: {r['canonical_name']}",
            f"source: {r['canonical_url']}",
            f"license: {r['license_spdx']}",
        ]
        if r["tier"] == 3:
            lines.append("copy: no")
        if r["language"]:
            lines.append(f"language: {r['language']}")
        if r["wikidata_qid"]:
            lines.append(f"qid: {r['wikidata_qid']}")
        lines.append(f"tags: [{', '.join(tags)}]")
        lines.append("---")
        lines.append(f"# {r['canonical_name']}")
        lines.append("")
        if r["topic"]:
            lines.append(r["topic"])
            lines.append("")
        # Latest FORMAT.md (db45034): Obsidian callout box (`:::infobox` is removed)
        lines.append(f"> [!infobox] {r['canonical_name']}")
        lines.append(f"> wiki_id: {wid}")
        lines.append(f"> tier: {r['tier']}")
        lines.append(f"> kind: {r['project_kind']}")
        lines.append(f"> engine: {r['engine_version'] or r['engine']}")
        lines.append(f"> farm: {r['farm']}")
        lines.append(f"> license: {r['license_spdx']} ({r['license_confidence']})")
        lines.append(f"> good_pages: {r['good_pages']:,}")
        lines.append(f"> total_pages: {r['total_pages']:,}")
        lines.append(f"> files: {r['files_count']:,}")
        lines.append(f"> risk_noise: {r['risk_noise_level']} ({r['risk_noise_score']}/100, {r['risk_noise_eval_version']})")
        lines.append(f"> endangered: {r['endangered_level']} ({r['endangered_score']}/100, rescue_priority={r['rescue_priority']})")
        lines.append(f"> engagement_mode: {r['engagement_mode']}")
        if r["superseded_by"]:
            lines.append(f"> superseded_by: [[d:source/{sanitize_filename(r['superseded_by'])}]]")
        lines.append("")
        lines.append("## Known Sources & Mirrors")
        for s in srcs:
            fmt = f" (`{s['format']}`)" if s["format"] else ""
            dt = f" — {s['snapshot_date']}" if s["snapshot_date"] else ""
            lines.append(f"- **{s['source_type']}**: [{s['label'] or s['url']}]({s['url']}){fmt}{dt}")
        lines.append("")
        lines.append("## Risk + Noise & Endangered Status")
        lines.append(f"- Risk+Noise: **{r['risk_noise_score']}/100** (`{r['risk_noise_level']}`, evaluator `{r['risk_noise_eval_version']}`)")
        if rn_signals:
            lines.append(f"- Risk+Noise signals: {', '.join(f'`{x}`' for x in rn_signals)}")
        lines.append(f"- Endangered: **{r['endangered_score']}/100** (`{r['endangered_level']}`), Rescue priority: **{r['rescue_priority']}**")
        if reasons:
            lines.append(f"- Endangered factors: {', '.join(f'`{x}`' for x in reasons)}")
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

        fname = f"{sanitize_filename(wid)}.md"
        (src_dir / fname).write_text("\n".join(lines), encoding="utf-8")
        written += 1

    conn.close()
    return written


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--naiad-sample", type=int, default=25, help="Export top N default-listed pages per shard as Naiad d/source/*.md files")
    args = ap.parse_args()

    for name in ("tier1", "tier2", "tier3"):
        dbp = SHARDS_DIR / f"{name}.db"
        if not dbp.exists():
            continue
        out_gz = DATA_DIR / f"{name}.jsonl.gz"
        cnt, sz = export_jsonl_gz(dbp, out_gz)
        print(f"Exported {out_gz.name} (default_listed=1): {cnt:,} entries ({sz / 1e6:.2f} MB)")
        md_dir = DATA_DIR / "naiad_sample" / name
        nw = export_naiad_md(dbp, md_dir, limit=args.naiad_sample)
        print(f"  Exported {nw} Naiad d/source/*.md pages -> {md_dir}")

    all_db = SHARDS_DIR / "catalog_all.db"
    if all_db.exists():
        ll_gz = DATA_DIR / "suppressed_longlist.jsonl.gz"
        cnt, sz = export_suppressed_longlist(all_db, ll_gz)
        print(f"Exported {ll_gz.name} (default_listed=0, no outbound URLs): {cnt:,} entries ({sz / 1e6:.2f} MB)")


if __name__ == "__main__":
    main()
