---
title: IMDb (Internet Movie Database)
source: https://www.imdb.com/
license: Copyrighted
copy: no
language: en
qid: Q37312
tags: [tier-3, farm-amazon, engine-custom, risk-clean, lang-en]
---
# IMDb (Internet Movie Database)

Collaborative film, TV, cast, and crew database

> [!infobox] IMDb (Internet Movie Database)
> wiki_id: imdb.com
> tier: 3
> kind: collaborative_db
> engine: custom
> farm: amazon
> license: Copyrighted (curated_list)
> good_pages: 11,000,000
> total_pages: 25,000,000
> files: 0
> risk_noise: clean (0/100, risk_noise_eval_v0.1.0)
> endangered: low (15/100, rescue_priority=105.62)
> engagement_mode: catalog_only

## Known Sources & Mirrors
- **live_web**: [Live website](https://www.imdb.com/) (`html`)
- **official_dump**: [IMDb Non-Commercial TSV Datasets (personal/non-commercial only)](https://datasets.imdbws.com/) (`tsv_gz`)
- **registry_ref**: [dewiki: Liste_von_Online-Enzyklopädien](https://de.wikipedia.org/wiki/Liste_von_Online-Enzyklopädien) (`wikitext`)

## Risk + Noise & Endangered Status
- Risk+Noise: **0/100** (`clean`, evaluator `risk_noise_eval_v0.1.0`)
- Endangered: **15/100** (`low`), Rescue priority: **105.62**
- Endangered factors: `zero_active_users_high_content`

## Healthiest Engagement Policy
- Preferred channel: `catalog_only`
- Recommended rate limit: `1.0 req/s`
- Notes: Tier 3 copyrighted/unknown license: do not bulk-mirror into Tier 1; track cultural snapshots and monitor for license change or PD horizon.

## Future Public Domain / Cultural Snapshot Readiness
- Cultural snapshot coverage: `partial_warc`
- Integration readiness: `structured_api_export`
- Estimated PD horizon: `2121`
- Notes: Structured TSV exports exist under non-commercial personal license (datasets.imdbws.com); factual filmography data aligns directly to Wikidata QIDs.
