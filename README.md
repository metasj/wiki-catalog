# wiki-catalog

A unified catalog of **121,400+ public wikis & collaborative knowledge projects** (from `467,500+` linked sources across **15+ wiki engines** and **100+ languages**), split into three SQLite shards (`tier1`, `tier2`, `tier3`). With tools for polite engagement with archives and live sites, license probers, fast risk+noise triage, multi-language/multi-engine discovery, and archive-first multi-format importers.

Designed to be useful both standalone (for WikiTeam archival triage, open-knowledge research, dataset pipelines, and WCP/[`wiki-mcp`](https://github.com/metasj/wiki-mcp) discovery routing), as an ingestion source for [`naiad`](https://github.com/metasj/naiad) vaults, and as a reference for claim extraction for the evidence.guide.

## 3-Shard License & Cleanup Architecture (`v0.3.0`)

Every wiki is scored by a fast, deterministic, versioned **Risk + Noise evaluator** (currently **`risk_noise_eval_v0.1.0`** in [`scripts/risk_noise_eval.py`](scripts/risk_noise_eval.py); see [`CHANGELOG.md`](CHANGELOG.md)). High-risk / noisy entries (`risk_noise_score >= 55`) are suppressed from default searches (`wikis_fts` / `wikis_default`), stripped of outbound links, and recorded only in **`data/suppressed_longlist.jsonl.gz`** for completeness and deduplication.

| Shard | Scope | License Policy | Default Listed | Suppressed Longlist |
| :--- | :--- | :--- | ---: | ---: |
| **`tier1.db`** | **Living Open Library** | Any [free license](https://freedomdefined.org/Definition), including `CC0`, `PD`, `CC BY`, `CC BY-SA 3.0/4.0`, `GFDL` dual, `ODbL`, `MIT`/`GPL` | `87,511` (`10.03 MB` `.jsonl.gz`) | `12,606` |
| **`tier2.db`** | **NC-SA Library** | Non-commercial licenses (`CC BY-NC-SA`, `CC BY-NC`; includes media wikis `nccommons.org` & `openverse.org`, plus `iFixit`, `Moegirlpedia`, `Radiopaedia`). **Zero `-ND` entries.** | `306` (`0.05 MB` `.jsonl.gz`) | `56` |
| **`tier3.db`** | **World Knowledge Catalog ("Longest Now")** | All `-ND` (`CC BY-ND`, `CC BY-NC-ND`); DB-rights restricted (`snl.no`, `lex.dk`); research/university-only; unverified wikis; and copyrighted/proprietary knowledge projects. Tracks cultural snapshots & PD horizons | `18,038` (`1.72 MB` `.jsonl.gz`) | `2,961` |
| **Suppressed Longlist** | **Deduplication Only (No Outbound URLs)** | Flagged risky/spam/empty/defunct items (`default_listed = 0`, excluded from `wikis_fts`) | — | **`15,623`** (`0.23 MB` `.jsonl.gz`) |

See [`schema.sql`](schema.sql), [`CHANGELOG.md`](CHANGELOG.md), and [`data/catalog_summary.json`](data/catalog_summary.json) for per-farm totals, risk+noise telemetry, and rescue priorities for endangered wikis.

## Repository Layout

- `schema.sql` — Shared SQLite + FTS5 schema (`wikis`, `wikis_default`, `wikis_suppressed_longlist`, `wikis_fts`).
- `CHANGELOG.md` — Versioned dataset & evaluator changelog (tracks `risk_noise_eval_v*` runs, global discovery expansions, and pipeline milestones).
- `docs/NEWPEDIA_V0_CONCORDANCE_COORDINATION.md` — Architecture & interface contract uniting Living Wiki Library (Step A → Step B Concordance org), Naiad `NPK2` cold packs / `subwikis`, and Newpedia v.0 on-the-fly view compilation.
- `docs/RFC_BILLION_ARTICLE_REVIEW.md` — Request for Independent Review covering the 582k-article baseline, 10× scaling plan (`6M–10M`), single-level `FAMILY-LANG` + parallel-translation roadmap, and 1B-article bottlenecks.
- `data/` — Default-listed compressed JSONL snapshots (`tier1.jsonl.gz`, `tier2.jsonl.gz`, `tier3.jsonl.gz`), URL-free deduplication longlist (`suppressed_longlist.jsonl.gz`), summary telemetry (`catalog_summary.json`), 4-wave global discovery feeds (`data/discovery/pass*.json.gz`), 9-farm crosscheck (`crosscheck_9_farms.json`), live engagement probe (`probe_sample.json`), ShoutWiki sweep (`shoutwiki_siteinfo_sweep.json`), and pilot/Step A manifests & benchmarks (`pilot_10_*`, `pilot_10_5x_*`, `step_a_*`).
- `scripts/`
  - **Catalog, Global Discovery, Risk+Noise Evaluation & Auditing (engine-agnostic):**
    - `scripts/discover_global_wikis.py` — 4-wave global multi-language & multi-engine discovery pipeline (Wikidata SPARQL, multilingual Wikipedia lists, unmatched Kiwix OPDS ZIMs, IA WikiTeam multi-engine sweep, Meta Interwiki Map, GitHub digital gardens/wikis, Wikimedia Incubator, LocalWiki, and curated global blind-spot cohort).
    - `scripts/risk_noise_eval.py` — Versioned fast composite `risk+noise` scorer (`risk_noise_eval_v0.1.0`).
    - `scripts/build_catalog.py` — Aggregates 27 WikiStats tables, WikiTeam farm lists, Indie Wiki Buddy, Markus-Rost MediaWiki list, Wikibase Cloud Discovery, Kiwix OPDS ZIMs, global discovery feeds (`data/discovery/pass*.json.gz`), and curated knowledge projects.
    - `scripts/probe_engagement.py` — Politely probes `robots.txt`, `agents.md`, `llms.txt`, `siteinfo`/`rightsinfo`, REST API, and Internet Archive `collection:wikiteam`.
    - `scripts/sweep_shoutwiki.py` — Archive-first IA `*-siteinfo.json` + polite live license sweep for ShoutWiki.
  - **Naiad Export, Archive-Only Importers & Concordance / Cold Packs (`FORMAT.md` `ccad675`):**
    - `scripts/export_naiad_sources.py` — Exports default-listed `.jsonl.gz` shards, URL-free `suppressed_longlist.jsonl.gz`, and Naiad `d/source/*.md` pages.
    - `scripts/import_to_naiad.py` — Multiprocessing archive-only importer (`.xml/.bz2/.gz/.zst/.7z`, DokuWiki `.7z`, Kiwix `.zim`, HF Parquet, Git Markdown) outputting atomic per-wiki Zstd-6 Parquet + Naiad SQLite vault & live `naiad serve` benchmark.
    - `scripts/build_concordance_pack.py` — Builds cross-wiki `concordance_index.parquet` and `d:concordance/<folded_topic>` streams for `naiad cold build` (`NPK2`).
    - `scripts/parquet_to_naiad.py` — Materializes a local Naiad SQLite `.db` directly from any subset of per-wiki Parquet shards (`--subwikis`).
    - `scripts/publish_hf.py` — Publishes per-wiki Parquet, Concordance index, `NPK2` cold packs, subwiki charters, `.db.zst`, catalog metadata, and Dataset Card to Hugging Face Hub.
    - `scripts/run_wave.py` — Single-command wave orchestrator (`import_to_naiad.py` → Concordance → `NPK2` cold pack → charters → HF publish).
    - `scripts/analyze_corpus.py` — Empirical corpus audit across published Parquet packs (length concentration, cross-subwiki duplication, section/frontmatter/link overhead, multilingual families, and transclusion ROI).
    - `scripts/generate_charters.py` — Generates canonical `<slug>.md` (`kind: published`) subwiki charters and `d/source/<slug>.md` provenance cards from wave manifests/benchmarks.
    - `scripts/update_hf_card.py` — Builds and uploads the unified multi-pack Hugging Face Dataset Card (`README.md`) across all published Tier 1 packs.
    - `scripts/build_pilot_index.py` — Generates browseable `index`, `<slug>` charters (`kind: published`, `title:`, `language:`), and `<slug>/Contents` navigation pages.
    - `scripts/build_pilot_browser.py` — Builds standalone interactive HTML inspection browsers from live `naiad serve` renders.
    - `scripts/naiad_size_benchmark.py` — Per-archetype Naiad SQLite storage sizing benchmark.

## Published Hugging Face Datasets (Newpedia / Living Wiki Library)

- **[`newpedia/modern-pedias`](https://huggingface.co/datasets/newpedia/modern-pedias)** — Tier 1 modern open wikis (**72 wikis / `582,749` pages** across 5 archive formats & **25 languages**, canonical format-free subwiki slugs), published as **6 modular, independently mountable packs** (`step_a_200k`: 30 wikis / `208,930` pages; `step_b1_ia`: 8 IA-archived MW & DokuWiki / `66,679` pages; `step_b2_kiwix`: 11 Kiwix ZIMs / `73,462` pages; `step_b3_open_zims`: 8 Kiwix ZIMs & Stack Exchange Q&A / `68,841` pages; `step_b4_global_ia`: 7 global IA MediaWikis, Wikimedia Incubator & ru/ja Wikivoyage / `88,853` pages; `step_b5_stem_global`: 8 STEM, Linux, Reference, Hebrew RTL & es/de Wikivoyage / `75,984` pages) with per-wiki Parquet (`494.30 MB`), Concordance topic indexes, `56` `NPK2` cold-pack shards (`746.68 MB`, `1,005,588` entries), subwiki charters, and live multi-pack HTTP `Range` support via [`metasj/naiad#58`](https://github.com/metasj/naiad/pull/58).
- **[`newpedia/vintage-pedias`](https://huggingface.co/datasets/newpedia/vintage-pedias)** — Companion `CC0-1.0` dataset for historical public-domain encyclopedias.

## Quick Start

```bash
# 1. Build all three SQLite shards + catalog_all.db into shards/
python3 scripts/build_catalog.py

# 2. Import Step A (30 archived wikis -> per-wiki Parquet + Naiad vault)
python3 scripts/import_to_naiad.py \
  --manifest data/step_a_manifest.json \
  --naiad-bin /path/to/naiad \
  --work-dir /tmp/naiad_step_a \
  --parquet-dir /tmp/naiad_step_a/parquet \
  --report-out data/step_a_benchmark.json

# 3. Build Concordance topic index & cold-pack streams from Parquet shards
python3 scripts/build_concordance_pack.py \
  --parquet-dir /tmp/naiad_step_a/parquet \
  --out-dir /tmp/naiad_step_a/concordance \
  --emit-cold-pages

# 4. Build sharded Naiad NPK2 cold packs (mountable directly over HTTP Range)
zcat /tmp/naiad_step_a/concordance/cold_pages.jsonl.gz \
     /tmp/naiad_step_a/concordance/concordance_npk.jsonl.gz \
  | naiad cold build -in - -out /tmp/naiad_step_a/cold_packs -shards 16 -block 128 -level better
```

## Companion Repositories

- **[`metasj/wiki-mcp`](https://github.com/metasj/wiki-mcp)** (WCP) — A simple MCP gateway & protocol for agents interacting with Wikimedia and other public wikis.
- **[`metasj/naiad`](https://github.com/metasj/naiad)** — Minimal Markdown/SQLite wiki engine (`Light`, `Spring`, `Stream`, `Rapids`, `feat/cold-packs`).
