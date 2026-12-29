---
title: NC Commons
source: https://nccommons.org/
license: CC-BY-NC-SA-4.0
language: mul
qid: Q111585845
tags: [tier-2, farm-independent, engine-mediawiki, risk-clean, lang-mul]
---
# NC Commons

Non-commercial Creative Commons media repository (MediaWiki + Internet Archive storage backend, Wiki Project Med)

> [!infobox] NC Commons
> wiki_id: nccommons.org
> tier: 2
> kind: media_wiki
> engine: mediawiki
> farm: independent
> license: CC-BY-NC-SA-4.0 (curated_list)
> good_pages: 1,000,000
> total_pages: 1,000,000
> files: 1,000,000
> risk_noise: clean (0/100, risk_noise_eval_v0.1.0)
> endangered: elevated (37/100, rescue_priority=222.0)
> engagement_mode: mediawiki_api_polite

## Known Sources & Mirrors
- **api_mediawiki**: [NC Commons MediaWiki API (bot-gated; coordinate with operator / IA storage)](https://nccommons.org/w/api.php) (`api_json`)
- **cultural_snapshot**: [Internet Archive partnered media items for NC Commons](https://archive.org/search?query=nccommons) (`media`)
- **live_web**: [Live website](https://nccommons.org/) (`html`)

## Risk + Noise & Endangered Status
- Risk+Noise: **0/100** (`clean`, evaluator `risk_noise_eval_v0.1.0`)
- Endangered: **37/100** (`elevated`), Rescue priority: **222.0**
- Endangered factors: `zero_active_users_high_content`, `no_known_public_dump_linked`

## Healthiest Engagement Policy
- Preferred channel: `mediawiki_api_polite`
- Recommended rate limit: `0.5 req/s` with `maxlag=5`

## Future Public Domain / Cultural Snapshot Readiness
- Cultural snapshot coverage: `partial_warc`
- Integration readiness: `structured_api_export`
- Estimated PD horizon: `2120`
- Notes: MediaWiki repository operated by Wiki Project Med Foundation with Internet Archive storage partnership. Hosts >1M media files across NC licenses (must filter out any NoDerivatives items per file during Tier 2 NC-SA ingestion). Note: live /w/api.php currently enforces bot verification and robots.txt sets Disallow: /w/ and Crawl-delay: 2.
