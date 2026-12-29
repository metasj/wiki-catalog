---
title: GuildWiki.es
source: http://www.guildwiki.es/wiki/Portada
license: CC-BY-NC-SA-3.0
language: es
tags: [tier-2, farm-independent, engine-mediawiki, risk-caution, lang-es]
---
# GuildWiki.es

> [!infobox] GuildWiki.es
> wiki_id: guildwiki.es
> tier: 2
> kind: wiki
> engine: MediaWiki 1.19.0
> farm: independent
> license: CC-BY-NC-SA-3.0 (verified_api)
> good_pages: 14,449
> total_pages: 39,437
> files: 15,342
> risk_noise: caution (37/100, risk_noise_eval_v0.1.0)
> endangered: critical (75/100, rescue_priority=311.99)
> engagement_mode: mediawiki_api_polite

## Known Sources & Mirrors
- **api_mediawiki**: [MediaWiki Action API](http://www.guildwiki.es/w/api.php) (`api_json`)
- **live_web**: [Live website](http://www.guildwiki.es/wiki/Portada) (`html`)
- **registry_ref**: [WikiStats table: mediawikis](https://wikistats.wmcloud.org/display.php?t=mediawikis) (`csv`)

## Risk + Noise & Endangered Status
- Risk+Noise: **37/100** (`caution`, evaluator `risk_noise_eval_v0.1.0`)
- Risk+Noise signals: `stale:eol_mw_1.19_spam_window`, `malware_risk:http_894_hijack_or_dead`, `malware_risk:insecure_http_eol_mw`
- Endangered: **75/100** (`critical`), Rescue priority: **311.99**
- Endangered factors: `http_894_unstable_or_blocked`, `eol_mediawiki_1.19`, `self_hosted_single_operator_risk`, `no_known_public_dump_linked`

## Healthiest Engagement Policy
- Preferred channel: `mediawiki_api_polite`
- Recommended rate limit: `0.5 req/s` with `maxlag=5`

## Future Public Domain / Cultural Snapshot Readiness
- Cultural snapshot coverage: `unknown`
- Integration readiness: `drop_in_mediawiki_xml`
