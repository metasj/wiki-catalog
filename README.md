# Living Wiki Library — 3-Shard Knowledge Catalog

A unified, one-entry-per-wiki catalog split into three license-clean SQLite shards (`tier1.db`, `tier2.db`, `tier3.db`) plus a combined cross-tier index (`catalog_all.db`), built to feed [`naiad`](https://github.com/metasj/naiad) vaults and the [`wiki-mcp`](https://github.com/metasj/wiki-mcp) gateway.

## Shard Architecture

| Shard | Scope | License Policy | Role |
| :--- | :--- | :--- | :--- |
| **`tier1.db`** | **Living Open Library** | Open Definition 2.1 (`CC0`, `PD`, `CC BY`, `CC BY-SA 3.0/4.0`, `GFDL` dual, `ODbL`) | Primary ingestion target for unified Naiad vaults, cross-wiki harmonization, and open redistribution. |
| **`tier2.db`** | **NC / ND Quarantine** | `CC BY-NC`, `CC BY-NC-SA`, `CC BY-NC-ND` (e.g., TV Tropes, Namuwiki, wikiHow, Memory Alpha, PCGamingWiki) | Physically isolated read-only / non-commercial shard; never mixed into Tier 1 remix outputs. |
| **`tier3.db`** | **World Knowledge Catalog ("Longest Now")** | Copyrighted, proprietary, internal, or unverified-license wikis & large collaborative knowledge projects | Comprehensive metadata catalog tracking cultural snapshots (Wayback, Common Crawl, WikiTeam, Software Heritage), PD horizons, and extraction readiness so projects can be promoted cleanly to Tier 1 if relicensed or upon entering the Public Domain. |

## Scripts

```bash
# 1. Build all three SQLite shards + catalog_all.db from live registries
python3 catalog/scripts/build_catalog.py

# 2. Politely probe live wikis for robots.txt, agents.md, llms.txt, siteinfo/rightsinfo, REST API & IA dumps
python3 catalog/scripts/probe_engagement.py --limit 25

# 3. Export compact gzipped JSONL snapshots + Naiad FORMAT.md `source:*.md` pages
python3 catalog/scripts/export_naiad_sources.py --naiad-sample 50

# 4. Run empirical Naiad SQLite storage benchmark
python3 catalog/scripts/naiad_size_benchmark.py
```

## Importing Catalog Entries Directly into Naiad

Any exported shard directory under `catalog/data/naiad_sample/` is directly importable into Naiad:

```bash
./naiad -db tier1-catalog.db import catalog/data/naiad_sample/tier1
```
