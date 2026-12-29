---
source: https://mg.wiktionary.org/wiki/Wiktionary:Fandraisana
license: CC-BY-SA-4.0
tags: [tier:1, farm:wikimedia, engine:mediawiki, endangered:low, lang:mg]
---
# Malagasy Wiktionary

:::infobox
wiki_id: mg.wiktionary.org
tier: 1
kind: wiki
engine: MediaWiki 1.48.0-wmf.9
farm: wikimedia
license: CC-BY-SA-4.0 (verified_api)
good_pages: 6,929,087
total_pages: 7,057,005
files: 3
endangered: low (0/100, rescue_priority=0.0)
engagement_mode: hf_dataset
:::

## Known Sources & Mirrors
- **api_mediawiki**: [MediaWiki Action API](https://mg.wiktionary.org/w/api.php) (`api_json`)
- **hf_dataset**: [Kaikki Wiktionary Ultimate SQLite (HF)](https://huggingface.co/datasets/wave101828228/Kaikki-Wiktionary-Ultimate-SQLite) (`sqlite`)
- **kiwix_zim**: [Kiwix ZIM: wiktionary_mg_all (nopic)](https://lb.download.kiwix.org/zim/wiktionary/wiktionary_mg_all_nopic_2026-09.zim) (`zim`) — 2026-09-20
- **live_web**: [Live website](https://mg.wiktionary.org/wiki/Wiktionary:Fandraisana) (`html`)
- **mcp_server**: [wiki-mcp Wikimedia gateway](https://github.com/metasj/wiki-mcp) (`mcp`)
- **official_dump**: [Wikimedia Official XML Dumps](https://dumps.wikimedia.org/mgwiktionary/latest/) (`mediawiki_xml_bz2`)
- **registry_ref**: [WikiStats table: wiktionaries](https://wikistats.wmcloud.org/display.php?t=wiktionaries) (`csv`)

## Endangered Status & Archival Priority
- Score: **0/100** (`low`), Rescue priority: **0.0**

## Healthiest Engagement Policy
- Preferred channel: `hf_dataset`
- Recommended rate limit: `1.0 req/s` with `maxlag=5`
- Notes: Prefer dumps.wikimedia.org, Wikimedia Enterprise Structured Contents (HF), or Kiwix ZIMs for bulk reads; use Wikimedia REST/Action API with maxlag=5 & descriptive User-Agent for incremental sync.
