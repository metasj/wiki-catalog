---
title: Openverse
source: https://openverse.org/
license: CC-BY-NC-SA-4.0
language: mul
qid: Q111382404
tags: [tier-2, farm-openverse, engine-custom, risk-clean, lang-mul]
---
# Openverse

Open-licensed media catalog & search engine indexing 924M+ CC images and audio across 55 providers (Flickr, iNaturalist, Wikimedia Commons, Europeana, Smithsonian, Freesound, Jamendo)

> [!infobox] Openverse
> wiki_id: openverse.org
> tier: 2
> kind: media_wiki
> engine: custom
> farm: openverse
> license: CC-BY-NC-SA-4.0 (verified_api)
> good_pages: 924,216,194
> total_pages: 924,216,194
> files: 924,216,194
> risk_noise: clean (0/100, risk_noise_eval_v0.1.0)
> endangered: low (15/100, rescue_priority=134.49)
> engagement_mode: rest_api

## Known Sources & Mirrors
- **api_rest**: [Openverse REST API v1 (supports per-license filtering)](https://api.openverse.org/v1/) (`api_json`)
- **api_rest**: [Openverse live audio provider catalog (3 sources, 5.26M items)](https://api.openverse.org/v1/audio/stats/) (`api_json`)
- **api_rest**: [Openverse live image provider catalog (52 sources, 918.95M items)](https://api.openverse.org/v1/images/stats/) (`api_json`)
- **github_dataset**: [WordPress/openverse open-source catalog & Airflow ingestion pipelines](https://github.com/WordPress/openverse) (`git`)
- **live_web**: [Live website](https://openverse.org/) (`html`)

## Risk + Noise & Endangered Status
- Risk+Noise: **0/100** (`clean`, evaluator `risk_noise_eval_v0.1.0`)
- Endangered: **15/100** (`low`), Rescue priority: **134.49**
- Endangered factors: `zero_active_users_high_content`

## Healthiest Engagement Policy
- Preferred channel: `rest_api`
- Recommended rate limit: `1.0 req/s`

## Future Public Domain / Cultural Snapshot Readiness
- Cultural snapshot coverage: `full_dump`
- Integration readiness: `structured_api_export`
- Estimated PD horizon: `2120`
- Notes: Stewarded by WordPress / Creative Commons community. Live API (2026-12) indexes 918,954,405 images (52 sources) + 5,261,789 audio (3 sources) = 924,216,194 items. Placed in Tier 2 because it aggregates NC/NC-SA media alongside open licenses; strictly filter API queries to exclude NoDerivatives (e.g., license=by-nc-sa,by-nc or license_type=modification).
