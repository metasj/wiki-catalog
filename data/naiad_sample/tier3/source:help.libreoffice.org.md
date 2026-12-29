---
source: https://help.libreoffice.org/api.php
license: Unknown
tags: [tier:3, farm:independent, engine:mediawiki, endangered:critical]
---
# LibreOffice Help

:::infobox
wiki_id: help.libreoffice.org
tier: 3
kind: wiki
engine: MediaWiki 1.35.8
farm: independent
license: Unknown (unknown)
good_pages: 973,627
total_pages: 1,508,227
files: 873
endangered: critical (77/100, rescue_priority=461.11)
engagement_mode: mediawiki_api_polite
:::

## Known Sources & Mirrors
- **api_mediawiki**: [MediaWiki Action API](https://help.libreoffice.org/api.php) (`api_json`)
- **live_web**: [Live website](https://help.libreoffice.org/api.php) (`html`)
- **registry_ref**: [WikiStats table: mediawikis](https://wikistats.wmcloud.org/display.php?t=mediawikis) (`csv`)

## Endangered Status & Archival Priority
- Score: **77/100** (`critical`), Rescue priority: **461.11**
- Risk factors: `http_894_unstable_or_blocked`, `aging_mediawiki_1.35`, `self_hosted_single_operator_risk`, `zero_active_users_high_content`, `no_known_public_dump_linked`

## Healthiest Engagement Policy
- Preferred channel: `mediawiki_api_polite`
- Recommended rate limit: `0.5 req/s` with `maxlag=5`
- Notes: Tier 3 copyrighted/unknown license: do not bulk-mirror into Tier 1; track cultural snapshots and monitor for license change or PD horizon.

## Future Public Domain / Cultural Snapshot Readiness
- Cultural snapshot coverage: `unknown`
- Integration readiness: `drop_in_mediawiki_xml`
- Notes: License unverified in WikiStats; run live siteinfo probe (may be eligible for immediate promotion to Tier 1/2!).
