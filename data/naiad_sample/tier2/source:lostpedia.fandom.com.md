---
source: https://lostpedia.fandom.com
license: CC-BY-NC-ND-3.0
tags: [tier:2, farm:fandom, engine:mediawiki, endangered:low]
---
# lostpedia

:::infobox
wiki_id: lostpedia.fandom.com
tier: 2
kind: wiki
engine: MediaWiki 1.43.14
farm: fandom
license: CC-BY-NC-ND-3.0 (curated_list)
good_pages: 7,500
total_pages: 225,331
files: 26,700
endangered: low (10/100, rescue_priority=38.75)
engagement_mode: mediawiki_api_polite
:::

## Known Sources & Mirrors
- **api_mediawiki**: [MediaWiki Action API](https://lostpedia.fandom.com/api.php) (`api_json`)
- **hf_dataset**: [common-pile/wikiteam (Open Def 2.1)](https://huggingface.co/datasets/common-pile/wikiteam) (`jsonl_gz`)
- **hf_dataset**: [nyuuzyou/fandom (7M pages, CC BY-SA 3.0)](https://huggingface.co/datasets/nyuuzyou/fandom) (`parquet`)
- **ia_wikiteam**: [Internet Archive WikiTeam lookup](https://archive.org/search?query=collection%3Awikiteam+AND+originalurl%3A*lostpedia.fandom.com*) (`mediawiki_xml_zst`)
- **live_web**: [Live website](https://lostpedia.fandom.com) (`html`)
- **registry_ref**: [WikiStats table: wikia](https://wikistats.wmcloud.org/display.php?t=wikia) (`csv`)

## Endangered Status & Archival Priority
- Score: **10/100** (`low`), Rescue priority: **38.75**
- Risk factors: `corporate_farm_enclosure_risk`

## Healthiest Engagement Policy
- Preferred channel: `mediawiki_api_polite`
- Recommended rate limit: `1.0 req/s` with `maxlag=5`
- Notes: Prefer nyuuzyou/fandom or common-pile/wikiteam dumps or check if superseded by an independent wiki via IndieWikiBuddy; avoid live scraping.

## Future Public Domain / Cultural Snapshot Readiness
- Cultural snapshot coverage: `partial_warc`
- Integration readiness: `drop_in_mediawiki_xml`
