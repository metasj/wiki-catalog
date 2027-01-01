---
title: LibreOffice Help
source: https://help.libreoffice.org/api.php
license: Unknown
copy: no
tags: [tier-3, farm-independent, engine-mediawiki, risk-caution]
---
# LibreOffice Help

> [!infobox] LibreOffice Help
> wiki_id: help.libreoffice.org
> tier: 3
> kind: wiki
> engine: MediaWiki 1.35.8
> farm: independent
> license: Unknown (unknown)
> good_pages: 973,627
> total_pages: 1,508,227
> files: 873
> risk_noise: caution (26/100, risk_noise_eval_v0.1.0)
> endangered: high (57/100, rescue_priority=341.34)
> engagement_mode: mediawiki_api_polite

## Known Sources & Mirrors
- **api_mediawiki**: [MediaWiki Action API](https://help.libreoffice.org/api.php) (`api_json`)
- **live_web**: [Live website](https://help.libreoffice.org/api.php) (`html`)
- **registry_ref**: [WikiStats table: mediawikis](https://wikistats.wmcloud.org/display.php?t=mediawikis) (`csv`)

## Risk + Noise & Endangered Status
- Risk+Noise: **26/100** (`caution`, evaluator `risk_noise_eval_v0.1.0`)
- Risk+Noise signals: `stale:aging_mw_1.35_inactive`, `editors:zero_active`
- Endangered: **57/100** (`high`), Rescue priority: **341.34**
- Endangered factors: `aging_mediawiki_1.35`, `self_hosted_single_operator_risk`, `zero_active_users_high_content`, `no_known_public_dump_linked`

## Healthiest Engagement Policy
- Preferred channel: `mediawiki_api_polite`
- Recommended rate limit: `0.5 req/s` with `maxlag=5`
- Notes: Tier 3 copyrighted/unknown license: do not bulk-mirror into Tier 1; track cultural snapshots and monitor for license change or PD horizon.

## Future Public Domain / Cultural Snapshot Readiness
- Cultural snapshot coverage: `unknown`
- Integration readiness: `drop_in_mediawiki_xml`
- Notes: License unverified in WikiStats; run live siteinfo probe (may be eligible for immediate promotion to Tier 1/2!).
