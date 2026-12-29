---
title: LSJ
source: https://lsj.gr/wiki/Main_Page
license: Unknown
copy: no
language: en
tags: [tier-3, farm-independent, engine-mediawiki, risk-caution, lang-en]
---
# LSJ

> [!infobox] LSJ
> wiki_id: lsj.gr
> tier: 3
> kind: wiki
> engine: MediaWiki 1.39.17
> farm: independent
> license: Unknown (unknown)
> good_pages: 733,229
> total_pages: 1,049,423
> files: 1,045
> risk_noise: caution (20/100, risk_noise_eval_v0.1.0)
> endangered: high (50/100, rescue_priority=293.26)
> engagement_mode: mediawiki_api_polite

## Known Sources & Mirrors
- **api_mediawiki**: [MediaWiki Action API](https://lsj.gr/api.php) (`api_json`)
- **live_web**: [Live website](https://lsj.gr/wiki/Main_Page) (`html`)
- **registry_ref**: [WikiStats table: mediawikis](https://wikistats.wmcloud.org/display.php?t=mediawikis) (`csv`)

## Risk + Noise & Endangered Status
- Risk+Noise: **20/100** (`caution`, evaluator `risk_noise_eval_v0.1.0`)
- Risk+Noise signals: `malware_risk:http_894_hijack_or_dead`
- Endangered: **50/100** (`high`), Rescue priority: **293.26**
- Endangered factors: `http_894_unstable_or_blocked`, `self_hosted_single_operator_risk`, `no_known_public_dump_linked`

## Healthiest Engagement Policy
- Preferred channel: `mediawiki_api_polite`
- Recommended rate limit: `0.5 req/s` with `maxlag=5`
- Notes: Tier 3 copyrighted/unknown license: do not bulk-mirror into Tier 1; track cultural snapshots and monitor for license change or PD horizon.

## Future Public Domain / Cultural Snapshot Readiness
- Cultural snapshot coverage: `unknown`
- Integration readiness: `drop_in_mediawiki_xml`
- Notes: License unverified in WikiStats; run live siteinfo probe (may be eligible for immediate promotion to Tier 1/2!).
