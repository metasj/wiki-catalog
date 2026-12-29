---
title: iNaturalist
source: https://www.inaturalist.org/
license: CC-BY-4.0
language: mul
qid: Q16958215
tags: [tier-1, farm-independent, engine-custom, risk-clean, lang-mul]
---
# iNaturalist

Citizen-science biodiversity observations & species taxonomy

> [!infobox] iNaturalist
> wiki_id: inaturalist.org
> tier: 1
> kind: collaborative_db
> engine: custom
> farm: independent
> license: CC-BY-4.0 (verified_api)
> good_pages: 200,000,000
> total_pages: 200,000,000
> files: 0
> risk_noise: clean (0/100, risk_noise_eval_v0.1.0)
> endangered: low (15/100, rescue_priority=124.52)
> engagement_mode: official_dump

## Known Sources & Mirrors
- **live_web**: [Live website](https://www.inaturalist.org/) (`html`)
- **official_dump**: [iNaturalist Open Data on AWS (CC0/CC BY/CC BY-SA subset)](https://registry.opendata.aws/inaturalist-open-data/) (`csv_gz`)
- **official_dump**: [GBIF Research-Grade Observations](https://www.gbif.org/dataset/50c9509d-22c7-4a22-a47d-8c48425ef4a7) (`dwc_a`)

## Risk + Noise & Endangered Status
- Risk+Noise: **0/100** (`clean`, evaluator `risk_noise_eval_v0.1.0`)
- Endangered: **15/100** (`low`), Rescue priority: **124.52**
- Endangered factors: `zero_active_users_high_content`

## Healthiest Engagement Policy
- Preferred channel: `official_dump`
- Recommended rate limit: `0.5 req/s`
