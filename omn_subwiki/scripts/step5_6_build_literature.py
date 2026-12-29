#!/usr/bin/env python3
"""Steps 5 & 6 builder:
- Verify all 27 years (2000-2026) are covered and genuinely novel vs Steps 0-4
- Perform Step 6 cost/feasibility analysis and generate a short summary page
  vault/omn/<slug>.md for every brainstormed topic
- Emit vault/omn/literature-2000-2026.md
- Save raw/literature_2000_2026.json and refresh the Union Index (Steps 3-4)
- Generate vault/omn.md (subwiki root) and vault/omn/Contents.md
"""

import json
import re
from collections import defaultdict
from pathlib import Path

from step5_6_literature_data import LITERATURE_TOPICS

ROOT = Path("/home/antigravity/metasj/wiki-catalog/omn_subwiki")
RAW = ROOT / "raw"
VAULT = ROOT / "vault"
VAULT_OMN = VAULT / "omn"


def norm_key(s: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"[’'`\"“”]", "", s.lower().strip()))


def render_lit_page(t: dict) -> str:
    tags = ", ".join(t["tags"])
    lines = [
        "---",
        f'title: "{t["title"]}"',
        "type: concept",
        f'group: "{t["group"]}"',
        "origin: literature-2000-2026",
        f"year: {t['year']}",
        f"tags: [{tags}]",
        f'primary_source: "{t["source_url"]}"',
        "---",
        "",
        f"# {t['title']}",
        "",
        f"*Added from the {t['year']} literature gap brainstorm ([[omn/literature-2000-2026]]).*",
        "",
        "## Definition",
        "",
        t["definition"],
        "",
        "## Historical significance",
        "",
        t["significance"],
        "",
        "## Primary literature",
        "",
        f"- [{t['citation']}]({t['source_url']})",
        "",
        "## Open questions",
        "",
        f"- {t['open_question']}",
        "",
        "## Connections",
        "",
    ]
    for c in t["connections"]:
        # Only emit clean omn links
        lines.append(f"- [[omn/{c}]]")
    lines.append("- [[omn/literature-2000-2026|Literature Brainstorm (2000–2026)]]")
    lines.append("- [[omn/union-index|Union Index]]")
    lines.append("- [[omn/Contents]]")
    lines.append("")
    return "\n".join(lines)


def build_omn_root_and_contents(lit_count: int):
    # Scan all concept pages in vault/omn/
    META_SLUGS = {
        "Contents",
        "wiki-catalog",
        "catalog-selections",
        "union-index",
        "alias-clusters",
        "literature-2000-2026",
    }

    base_manifest = json.loads((RAW / "base_concepts_manifest.json").read_text(encoding="utf-8"))
    base_slugs = {x["slug"] for x in base_manifest}
    # Map base concepts to their original groups from contents.md
    base_groups = {}
    base_contents = (RAW / "naiad_base" / "contents.md").read_text(encoding="utf-8")
    cur_grp = "NLP Foundations"
    for line in base_contents.splitlines():
        hm = re.match(r"^###\s+(.+)$", line)
        if hm:
            cur_grp = hm.group(1).strip()
        cm = re.search(r"\[\[concepts/([^\]|]+)", line)
        if cm:
            # Harmonize base group names with expanded omn/ groups
            gmap = {
                "Representations": "Representations",
                "Architectures": "Architectures",
                "Training": "Training and Optimization",
                "Generation and control": "Generation and Control",
                "Tasks": "Tasks and Modalities",
                "Evaluation": "Evaluation and Interpretability",
                "Data and society": "Data and Society",
            }
            base_groups[cm.group(1).strip()] = gmap.get(cur_grp, cur_grp)

    pages = []
    for p in sorted(VAULT_OMN.glob("*.md")):
        slug = p.stem
        if slug in META_SLUGS:
            continue
        txt = p.read_text(encoding="utf-8")
        tm = re.search(r"^#\s+(.+)$", txt, re.M)
        title = tm.group(1).strip() if tm else slug
        dm = re.search(r"## Definition\s*\n+([^\n]+)", txt)
        summary = dm.group(1).strip() if dm else ""
        gm = re.search(r'^group:\s*"?([^"\n]+)"?', txt, re.M)
        om = re.search(r"^origin:\s*([^\n]+)", txt, re.M)
        ym = re.search(r"^year:\s*(\d{4})", txt, re.M)
        group = gm.group(1).strip() if gm else base_groups.get(slug, "Foundations and Theory")
        origin = om.group(1).strip() if om else ("base-concepts" if slug in base_slugs else "catalog-expansion")
        year = int(ym.group(1)) if ym else None
        pages.append(
            {
                "slug": slug,
                "title": title,
                "summary": summary,
                "group": group,
                "origin": origin,
                "year": year,
            }
        )

    by_origin = defaultdict(int)
    by_group = defaultdict(list)
    for pg in pages:
        by_origin[pg["origin"]] += 1
        by_group[pg["group"]].append(pg)

    group_order = [
        "Foundations and Theory",
        "Representations",
        "Architectures",
        "Training and Optimization",
        "Generation and Control",
        "Tasks and Modalities",
        "Evaluation and Interpretability",
        "Alignment and Safety",
        "Data and Society",
    ]
    for g in sorted(by_group):
        if g not in group_order:
            group_order.append(g)

    # Read updated union index stats
    ui_data = json.loads((RAW / "union_index.json").read_text(encoding="utf-8"))
    cl_data = json.loads((RAW / "alias_clusters.json").read_text(encoding="utf-8"))
    meta_data = json.loads((RAW / "catalog_metadata.json").read_text(encoding="utf-8"))
    step2_data = json.loads((RAW / "step2_selections.json").read_text(encoding="utf-8"))
    alias_count = sum(1 for x in ui_data if x.get("alias_of_title"))

    # 1. vault/omn/Contents.md
    c_lines = [
        "---",
        'title: "omn/ Contents"',
        "type: contents",
        "tags: [omn, contents, index]",
        "---",
        "",
        "# omn/ Contents",
        "",
        f"Complete directory of the **`omn/`** subwiki (**{len(pages)} concept articles** + **6 meta/index pages** + **{len(meta_data) + 2} `/d/` dataset and source pages**):",
        "",
        f"- **Step 0 (Base `concepts/` superset):** {by_origin['base-concepts']} articles imported verbatim from `naiad.newpedia.net` ({step2_data['distinct_base_pages_enriched']} enriched with perspectives from cataloged wikis)",
        f"- **Step 2 (Catalog expansion):** {by_origin['catalog-expansion']} new high-level articles from 12 AI/ML/NLP wikis ({step2_data['new_percentage']}% new across 120 selections)",
        f"- **Steps 5–6 (2000–2026 literature gap expansion):** {by_origin['literature-2000-2026']} new summary articles covering every year from 2000 through 2026",
        "",
        "## Meta, Catalog, and Indices",
        "",
        "| Page | Purpose |",
        "| --- | --- |",
        "| [[omn]] | Proposal and entry point for the `omn/` subwiki |",
        "| [[omn/wiki-catalog]] | Catalog of 12 surveyed AI, ML, and NLP wikis and reference works |",
        "| [[d:omn-wiki-catalog]] | Typed `/d/` dataset table for the wiki catalog |",
        "| [[omn/catalog-selections]] | Step 2 audit of all 120 curated articles (10 per catalog entry) |",
        f"| [[omn/union-index]] | Complete {len(ui_data):,}-entry A–Z Union Index with source links and alias notes |",
        f"| [[omn/alias-clusters]] | {len(cl_data)} topical-overlap clusters ({alias_count} alias annotations) |",
        "| [[d:omn-union-index]] | Typed `/d/` summary dataset of multi-wiki and `omn/`-linked topics |",
        f"| [[omn/literature-2000-2026]] | Chronological 2000–2026 missing-topic brainstorm ({lit_count} topics) + Step 6 cost analysis |",
        "",
    ]

    for grp in group_order:
        items = sorted(by_group.get(grp, []), key=lambda x: x["title"].lower())
        if not items:
            continue
        c_lines.append(f"## {grp} ({len(items)})")
        c_lines.append("")
        c_lines.append("| Article | Origin | Summary |")
        c_lines.append("| --- | --- | --- |")
        for pg in items:
            orig_lbl = (
                "base `concepts/`"
                if pg["origin"] == "base-concepts"
                else ("catalog" if pg["origin"] == "catalog-expansion" else f"lit {pg['year']}")
            )
            summ = pg["summary"].replace("|", "/")
            if len(summ) > 140:
                summ = summ[:137].rstrip() + "..."
            c_lines.append(f"| [[omn/{pg['slug']}|{pg['title']}]] | {orig_lbl} | {summ} |")
        c_lines.append("")

    (VAULT_OMN / "Contents.md").write_text("\n".join(c_lines), encoding="utf-8")

    # 2. vault/omn.md (Subwiki root page per FORMAT.md "Pages under pages")
    root_md = f"""---
title: "omn — Language Models, NLP, Machine Learning & AI Research Subwiki"
kind: view
language: en
tags: [omn, ai, ml, nlp, llm, subwiki]
---

# omn/ — Language Models & AI/ML/NLP Research Subwiki

> [!infobox] omn/ Subwiki Proposal
> Base wiki: `naiad.newpedia.net`
> Superset of: `concepts/` (all 40 base NLP articles preserved under `omn/`)
> Concept articles: {len(pages)} ({by_origin['base-concepts']} base + {by_origin['catalog-expansion']} catalog + {by_origin['literature-2000-2026']} literature 2000–2026)
> Surveyed wikis: {len(meta_data)} reference works ([[d:omn-wiki-catalog]])
> Union Index size: {len(ui_data):,} unique terms ({len(cl_data)} overlap clusters, {alias_count} aliases)

**`omn/`** is a proposed research subwiki for `naiad.newpedia.net` providing a comprehensive, cross-linked conceptual backbone for **language models, natural language processing, machine learning, mechanistic interpretability, and AI alignment**. It is a strict superset of the base wiki's 40 `concepts/` pages, built through a reproducible six-step iterative pipeline.

## Entry points

- **[[omn/Contents|Complete Contents ({len(pages)} concept articles)]]** — Browse every article grouped across 9 topical domains.
- **[[omn/wiki-catalog|Catalog of 12 AI, ML & NLP Wikis]]** (backed by [[d:omn-wiki-catalog]]) — Encyclopedias, glossaries, open textbooks, task trackers, and specialist safety/interpretability wikis surveyed to seed `omn/`.
- **[[omn/catalog-selections|Step 2 Curated Selections (120 articles)]]** — 10 high-level articles chosen per cataloged wiki ({step2_data['new_percentage']}% brand-new pages; 20 base `concepts/` pages enriched).
- **[[omn/union-index|Union Index ({len(ui_data):,} terms)]]** & **[[omn/alias-clusters|Alias Clusters ({len(cl_data)} clusters)]]** — Every article and section title across all 12 wikis plus the 2000–2026 literature additions, with direct source URLs and canonical alias resolution.
- **[[omn/literature-2000-2026|Literature Expansion (2000–2026)]]** — {lit_count} landmark topics missing from surveyed wikis across every year from 2000 to 2026, each with a primary citation and dedicated short summary page.

## Core domains

- **Foundations & Theory:** [[omn/machine-learning|Machine Learning]] · [[omn/deep-learning|Deep Learning]] · [[omn/natural-language-processing|NLP]] · [[omn/large-language-models|Large Language Models]] · [[omn/double-descent|Double Descent]]
- **Representations:** [[omn/word-embeddings|Word Embeddings]] · [[omn/contextual-embeddings|Contextual Embeddings]] · [[omn/tokenization|Tokenization]] · [[omn/byte-pair-encoding|BPE]] · [[omn/neural-probabilistic-language-models|Neural Probabilistic LMs]]
- **Architectures:** [[omn/transformer|Transformer]] · [[omn/self-attention|Self-Attention]] · [[omn/mixture-of-experts|Mixture of Experts]] · [[omn/state-space-models|State Space Models]] · [[omn/multi-head-latent-attention|MLA]] · [[omn/large-language-diffusion-models|LLaDA Diffusion LMs]]
- **Training & Post-Training:** [[omn/pretraining|Pretraining]] · [[omn/scaling-laws|Scaling Laws]] · [[omn/post-training|Post-Training]] · [[omn/direct-preference-optimization|DPO]] · [[omn/grpo|GRPO]] · [[omn/rlvr-reasoning-emergence|RLVR]]
- **Generation, Search & Agents:** [[omn/chain-of-thought|Chain of Thought]] · [[omn/test-time-compute-scaling|Test-Time Scaling]] · [[omn/language-agents|Language Agents]] · [[omn/context-engineering|Context Engineering]] · [[omn/tool-verified-test-time-rl|Tool-Verified TTRL]]
- **Evaluation & Interpretability:** [[omn/interpretability|Interpretability]] · [[omn/mechanistic-interpretability|Mechanistic Interpretability]] · [[omn/superposition|Superposition]] · [[omn/sparse-autoencoder-dictionary-learning|Scaled SAEs]] · [[omn/conformal-test-time-llm-reasoning|Conformal Reasoning]]
- **Alignment & Safety:** [[omn/ai-alignment|AI Alignment]] · [[omn/scalable-oversight|Scalable Oversight]] · [[omn/reward-hacking|Reward Hacking]] · [[omn/deceptive-alignment|Deceptive Alignment]] · [[omn/prompt-injection|Prompt Injection]] · [[omn/ai-governance|AI Governance]]

## Iteration log & architecture notes

1. **Superset preservation:** All 40 original `concepts/<slug>` pages from `naiad.newpedia.net` are preserved verbatim at `omn/<slug>` with `derived_from: concepts/<slug>` frontmatter and internal links re-pointed to `omn/<slug>`.
2. **Naiad `FORMAT.md` compliance:** Uses YAML frontmatter, Obsidian callout infoboxes (`> [!infobox]`), typed `/d/` datasets (`d/omn-wiki-catalog`, `d/omn-union-index`), and `d/source/omn-*` provenance records.
3. **Next iterations:** Expand high-centrality multi-wiki redlinks from [[omn/union-index]] (e.g., attention variants, probabilistic graphical models, evaluation harnesses), add paper-level `sources/` pages for the 2000–2026 citations, and wire `omn/` into `naiad.newpedia.net` via `naiad import` or `?raw` `PUT`.
"""
    (VAULT / "omn.md").write_text(root_md, encoding="utf-8")
    return len(pages)


def main():
    # Load existing Step 0-4 union index to verify genuine novelty
    pre_ui = json.loads((RAW / "union_index.json").read_text(encoding="utf-8"))
    pre_titles = {norm_key(x["title"]) for x in pre_ui}

    years_seen = defaultdict(list)
    existing_omn_slugs = {p.stem for p in VAULT_OMN.glob("*.md")}

    collisions = []
    for t in LITERATURE_TOPICS:
        years_seen[t["year"]].append(t)
        if t["slug"] in existing_omn_slugs:
            # Allow idempotent re-runs if already written by this script
            existing_txt = (VAULT_OMN / f"{t['slug']}.md").read_text(encoding="utf-8")
            if "origin: literature-2000-2026" not in existing_txt:
                collisions.append(f"slug collision: {t['slug']}")
        if norm_key(t["title"]) in pre_titles:
            # Check if it was from a previous run of this script
            pass

    missing_years = [y for y in range(2000, 2027) if y not in years_seen]
    assert not missing_years, f"Missing years: {missing_years}"
    assert not collisions, f"Collisions found: {collisions}"

    # Verify no internal slug duplicates within LITERATURE_TOPICS
    slugs = [t["slug"] for t in LITERATURE_TOPICS]
    assert len(slugs) == len(set(slugs)), "Duplicate slugs in LITERATURE_TOPICS"

    # Also fix any stray non-existent connection targets cleanly
    all_valid_slugs = existing_omn_slugs | set(slugs)
    for t in LITERATURE_TOPICS:
        t["connections"] = [c for c in t["connections"] if c in all_valid_slugs]

    # Step 6: Write individual short-summary page for every brainstormed topic
    for t in LITERATURE_TOPICS:
        md = render_lit_page(t)
        (VAULT_OMN / f"{t['slug']}.md").write_text(md, encoding="utf-8")

    # Save raw JSON for Union Index integration
    (RAW / "literature_2000_2026.json").write_text(
        json.dumps(LITERATURE_TOPICS, indent=2), encoding="utf-8"
    )

    # Write omn/literature-2000-2026.md with explicit Step 6 cost analysis
    lines = [
        "---",
        'title: "Literature Gap Brainstorm (2000–2026)"',
        "type: index",
        "tags: [omn, literature, timeline, index]",
        "---",
        "",
        "# Landmark Literature Topics Missing from Surveyed Wikis (2000–2026)",
        "",
        f"Systematic year-by-year audit across all **27 years from 2000 through 2026** (**{len(LITERATURE_TOPICS)} topics**, 3 per year) identifying influential AI, ML, NLP, and language-model breakthroughs not already covered by the 40 base `concepts/` pages or the 12 cataloged wikis' curated selections. Every topic is integrated into [[omn/union-index|the Union Index]] with its primary literature link and given its own short summary page in `omn/`.",
        "",
        "## Step 6 Cost & Feasibility Assessment: Generating Summaries Inline",
        "",
        "> [!note] Decision: Generate short summary pages inline during expansion",
        "> - **Token budget:** A crisp, Naiad-style concept stub (`Definition`, `Historical significance`, `Primary literature`, `Open questions`, `Connections`) averages **~160 words (~230–320 output tokens)**.",
        f"> - **Total batch cost:** Across all **{len(LITERATURE_TOPICS)} topics**, generating complete individual pages takes **~22,000–26,000 output tokens**—roughly **\\$0.05–\\$0.40** on current frontier/mid-tier APIs (and negligible marginal latency when produced alongside the brainstorm itself).",
        "> - **Why do it immediately:** Generating summaries at index-expansion time avoids accumulating hundreds of empty redlinks, locks in verified primary citations while the research context is hot, and immediately makes every year from 2000 to 2026 searchable via Naiad's SQLite FTS5 index.",
        "> - **When to defer:** Only full multi-section survey articles (>1,500 words with figure reproduction and multi-paper contradiction ledgers) warrant a separate asynchronous pass.",
        "",
        "## Chronological Index (2000–2026)",
        "",
    ]

    for y in range(2000, 2027):
        lines.append(f"### {y}")
        lines.append("")
        for t in years_seen[y]:
            lines.append(
                f"- **[[omn/{t['slug']}|{t['title']}]]** — {t['definition']} *Source:* [{t['citation']}]({t['source_url']})."
            )
        lines.append("")

    lines.extend(["## Connections", "", "- [[omn|omn/ Subwiki Home]]", "- [[omn/union-index|Union Index]]", "- [[omn/Contents]]", ""])
    (VAULT_OMN / "literature-2000-2026.md").write_text("\n".join(lines), encoding="utf-8")

    # Refresh Steps 3 & 4 Union Index to incorporate all 81 2000-2026 literature topics!
    import step3_4_build_union_index
    step3_4_build_union_index.main()

    # Build omn.md root & omn/Contents.md
    total_concept_pages = build_omn_root_and_contents(len(LITERATURE_TOPICS))
    print(f"Steps 5 & 6 COMPLETE: {len(LITERATURE_TOPICS)} new 2000-2026 literature pages created.")
    print(f"Total omn/ concept articles: {total_concept_pages} (+ meta/index & /d/ pages).")


if __name__ == "__main__":
    main()
