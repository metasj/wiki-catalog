---
source: https://commons.wikimedia.org/wiki/Main_Page
license: CC-BY-SA-4.0
tags: [tier:1, farm:wikimedia, engine:mediawiki, endangered:low, lang:en]
---
# Wikimedia Commons

:::infobox
wiki_id: commons.wikimedia.org
tier: 1
kind: wiki
engine: MediaWiki 1.48.0-wmf.9
farm: wikimedia
license: CC-BY-SA-4.0 (verified_api)
good_pages: 143,599,443
total_pages: 193,335,346
files: 152,030,824
endangered: low (0/100, rescue_priority=0.0)
engagement_mode: official_dump
:::

## Known Sources & Mirrors
- **api_mediawiki**: [MediaWiki Action API](https://commons.wikimedia.org/w/api.php) (`api_json`)
- **live_web**: [Live website](https://commons.wikimedia.org/wiki/Main_Page) (`html`)
- **mcp_server**: [wiki-mcp Wikimedia gateway](https://github.com/metasj/wiki-mcp) (`mcp`)
- **official_dump**: [Wikimedia Official XML Dumps](https://dumps.wikimedia.org/commonswiki/latest/) (`mediawiki_xml_bz2`)
- **registry_ref**: [WikiStats table: wmspecials](https://wikistats.wmcloud.org/display.php?t=wmspecials) (`csv`)

## Endangered Status & Archival Priority
- Score: **0/100** (`low`), Rescue priority: **0.0**

## Healthiest Engagement Policy
- Preferred channel: `official_dump`
- Recommended rate limit: `1.0 req/s` with `maxlag=5`
- Notes: Prefer dumps.wikimedia.org, Wikimedia Enterprise Structured Contents (HF), or Kiwix ZIMs for bulk reads; use Wikimedia REST/Action API with maxlag=5 & descriptive User-Agent for incremental sync.
