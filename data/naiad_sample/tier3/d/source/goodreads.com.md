---
title: Goodreads
source: https://www.goodreads.com/
license: Copyrighted
copy: no
language: en
qid: Q2359213
tags: [tier-3, farm-amazon, engine-custom, risk-clean, lang-en]
---
# Goodreads

Crowdsourced book catalog, lists, and reader reviews

> [!infobox] Goodreads
> wiki_id: goodreads.com
> tier: 3
> kind: collaborative_db
> engine: custom
> farm: amazon
> license: Copyrighted (curated_list)
> good_pages: 15,000,000
> total_pages: 100,000,000
> files: 0
> risk_noise: clean (0/100, risk_noise_eval_v0.1.0)
> endangered: elevated (37/100, rescue_priority=265.52)
> engagement_mode: catalog_only

## Known Sources & Mirrors
- **live_web**: [Live website](https://www.goodreads.com/) (`html`)

## Risk + Noise & Endangered Status
- Risk+Noise: **0/100** (`clean`, evaluator `risk_noise_eval_v0.1.0`)
- Endangered: **37/100** (`elevated`), Rescue priority: **265.52**
- Endangered factors: `zero_active_users_high_content`, `no_known_public_dump_linked`

## Healthiest Engagement Policy
- Preferred channel: `catalog_only`
- Recommended rate limit: `1.0 req/s`
- Notes: Tier 3 copyrighted/unknown license: do not bulk-mirror into Tier 1; track cultural snapshots and monitor for license change or PD horizon.

## Future Public Domain / Cultural Snapshot Readiness
- Cultural snapshot coverage: `partial_warc`
- Integration readiness: `html_warc_extraction`
- Estimated PD horizon: `2121`
- Notes: Closed Amazon subsidiary; API deprecated 2020. Partial academic datasets (UCSD Book Graph) and Wayback snapshots preserve historical catalog.
