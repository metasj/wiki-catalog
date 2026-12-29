# wiki-catalog

A unified catalog of **115,000+ public wikis & collaborative knowledge projects** (from `500,000` linked sources), split into three SQLite shards (`tier1`, `tier2`, `tier3`). With tools for polite engagement with archives and live sites, license probers, fast risk+noise triage, and archive-first multi-format importers.

Designed to be useful both standalone (for WikiTeam archival triage, open-knowledge research, dataset pipelines, and WCP/[`wiki-mcp`](https://github.com/metasj/wiki-mcp) discovery routing), as an ingestion source for [`naiad`](https://github.com/metasj/naiad) vaults, and as a reference for claim extraction for the evidence.guide.

## 3-Shard License & Cleanup Architecture

Every wiki is scored by a fast, deterministic, versioned **Risk + Noise evaluator** (currently **`risk_noise_eval_v0.1.0`** in [`scripts/risk_noise_eval.py`](scripts/risk_noise_eval.py); see [`CHANGELOG.md`](CHANGELOG.md)). High-risk / noisy entries (`risk_noise_score >= 55`) are suppressed from default searches (`wikis_fts` / `wikis_default`), stripped of outbound links, and recorded only in **`data/suppressed_longlist.jsonl.gz`** for completeness and deduplication.

| Shard | Scope | License Policy | Default Listed | Suppressed Longlist |
| :--- | :--- | :--- | ---: | ---: |
| **`tier1.db`** | **Living Open Library** | Any [free license](https://freedomdefined.org/Definition), including `CC0`, `PD`, `CC BY`, `CC BY-SA 3.0/4.0`, `GFDL` dual, `ODbL` | `84,764` (`9.73 MB` `.jsonl.gz`) | `12,562` |
| **`tier2.db`** | **NC-SA Library** | Non-commercial licenses (`CC BY-NC-SA`, `CC BY-NC`; includes media wikis `nccommons.org` & `openverse.org`). **Zero `-ND` entries.** | `214` (`0.03 MB` `.jsonl.gz`) | `56` |
| **`tier3.db`** | **World Knowledge Catalog ("Longest Now")** | All `-ND` (`CC BY-ND`, `CC BY-NC-ND`); works licensed for research or university use only; unverified wikis; and copyrighted or proprietary knowledge projects. Tracks cultural snapshots & PD horizons | `15,495` (`1.34 MB` `.jsonl.gz`) | `2,935` |
| **Suppressed Longlist** | **Deduplication Only (No Outbound URLs)** | Flagged risky/spam/empty/defunct items (`default_listed = 0`, excluded from `wikis_fts`) | — | **`15,553`** (`0.23 MB` `.jsonl.gz`) |

See [`schema.sql`](schema.sql), [`CHANGELOG.md`](CHANGELOG.md), and [`data/catalog_summary.json`](data/catalog_summary.json) for per-farm totals, risk+noise telemetry, and rescue priorities for endangered wikis.

## Repository Layout

- `schema.sql` — Shared SQLite + FTS5 schema (`wikis`, `wikis_default`, `wikis_suppressed_longlist`, `wikis_fts`).
- `CHANGELOG.md` — Versioned dataset & evaluator changelog (tracks `risk_noise_eval_v*` runs and counts).
- `data/` — Default-listed compressed JSONL snapshots (`tier1.jsonl.gz`, `tier2.jsonl.gz`, `tier3.jsonl.gz`), URL-free deduplication longlist (`suppressed_longlist.jsonl.gz`), summary telemetry (`catalog_summary.json`), 9-farm crosscheck (`crosscheck_9_farms.json`), live engagement probe (`probe_sample.json`), ShoutWiki sweep (`shoutwiki_siteinfo_sweep.json`), and 10-wiki pilot manifest/benchmark (`pilot_10_manifest.json`, `pilot_10_benchmark.json`).
- `scripts/`
  - **Catalog, Risk+Noise Evaluation & Auditing (engine-agnostic):**
    - `scripts/risk_noise_eval.py` — Versioned fast composite `risk+noise` scorer (`risk_noise_eval_v0.1.0`).
    - `scripts/build_catalog.py` — Aggregates 27 WikiStats tables, WikiTeam farm lists, Indie Wiki Buddy, Markus-Rost MediaWiki list, Wikibase Cloud Discovery, Kiwix OPDS ZIMs, and curated knowledge projects.
    - `scripts/probe_engagement.py` — Politely probes `robots.txt`, `agents.md`, `llms.txt`, `siteinfo`/`rightsinfo`, REST API, and Internet Archive `collection:wikiteam`.
    - `scripts/sweep_shoutwiki.py` — Archive-first IA `*-siteinfo.json` + polite live license sweep for ShoutWiki.
  - **Naiad Export & Archive-Only Importers (optional, `FORMAT.md` `db45034`):**
    - `scripts/export_naiad_sources.py` — Exports default-listed `.jsonl.gz` shards, URL-free `suppressed_longlist.jsonl.gz`, and Naiad `d/source/*.md` pages.
    - `scripts/import_to_naiad.py` — Multi-format archive-only importer (`.xml/.bz2/.gz/.zst/.7z`, DokuWiki `.7z`, Kiwix `.zim`, HF Parquet, Git Markdown) + live `naiad serve` benchmarking.
    - `scripts/build_pilot_index.py` — Generates browseable `index`, `<slug>`, and `<slug>/Contents` navigation pages for a Naiad vault.
    - `scripts/naiad_size_benchmark.py` — Per-archetype Naiad SQLite storage sizing benchmark.

## Quick Start

```bash
# 1. Build all three SQLite shards + catalog_all.db into shards/
python3 scripts/build_catalog.py

# 2. Politely probe live wikis for robots.txt, agents.md, llms.txt, siteinfo/rightsinfo & IA dumps
python3 scripts/probe_engagement.py --limit 45

# 3. Run archive-first ShoutWiki siteinfo license sweep
python3 scripts/sweep_shoutwiki.py --ia-limit 120 --live-limit 25

# 4. Export compact .jsonl.gz snapshots + optional Naiad source pages
python3 scripts/export_naiad_sources.py --naiad-sample 25

# 5. (Optional) Import 10 archived wiki dumps into a fresh Naiad instance & benchmark
python3 scripts/import_to_naiad.py \
  --manifest data/pilot_10_manifest.json \
  --naiad-bin /path/to/naiad \
  --work-dir /tmp/naiad_pilot \
  --report-out data/pilot_10_benchmark.json
```

## Companion Repositories

- **[`metasj/wiki-mcp`](https://github.com/metasj/wiki-mcp)** (WCP) — A simple MCP gateway & protocol for agents interacting with Wikimedia and other public wikis.
- **[`metasj/naiad`](https://github.com/metasj/naiad)** — Minimal Markdown/SQLite wiki engine (`Light`, `Spring`, `Stream`, `Rapids`).
