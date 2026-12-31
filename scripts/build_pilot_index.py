#!/usr/bin/env python3
"""
Generate a browseable Naiad home dashboard (`index`), per-subwiki root pages (`<slug>`),
and `<slug>/Contents` directory pages (following Naiad FORMAT.md 'Pages under pages')
for manual review of the 10-wiki pilot Naiad SQLite instance.
"""

import argparse
import json
import sqlite3
import subprocess
from pathlib import Path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--db", required=True)
    ap.add_argument("--bench", required=True)
    ap.add_argument("--naiad-bin", required=True)
    ap.add_argument("--stage-dir", required=True)
    ap.add_argument("--title", default="Living Wiki Library — 10-Wiki Pilot Review")
    args = ap.parse_args()

    bench = json.loads(Path(args.bench).read_text(encoding="utf-8"))
    stage = Path(args.stage_dir)
    stage.mkdir(parents=True, exist_ok=True)

    con = sqlite3.connect(args.db)
    total_pages = con.execute("SELECT COUNT(*) FROM pages WHERE deleted=0").fetchone()[0]
    total_links = con.execute("SELECT COUNT(*) FROM links").fetchone()[0]
    total_tags = con.execute("SELECT COUNT(*) FROM tags").fetchone()[0]
    db_mb = Path(args.db).stat().st_size / 1e6

    idx_lines = [
        "---",
        f"title: {args.title}",
        "tags: [pilot, index]",
        "---",
        f"# {args.title}",
        "",
        f"This live **Naiad** instance holds **{total_pages:,} pages**, **{total_links:,} links**, and **{total_tags:,} tags** ({db_mb:.2f} MB SQLite) imported strictly from **{len(bench['pilot_wikis'])} already-archived dumps** across multiple wiki formats — zero live wiki scraping.",
        "",
        "Use the subwiki hubs below (structured using `FORMAT.md` `X` + `X/Contents` hierarchy, global `t:NAME` tags, and `> [!infobox]` callouts), or try live full-text search via `/s/search?q=...` or `/s/recent`.",
        "",
        f"## Imported Subwikis ({len(bench['pilot_wikis'])} Archetypes)",
        "",
        "| Subwiki Hub | Browse | Format | License | Pages |",
        "| :--- | :--- | :--- | :--- | ---: |",
    ]

    spotlight_blocks = []

    for w in bench["pilot_wikis"]:
        if w.get("error"):
            continue
        slug = w["slug"]
        name = w["name"]
        arch = w["archetype"]
        lic = w["license"]
        lang = w.get("language", "")
        st = w.get("stats", {})

        rows = con.execute(
            """
            SELECT p.title, LENGTH(r.text) AS sz
            FROM pages p
            JOIN revisions r ON r.id = p.rev
            WHERE p.deleted = 0
              AND p.title LIKE ?
              AND p.title NOT LIKE '%/tag:%'
            ORDER BY sz DESC
            """,
            (f"{slug}/%",),
        ).fetchall()

        n_pages = len(rows)
        non_redir = [
            (t, sz) for t, sz in rows
            if sz > 350 and not t.endswith("/Contents")
        ]
        picks = non_redir[:6] if non_redir else rows[:6]

        idx_lines.append(
            f"| [[{slug}|{name}]] | [[{slug}/Contents|Contents]] | `{w.get('format', '')}` | `{lic}` | {n_pages:,} |"
        )

        hub_lines = [
            "---",
            f"title: {name}",
            f"license: {lic}",
            "kind: published",
            *([f"language: {lang}"] if lang else []),
            f"source: {w.get('archive_url', '')}",
            f"tags: [pilot, subwiki, {arch}]",
            "---",
            f"# {name}",
            "",
            f"> [!infobox] {name}",
            f"> slug: {slug}",
            f"> archetype: {arch}",
            f"> format: {w.get('format', '')}",
            f"> license: {lic}",
            f"> pages_imported: {n_pages:,}",
            f"> archive_bytes: {w.get('download_bytes', 0):,}",
            f"> convert_seconds: {w.get('convert_s', 0)}",
            f"> naiad_import_seconds: {w.get('naiad_import_s', 0)}",
            "",
            f"- Full directory: [[{slug}/Contents]] ({len(rows):,} articles & redirects)",
            f"- Provenance manifest: [[d:source/{slug}]]",
            f"- Back to overview: [[index|Pilot Review Dashboard]]",
            "",
            "## Spotlight Articles (Largest Converted Pages)",
            "",
        ]
        for t, sz in picks[:12]:
            short = t.split("/", 1)[1] if "/" in t else t
            hub_lines.append(f"- [[{t}|{short}]] ({sz:,} bytes)")
        if st.get("top_unmapped_templates"):
            hub_lines.extend(["", "## Top Unmapped Templates", ""])
            for tname, cnt in st["top_unmapped_templates"]:
                hub_lines.append(f"- `{tname}` ({cnt}×)")
        (stage / f"{slug}.md").write_text("\n".join(hub_lines) + "\n", encoding="utf-8")

        cont_dir = stage / slug
        cont_dir.mkdir(parents=True, exist_ok=True)
        cont_lines = [
            "---",
            f"title: {name} — Contents",
            f"license: {lic}",
            f"tags: [pilot, contents]",
            "---",
            f"# {name} — Contents",
            "",
            f"Back to [[{slug}|{name} Hub]] · [[index|Pilot Review Dashboard]]",
            "",
            f"Showing top {min(len(rows), 250)} of {len(rows):,} pages (sorted by size).",
            "",
            "## Articles & Redirects",
            "",
        ]
        for t, sz in rows[:250]:
            short = t.split("/", 1)[1] if "/" in t else t
            cont_lines.append(f"- [[{t}|{short}]] ({sz:,} B)")
        (cont_dir / "Contents.md").write_text("\n".join(cont_lines) + "\n", encoding="utf-8")

        if picks:
            sample_links = ", ".join(
                f"[[{t}|{t.split('/', 1)[1] if '/' in t else t}]]" for t, _ in picks[:3]
            )
            spotlight_blocks.append(f"- **{name}** ([[{slug}|hub]]): {sample_links}")

    idx_lines.extend([
        "",
        "## Quick Review Spotlights (3 Pages per Source)",
        "",
        *spotlight_blocks,
        "",
    ])

    (stage / "index.md").write_text("\n".join(idx_lines) + "\n", encoding="utf-8")
    con.close()

    proc = subprocess.run(
        [args.naiad_bin, "-db", args.db, "import", str(stage)],
        capture_output=True, text=True, check=True,
    )
    print("Imported pilot navigation pages:", proc.stdout.strip(), proc.stderr.strip())


if __name__ == "__main__":
    main()
