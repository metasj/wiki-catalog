---
title: memory-beta
source: https://memory-beta.fandom.com
license: CC-BY-NC-4.0
tags: [tier-2, farm-fandom, engine-mediawiki, risk-clean]
---
# memory-beta

> [!infobox] memory-beta
> wiki_id: memory-beta.fandom.com
> tier: 2
> kind: wiki
> engine: MediaWiki 1.43.14
> farm: fandom
> license: CC-BY-NC-4.0 (curated_list)
> good_pages: 77,647
> total_pages: 164,770
> files: 37,456
> risk_noise: clean (0/100, risk_noise_eval_v0.1.0)
> endangered: low (10/100, rescue_priority=48.9)
> engagement_mode: mediawiki_api_polite

## Known Sources & Mirrors
- **api_mediawiki**: [MediaWiki Action API](https://memory-beta.fandom.com/api.php) (`api_json`)
- **hf_dataset**: [common-pile/wikiteam (Open Def 2.1)](https://huggingface.co/datasets/common-pile/wikiteam) (`jsonl_gz`)
- **hf_dataset**: [nyuuzyou/fandom (7M pages, CC BY-SA 3.0)](https://huggingface.co/datasets/nyuuzyou/fandom) (`parquet`)
- **ia_wikiteam**: [Internet Archive WikiTeam lookup](https://archive.org/search?query=collection%3Awikiteam+AND+originalurl%3A*memory-beta.fandom.com*) (`mediawiki_xml_zst`)
- **live_web**: [Live website](https://memory-beta.fandom.com) (`html`)
- **registry_ref**: [WikiStats table: wikia](https://wikistats.wmcloud.org/display.php?t=wikia) (`csv`)

## Risk + Noise & Endangered Status
- Risk+Noise: **0/100** (`clean`, evaluator `risk_noise_eval_v0.1.0`)
- Endangered: **10/100** (`low`), Rescue priority: **48.9**
- Endangered factors: `corporate_farm_enclosure_risk`

## Healthiest Engagement Policy
- Preferred channel: `mediawiki_api_polite`
- Recommended rate limit: `1.0 req/s` with `maxlag=5`
- Notes: Prefer nyuuzyou/fandom or common-pile/wikiteam dumps or check if superseded by an independent wiki via IndieWikiBuddy; avoid live scraping.

## Future Public Domain / Cultural Snapshot Readiness
- Cultural snapshot coverage: `partial_warc`
- Integration readiness: `drop_in_mediawiki_xml`
