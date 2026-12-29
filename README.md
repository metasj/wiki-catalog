# wiki-catalog

A unified catalog of **115,000+ public wikis & collaborative knowledge projects** (from `500,000` linked sources), split into three SQLite shards (`tier1`, `tier2`, `tier3`). With tools for polite engagement with archives and live sites, license probers, and archive-first multi-format importers.

Designed to be useful both standalone (for WikiTeam archival triage, open-knowledge research, dataset pipelines, and WCP/[`wiki-mcp`](https://github.com/metasj/wiki-mcp) discovery routing), as an ingestion source for [`naiad`](https://github.com/metasj/naiad) vaults, and as a reference for claim extraction for the evidence.guide.

## 3-Shard License Architecture

| Shard | Scope | License Policy | Current Snapshot |
| :--- | :--- | :--- | ---: |
| **`tier1.db`** | **Living Open Library** | Any [free license](https://freedomdefined.org/Definition), including `CC0`, `PD`, `CC BY`, `CC BY-SA 3.0/4.0`, `GFDL` dual, `ODbL` | `97,326` wikis (`10.24 MB` `.jsonl.gz`) |
| **`tier2.db`** | **NC-SA Library** | Non-commercial licenses (`CC BY-NC-SA`, `CC BY-NC`; includes media wikis `nccommons.org` & `openverse.org`). **Zero `-ND` entries.** | `270` wikis (`0.04 MB` `.jsonl.gz`) |
| **`tier3.db`** | **World Knowledge Catalog ("Longest Now")** | All `-ND` (`CC BY-ND`, `CC BY-NC-ND`); works licensed for research or university use only; unverified wikis; and copyrighted or proprietary knowledge projects. Tracks cultural snapshots & PD horizons | `18,430` wikis (`1.59 MB` `.jsonl.gz`) |

See [`schema.sql`](schema.sql) for the shared SQLite + FTS5 schema and [`data/catalog_summary.json`](data/catalog_summary.json) for per-farm totals and rescue priorities for endangered wikis.

## Repository Layout

- `schema.sql` — Shared SQLite + FTS5 schema for `tier1.db`, `tier2.db`, `tier3.db`, and `catalog_all.db`.
- `data/` — Compressed JSONL snapshots (`tier1.jsonl.gz`, `tier2.jsonl.gz`, `tier3.jsonl.gz`), summary telemetry (`catalog_summary.json`), 9-farm crosscheck audit (`crosscheck_9_farms.json`), live engagement probe (`probe_sample.json`), ShoutWiki `siteinfo` sweep (`shoutwiki_siteinfo_sweep.json`), and 10-wiki pilot manifest/benchmark (`pilot_10_manifest.json`, `pilot_10_benchmark.json`).
- `scripts/`
  - **Catalog & Auditing (engine-agnostic):**
    - `scripts/build_catalog.py` — Aggregates 27 WikiStats tables, WikiTeam farm lists (ShoutWiki, EditThis, Wikkii, Wiki-Site, Wikidot, DokuWiki), IA Telepedia/SkyWiki rosters, Indie Wiki Buddy fork canonicalization, Markus-Rost MediaWiki list, Wikibase Cloud Discovery, Kiwix OPDS ZIMs, and curated knowledge projects.
    - `scripts/probe_engagement.py` — Politely probes `robots.txt`, `agents.md`, `llms.txt`, `siteinfo`/`rightsinfo`, REST API, and Internet Archive `collection:wikiteam`.
    - `scripts/sweep_shoutwiki.py` — Archive-first IA `*-siteinfo.json` + polite live license sweep for ShoutWiki.
  - **Naiad Export & Archive-Only Importers (optional):**
    - `scripts/export_naiad_sources.py` — Exports `.jsonl.gz` snapshots and Naiad `source:*.md` pages.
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
