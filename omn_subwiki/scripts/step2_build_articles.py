#!/usr/bin/env python3
"""Step 2 builder: resolve 10 high-level articles per cataloged wiki (12 x 10 = 120),
create new omn/ articles, incorporate perspectives into existing omn/ pages, and
verify >= 50% new articles."""

import json
import re
from collections import defaultdict
from pathlib import Path

from step2_articles_data import NEW_ARTICLES, SELECTIONS

ROOT = Path("/home/antigravity/metasj/wiki-catalog/omn_subwiki")
RAW = ROOT / "raw"
VAULT_OMN = ROOT / "vault" / "omn"


def resolve_selection(by_wiki, wiki_id, regex):
    rx = re.compile(regex, re.I)
    for item in by_wiki[wiki_id]:
        if rx.search(item["title"]):
            return item
    raise RuntimeError(f"Could not match regex {regex!r} in wiki {wiki_id!r}")


def add_perspectives_to_existing(path: Path, entries: list[dict], wiki_names: dict):
    txt = path.read_text(encoding="utf-8")
    # Remove any previously generated perspectives section for idempotency
    marker = "\n## Perspectives from cataloged wikis\n"
    if marker in txt:
        txt = txt.split(marker)[0].rstrip() + "\n"

    # Update frontmatter to include catalog_sources if not present
    if txt.startswith("---\n"):
        end = txt.find("\n---\n", 4)
        if end != -1:
            fm = txt[4:end]
            body = txt[end + 5 :]
            fm_lines = [l for l in fm.splitlines() if not l.startswith("catalog_sources:")]
            wids = sorted({e["wiki_id"] for e in entries})
            fm_lines.append("catalog_sources: [" + ", ".join(wids) + "]")
            txt = "---\n" + "\n".join(fm_lines) + "\n---\n" + body

    sec_lines = ["", "## Perspectives from cataloged wikis", ""]
    for e in entries:
        wname = wiki_names[e["wiki_id"]]
        sec_lines.append(
            f"- **[[d:source/omn-{e['wiki_id']}|{wname}]]** — [{e['source_title']}]({e['source_url']}): {e['note']}"
        )
    sec_lines.append("")

    # Insert before ## Connections if present, else append
    conn_marker = "\n## Connections\n"
    if conn_marker in txt:
        head, tail = txt.split(conn_marker, 1)
        out = head.rstrip() + "\n" + "\n".join(sec_lines) + conn_marker + tail
    else:
        out = txt.rstrip() + "\n" + "\n".join(sec_lines)

    path.write_text(out.rstrip() + "\n", encoding="utf-8")


def render_new_article(slug: str, data: dict, entries: list[dict], wiki_names: dict) -> str:
    tags = ", ".join(data["tags"])
    wids = sorted({e["wiki_id"] for e in entries})
    aliases_yaml = ", ".join(f'"{a}"' for a in data.get("aliases", []))
    lines = [
        "---",
        f'title: "{data["title"]}"',
        "type: concept",
        f'group: "{data["group"]}"',
        "origin: catalog-expansion",
        f"tags: [{tags}]",
        f"aliases: [{aliases_yaml}]",
        f"catalog_sources: [{', '.join(wids)}]",
        "---",
        "",
        f"# {data['title']}",
        "",
        "## Definition",
        "",
        data["definition"],
        "",
        "## Context",
        "",
        data["context"],
        "",
        "## Key ideas",
        "",
    ]
    for idea in data["key_ideas"]:
        lines.append(f"- {idea}")

    lines.extend(["", "## Reference wiki sources", ""])
    for e in entries:
        wname = wiki_names[e["wiki_id"]]
        extra = f" — {e['note']}" if e.get("note") else ""
        lines.append(
            f"- **[[d:source/omn-{e['wiki_id']}|{wname}]]**: [{e['source_title']}]({e['source_url']}){extra}"
        )

    lines.extend(
        [
            "",
            "## Open questions",
            "",
            f"- {data['open_question']}",
            "",
            "## Connections",
            "",
        ]
    )
    for c in data["connections"]:
        lines.append(f"- [[omn/{c}]]")
    lines.append("- [[omn/Contents]]")
    lines.append("- [[omn/union-index|Union Index]]")
    lines.append("")
    return "\n".join(lines)


def main():
    base_manifest = json.loads((RAW / "base_concepts_manifest.json").read_text(encoding="utf-8"))
    base_slugs = {x["slug"] for x in base_manifest}
    meta = json.loads((RAW / "catalog_metadata.json").read_text(encoding="utf-8"))
    wiki_names = {m["id"]: m["name"] for m in meta}

    indices = json.loads((RAW / "catalog_indices.json").read_text(encoding="utf-8"))
    by_wiki = defaultdict(list)
    for item in indices:
        by_wiki[item["wiki_id"]].append(item)

    # Verify 10 selections per catalog wiki
    counts_by_wiki = defaultdict(int)
    resolved = []
    by_slug = defaultdict(list)

    for wiki_id, regex, slug, action_hint, note in SELECTIONS:
        hit = resolve_selection(by_wiki, wiki_id, regex)
        is_base = slug in base_slugs
        status = "incorporated-into-base" if is_base else ("new-article" if action_hint == "new" else "incorporated-into-new")
        rec = {
            "wiki_id": wiki_id,
            "wiki_name": wiki_names[wiki_id],
            "source_title": hit["title"],
            "source_url": hit["url"],
            "target_slug": slug,
            "status": status,
            "note": note or "",
        }
        resolved.append(rec)
        by_slug[slug].append(rec)
        counts_by_wiki[wiki_id] += 1

    # Assert every catalog wiki has exactly 10 selections
    for m in meta:
        wid = m["id"]
        assert counts_by_wiki[wid] == 10, f"Expected 10 for {wid}, got {counts_by_wiki[wid]}"

    # Write brand-new articles and enrich base articles
    new_pages_created = 0
    base_pages_enriched = 0
    for slug, entries in sorted(by_slug.items()):
        target_path = VAULT_OMN / f"{slug}.md"
        if slug in base_slugs:
            assert target_path.exists(), f"Missing base page {target_path}"
            add_perspectives_to_existing(target_path, entries, wiki_names)
            base_pages_enriched += 1
        else:
            assert slug in NEW_ARTICLES, f"Missing NEW_ARTICLES entry for {slug}"
            md = render_new_article(slug, NEW_ARTICLES[slug], entries, wiki_names)
            target_path.write_text(md, encoding="utf-8")
            new_pages_created += 1

    total_selections = len(resolved)
    new_selections = sum(1 for r in resolved if r["status"] == "new-article")
    inc_base_selections = sum(1 for r in resolved if r["status"] == "incorporated-into-base")
    inc_new_selections = sum(1 for r in resolved if r["status"] == "incorporated-into-new")
    pct_new = 100.0 * new_selections / total_selections
    assert pct_new >= 50.0, f"Expected >=50% new articles, got {pct_new:.1f}%"

    # Save audit JSON
    summary = {
        "total_wikis": len(meta),
        "selections_per_wiki": 10,
        "total_selections": total_selections,
        "new_article_selections": new_selections,
        "incorporated_into_base_selections": inc_base_selections,
        "incorporated_into_new_selections": inc_new_selections,
        "distinct_new_pages_created": new_pages_created,
        "distinct_base_pages_enriched": base_pages_enriched,
        "new_percentage": round(pct_new, 1),
        "selections": resolved,
    }
    (RAW / "step2_selections.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")

    # Write omn/catalog-selections.md
    md_lines = [
        "---",
        'title: "Step 2: 10 High-Level Articles per Cataloged Wiki"',
        "type: audit",
        "tags: [omn, catalog, provenance]",
        "---",
        "",
        "# 10 High-Level Articles per Cataloged Wiki",
        "",
        f"Across the **{len(meta)} cataloged wikis** ([[omn/wiki-catalog]]), we selected **10 high-level articles per work** (**{total_selections} total selections**):",
        "",
        f"- **New `omn/` articles created:** {new_pages_created} distinct pages (**{pct_new:.1f}%** of selections, exceeding the >=50% threshold)",
        f"- **Incorporated into existing `concepts/` pages:** {inc_base_selections} selections enriching {base_pages_enriched} base pages",
        f"- **Cross-wiki incorporations into newly created pages:** {inc_new_selections} selections",
        "",
    ]

    by_w_res = defaultdict(list)
    for r in resolved:
        by_w_res[r["wiki_id"]].append(r)

    for m in meta:
        wid = m["id"]
        recs = by_w_res[wid]
        w_new = sum(1 for r in recs if r["status"] == "new-article")
        md_lines.append(f"## [[d:source/omn-{wid}|{m['name']}]] ({w_new}/10 new)")
        md_lines.append("")
        md_lines.append("| # | Source Article | Target `omn/` Page | Action |")
        md_lines.append("| --: | --- | --- | --- |")
        for idx, r in enumerate(recs, 1):
            label = "New article" if r["status"] == "new-article" else (
                "Incorporated (base `concepts/`)" if r["status"] == "incorporated-into-base" else "Incorporated (cross-wiki)"
            )
            md_lines.append(
                f"| {idx} | [{r['source_title']}]({r['source_url']}) | [[omn/{r['target_slug']}]] | {label} |"
            )
        md_lines.append("")

    md_lines.extend(["## Connections", "", "- [[omn|omn/ Subwiki Home]]", "- [[omn/wiki-catalog|Wiki Catalog]]", "- [[omn/union-index|Union Index]]", ""])
    (VAULT_OMN / "catalog-selections.md").write_text("\n".join(md_lines), encoding="utf-8")

    print(f"Step 2 COMPLETE:")
    print(f"  {len(meta)} wikis x 10 = {total_selections} selections")
    print(f"  {new_pages_created} distinct new omn/ pages created ({pct_new:.1f}% new)")
    print(f"  {base_pages_enriched} existing concepts/ pages enriched ({inc_base_selections} selections)")
    print(f"  {inc_new_selections} cross-wiki incorporations into new pages")


if __name__ == "__main__":
    main()
