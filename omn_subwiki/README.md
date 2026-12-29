# `omn/` Subwiki Proposal & Iterative Builder for `naiad.newpedia.net`

A reproducible, Naiad `FORMAT.md`-compliant **`omn/`** research subwiki on **language models, NLP, machine learning, mechanistic interpretability, and AI alignment**—built as a strict superset of the 40 existing `concepts/` articles on `naiad.newpedia.net`.

## Summary of Iteration 1 Results

| Step | Scope | Deliverable | Key Metrics |
| --- | --- | --- | --- |
| **Step 0** | Existing `concepts/` superset | `vault/omn/<slug>.md` (40 base pages) | 40/40 articles fetched live from `naiad.newpedia.net`, preserved with `derived_from: concepts/<slug>` |
| **Step 1** | AI/ML/NLP wiki & reference catalog | `vault/d/omn-wiki-catalog.md`, `vault/d/source/omn-*.md`, `vault/omn/wiki-catalog.md` | **12 live-verified wikis & reference works** (`3,626` cleaned article/section titles extracted) |
| **Step 2** | 10 high-level articles per catalog entry | `vault/omn/<slug>.md`, `vault/omn/catalog-selections.md` | **120 selections** (12 × 10): **96 distinct new pages (80.0% new, >=50% target met)** + **20 base `concepts/` pages enriched** |
| **Step 3** | Union index of all titles w/ source links | `vault/omn/union-index.md`, `vault/d/omn-union-index.md` | **3,523 unique index entries** (195 multi-wiki terms) with direct clickable source URLs |
| **Step 4** | Topical overlap clustering & aliases | Inline `→ Alias for ...` annotations + `vault/omn/alias-clusters.md` | **164 topical-overlap clusters**, **339 explicit alias annotations** |
| **Step 5** | 2000–2026 missing literature brainstorm | `vault/omn/literature-2000-2026.md` + integrated into `omn/union-index` | **81 landmark topics** (3 per year across all **27 years, 2000–2026**), each with a verified primary source link |
| **Step 6** | Inline summary cost evaluation & pages | 81 dedicated `vault/omn/<slug>.md` pages | Cost analysis confirms ~230–320 output tokens/page (~25k tokens total; <\$0.40) -> all 81 pages generated inline |
| **Verify** | End-to-end Naiad import & link audit | Tested with `naiad -db omn_test.db import vault/` | **238 pages** (`224` `omn` + `14` `d/`), **0 broken `[[omn/...]]` or `[[d:...]]` links**, **2,726 indexed links**, `876 KB` SQLite DB |

## Directory Structure

- `vault/` — Import-ready Naiad Markdown vault (`omn.md`, `omn/*.md`, `d/omn-wiki-catalog.md`, `d/omn-union-index.md`, `d/source/omn-*.md`)
- `scripts/` — Reproducible pipeline scripts (`step0_import_concepts.py` through `step5_6_build_literature.py`)
- `raw/` — Live-fetched snapshots, manifests, and machine-readable JSON indices (`catalog_indices.json`, `union_index.json`, `alias_clusters.json`, `literature_2000_2026.json`)

## Importing into `naiad`

```bash
# Bulk import into a Naiad SQLite wiki database
naiad -db /path/to/wiki.db import omn_subwiki/vault
```

Or push individual pages to a live Naiad server via `PUT /w/<page>?raw` with an access token (per `FORMAT.md`).
