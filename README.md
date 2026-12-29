# Living Wiki Library — 3-Shard Knowledge Catalog & Naiad Importer

A unified, one-entry-per-wiki catalog split into three license-clean SQLite shards (`tier1.db`, `tier2.db`, `tier3.db`) plus a combined cross-tier index (`catalog_all.db`), a polite live engagement & license prober, and a multi-format archive-only importer targeting [`naiad`](https://github.com/metasj/naiad) and [`wiki-mcp`](https://github.com/metasj/wiki-mcp).

## Shard Architecture

| Shard | Scope | License Policy | Role |
| :--- | :--- | :--- | :--- |
| **`tier1.db`** | **Living Open Library** | Open Definition 2.1 (`CC0`, `PD`, `CC BY`, `CC BY-SA 3.0/4.0`, `GFDL` dual, `ODbL`) | Primary ingestion target for unified Naiad vaults, cross-wiki harmonization, and open redistribution. |
| **`tier2.db`** | **NC-SA Quarantine** | Strictly NonCommercial derivative-allowing (`CC BY-NC-SA`, `CC BY-NC`). **No `-ND` (NoDerivatives) wikis permitted.** | Physically isolated non-commercial shard; derivatives/cleanup allowed, never mixed into Tier 1 outputs. |
| **`tier3.db`** | **World Knowledge Catalog ("Longest Now")** | All `-ND` (`CC BY-ND`, `CC BY-NC-ND`), copyrighted, proprietary, internal, or unverified-license wikis & large collaborative knowledge projects | Comprehensive metadata catalog tracking cultural snapshots (Wayback, Common Crawl, WikiTeam, Software Heritage), PD horizons, and extraction readiness for future Tier 1 promotion. |

## Scripts

```bash
# 1. Build all three SQLite shards + catalog_all.db from live registries + WikiTeam 9-farm lists
python3 catalog/scripts/build_catalog.py

# 2. Politely probe live wikis for robots.txt, agents.md, llms.txt, siteinfo/rightsinfo, REST API & IA dumps
python3 catalog/scripts/probe_engagement.py --limit 45

# 3. Export compact gzipped JSONL snapshots + Naiad FORMAT.md `source:*.md` pages
python3 catalog/scripts/export_naiad_sources.py --naiad-sample 25

# 4. Run 10-wiki archived-dump import & live Naiad SQLite/HTTP benchmark (zero live wiki scraping)
python3 catalog/scripts/import_to_naiad.py \
  --manifest catalog/data/pilot_10_manifest.json \
  --naiad-bin /path/to/naiad \
  --work-dir /tmp/naiad_pilot \
  --report-out catalog/data/pilot_10_benchmark.json

# 5. Run synthetic per-archetype Naiad SQLite storage benchmark
python3 catalog/scripts/naiad_size_benchmark.py
```
