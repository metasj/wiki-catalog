---
title: Wikianswers
source: http://answers.macbre.wikia-dev.com/api.php
license: Unknown
copy: no
tags: [tier-3, farm-independent, engine-mediawiki, risk-clean]
---
# Wikianswers

> [!infobox] Wikianswers
> wiki_id: answers.macbre.wikia-dev.com
> tier: 3
> kind: wiki
> engine: mediawiki
> farm: independent
> license: Unknown (unknown)
> good_pages: 806,696
> total_pages: 1,777,552
> files: 1,014
> risk_noise: clean (5/100, risk_noise_eval_v0.1.0)
> endangered: high (50/100, rescue_priority=295.34)
> engagement_mode: mediawiki_api_polite

## Known Sources & Mirrors
- **api_mediawiki**: [MediaWiki Action API](http://answers.macbre.wikia-dev.com/api.php) (`api_json`)
- **live_web**: [Live website](http://answers.macbre.wikia-dev.com/api.php) (`html`)
- **registry_ref**: [WikiStats table: mediawikis](https://wikistats.wmcloud.org/display.php?t=mediawikis) (`csv`)

## Risk + Noise & Endangered Status
- Risk+Noise: **5/100** (`clean`, evaluator `risk_noise_eval_v0.1.0`)
- Risk+Noise signals: `malware_risk:http_992_hijack_or_dead`
- Endangered: **50/100** (`high`), Rescue priority: **295.34**
- Endangered factors: `http_992_unstable_or_blocked`, `self_hosted_single_operator_risk`, `no_known_public_dump_linked`

## Healthiest Engagement Policy
- Preferred channel: `mediawiki_api_polite`
- Recommended rate limit: `0.5 req/s` with `maxlag=5`
- Notes: Tier 3 copyrighted/unknown license: do not bulk-mirror into Tier 1; track cultural snapshots and monitor for license change or PD horizon.

## Future Public Domain / Cultural Snapshot Readiness
- Cultural snapshot coverage: `unknown`
- Integration readiness: `drop_in_mediawiki_xml`
- Notes: License unverified in WikiStats; run live siteinfo probe (may be eligible for immediate promotion to Tier 1/2!).
