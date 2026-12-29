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
        "title: Living Wiki Library — 10-Wiki Pilot Review",
        "tags: [pilot, index]",
        "---",
        "# Living Wiki Library — 10-Wiki Pilot Review",
        "",
        f"This live **Naiad** instance holds **{total_pages:,} pages**, **{total_links:,} links**, and **{total_tags:,} tags** ({db_mb:.2f} MB SQLite) imported strictly from **10 already-archived dumps** across 5 formats (Wikimedia XML, WikiTeam `.zst`/`.7z`, DokuWiki `.7z`, Kiwix OpenZIM `.zim`, and Hugging Face Parquet) — zero live wiki scraping.",
        "",
        "Use the subwiki hubs below (structured using the latest `FORMAT.md` `X` + `X/Contents` hierarchy), or try live full-text search via `/search?q=water`, `/search?q=planet`, `/search?q=SCP`, `/search?q=Kiel`, or `/recent`.",
        "",
        "## Imported Subwikis (10 Archetypes)",
        "",
        "| Subwiki Hub | Browse | Format | License | Pages |",
        "| :--- | :--- | :--- | :--- | ---: |",
    ]

    spotlight_blocks = []

    for w in bench["pilot_wikis"]:
        slug = w["slug"]
        name = w["name"]
        arch = w["archetype"]
        lic = w["license"]
        st = w.get("stats", {})

        # Query real imported pages for this subwiki (prefer substantive non-tag, non-redirect pages)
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
        cat_rows = con.execute(
            "SELECT title FROM pages WHERE deleted=0 AND title LIKE ? ORDER BY title",
            (f"{slug}/tag:%",),
        ).fetchall()

        n_pages = len(rows) + len(cat_rows)
        # Pick 5 diverse spotlight pages (medium-to-large, readable)
        non_redir = [
            (t, sz) for t, sz in rows
            if sz > 350 and not t.endswith("/Contents")
        ]
        picks = non_redir[:6] if non_redir else rows[:6]

        notes = []
        if st.get("duplicate_page_blocks_deduped"):
            notes.append(f"{st['duplicate_page_blocks_deduped']} dup XML rev blocks deduped")
        if st.get("templates_harmonized"):
            notes.append(f"{st['templates_harmonized']} templates harmonized")
        if st.get("templates_unmapped"):
            notes.append(f"{st['templates_unmapped']} unmapped templates")
        if slug == "zatsugaku":
            notes.append("Japanese CJK; 22 historical 1.15 MB vandalism bombs bypassed")
        if slug == "srnwiki-zim":
            notes.append("Pre-rendered Parsoid HTML (zero template leakage)")
        if slug == "chaosjetzt":
            notes.append("DokuWiki nested `/` namespaces")
        if slug == "scp":
            notes.append("Wikidot syntax via HF Parquet")
        note_str = "; ".join(notes) if notes else "Clean import"

        idx_lines.append(
            f"| [[{slug}|{name}]] | [[{slug}/Contents|Contents]] | `{w.get('format', '')}` | `{lic}` | {n_pages:,} |"
        )

        # Build per-subwiki root hub page `<slug>.md` (FORMAT.md: 'article X is where X/Title starts')
        hub_lines = [
            "---",
            f"title: {name}",
            f"license: {lic}",
            "kind: published",
            f"source: {w.get('archive_url', '')}",
            f"tags: [pilot, subwiki, archetype:{arch}]",
            "---",
            f"# {name}",
            "",
            ":::infobox",
            f"slug: {slug}",
            f"archetype: {arch}",
            f"format: {w.get('format', '')}",
            f"license: {lic}",
            f"pages_imported: {n_pages:,}",
            f"archive_bytes: {w.get('download_bytes', 0):,}",
            f"convert_seconds: {w.get('convert_s', 0)}",
            f"naiad_import_seconds: {w.get('naiad_import_s', 0)}",
            ":::",
            "",
            f"- Full directory: [[{slug}/Contents]] ({len(rows):,} articles & redirects, {len(cat_rows):,} category pages)",
            f"- Provenance manifest: [[source:{slug}]]",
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

        # Build `<slug>/Contents.md`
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
            f"Showing top {min(len(rows), 250)} of {len(rows):,} pages (sorted by size) and {min(len(cat_rows), 100)} of {len(cat_rows):,} category pages.",
            "",
            "## Articles & Redirects",
            "",
        ]
        for t, sz in rows[:250]:
            short = t.split("/", 1)[1] if "/" in t else t
            cont_lines.append(f"- [[{t}|{short}]] ({sz:,} B)")
        if cat_rows:
            cont_lines.extend(["", "## Imported Categories", ""])
            for (ct,) in cat_rows[:100]:
                short = ct.split("/", 1)[1] if "/" in ct else ct
                cont_lines.append(f"- [[{ct}|{short}]]")
        (cont_dir / "Contents.md").write_text("\n".join(cont_lines) + "\n", encoding="utf-8")

        if picks:
            sample_links = ", ".join(
                f"[[{t}|{t.split('/', 1)[1] if '/' in t else t}]]" for t, _ in picks[:3]
            )
            spotlight_blocks.append(f"- **{name}** ([[{slug}|hub]]): {sample_links}")

    idx_lines.extend([
        "",
        "## Quick Review Spotlights (Click to Inspect Conversion Quality)",
        "",
        *spotlight_blocks,
        "",
        "## Stress-Test Edge Cases to Inspect Manually",
        "",
        "- **Harmonized Infoboxes:** [[fex/Goldrush]] (Miraheze), [[omib-tp/How Well Do You Know Your Neighbors?]] (Telepedia), [[spacemally/Venus]] (Fandom)",
        "- **Dangling Redirect (Fandom):** [[spacemally/Main Page]] (correctly triggers Naiad 302 → 404 redlink; inspect raw via `/w/spacemally/Main_Page?raw`)",
        "- **Localized Old English Templates:** [[angwiki/Contents]] (check unmapped `stycce` / `cyþþubox folcstede` vs. prose)",
        "- **CJK Japanese ShoutWiki (Post-Deduplication):** [[zatsugaku/カリニクムの戦い]] (verified `##` headings and zero vandalism bombs)",
        "- **Legacy MW 1.15 (2006 EditThis):** [[supernatural-et/Season 1 Episode Summaries]]",
        "- **DokuWiki Nested Namespaces:** [[chaosjetzt/events/jetzt00 online/aktesplanungspad]]",
        "- **Kiwix ZIM Pre-Rendered HTML:** [[srnwiki-zim/Kaw]] (zero template leakage)",
        "- **Wikidot via HF Parquet:** [[scp/Contents]]",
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
