---
title: Ballotpedia
source: https://ballotpedia.org/Main_Page
license: Copyrighted
copy: no
language: en
qid: Q4851899
tags: [tier-3, farm-independent, engine-mediawiki, risk-clean, lang-en]
---
# Ballotpedia

United States elections, ballot measures, courts, and public policy

> [!infobox] Ballotpedia
> wiki_id: ballotpedia.org
> tier: 3
> kind: wiki
> engine: MediaWiki 1.39.6
> farm: independent
> license: Copyrighted (curated_list)
> good_pages: 678,928
> total_pages: 1,066,175
> files: 101,683
> risk_noise: clean (5/100, risk_noise_eval_v0.1.0)
> endangered: high (50/100, rescue_priority=291.59)
> engagement_mode: mediawiki_api_polite

## Known Sources & Mirrors
- **api_mediawiki**: [MediaWiki Action API](https://ballotpedia.org/wiki/api.php) (`api_json`)
- **cultural_snapshot**: [Wayback Machine snapshots](https://web.archive.org/web/*/https://ballotpedia.org/*) (`warc`)
- **live_web**: [Live website](https://ballotpedia.org/Main_Page) (`html`)
- **registry_ref**: [WikiStats table: mediawikis](https://wikistats.wmcloud.org/display.php?t=mediawikis) (`csv`)

## Risk + Noise & Endangered Status
- Risk+Noise: **5/100** (`clean`, evaluator `risk_noise_eval_v0.1.0`)
- Risk+Noise signals: `malware_risk:http_894_hijack_or_dead`
- Endangered: **50/100** (`high`), Rescue priority: **291.59**
- Endangered factors: `http_894_unstable_or_blocked`, `self_hosted_single_operator_risk`, `no_known_public_dump_linked`

## Healthiest Engagement Policy
- Preferred channel: `mediawiki_api_polite`
- Recommended rate limit: `0.5 req/s` with `maxlag=5`
- Notes: Tier 3 copyrighted/unknown license: do not bulk-mirror into Tier 1; track cultural snapshots and monitor for license change or PD horizon.

## Future Public Domain / Cultural Snapshot Readiness
- Cultural snapshot coverage: `wayback_only`
- Integration readiness: `drop_in_mediawiki_xml`
- Estimated PD horizon: `2121`
- Notes: MediaWiki engine makes future PD integration trivial once copyright clears or if Ballotpedia restores an open license; pre-2013 content was GFDL.
