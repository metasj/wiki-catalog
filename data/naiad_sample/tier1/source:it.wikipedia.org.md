---
source: https://it.wikipedia.org/wiki/Pagina_principale
license: CC-BY-SA-4.0
tags: [tier:1, farm:wikimedia, engine:mediawiki, endangered:low, lang:it]
---
# Italian Wikipedia

:::infobox
wiki_id: it.wikipedia.org
tier: 1
kind: wiki
engine: MediaWiki 1.48.0-wmf.9
farm: wikimedia
license: CC-BY-SA-4.0 (verified_api)
good_pages: 2,001,686
total_pages: 9,069,937
files: 124,950
endangered: low (0/100, rescue_priority=0.0)
engagement_mode: hf_dataset
:::

## Known Sources & Mirrors
- **api_mediawiki**: [MediaWiki Action API](https://it.wikipedia.org/w/api.php) (`api_json`)
- **hf_dataset**: [HuggingFaceFW/finewiki (HF)](https://huggingface.co/datasets/HuggingFaceFW/finewiki) (`parquet`)
- **hf_dataset**: [wikimedia/wikipedia (HF)](https://huggingface.co/datasets/wikimedia/wikipedia) (`parquet`)
- **kiwix_zim**: [Kiwix ZIM: wikipedia_it_all (maxi)](https://lb.download.kiwix.org/zim/wikipedia/wikipedia_it_all_maxi_2026-11.zim) (`zim`) — 2026-11-15
- **kiwix_zim**: [Kiwix ZIM: wikipedia_it_all (mini)](https://lb.download.kiwix.org/zim/wikipedia/wikipedia_it_all_mini_2026-11.zim) (`zim`) — 2026-11-11
- **kiwix_zim**: [Kiwix ZIM: wikipedia_it_all (nopic)](https://lb.download.kiwix.org/zim/wikipedia/wikipedia_it_all_nopic_2026-11.zim) (`zim`) — 2026-11-11
- **live_web**: [Live website](https://it.wikipedia.org/wiki/Pagina_principale) (`html`)
- **mcp_server**: [wiki-mcp Wikimedia gateway](https://github.com/metasj/wiki-mcp) (`mcp`)
- **official_dump**: [Wikimedia Official XML Dumps](https://dumps.wikimedia.org/itwiki/latest/) (`mediawiki_xml_bz2`)
- **registry_ref**: [WikiStats table: wikipedias](https://wikistats.wmcloud.org/display.php?t=wikipedias) (`csv`)

## Endangered Status & Archival Priority
- Score: **0/100** (`low`), Rescue priority: **0.0**

## Healthiest Engagement Policy
- Preferred channel: `hf_dataset`
- Recommended rate limit: `1.0 req/s` with `maxlag=5`
- Notes: Prefer dumps.wikimedia.org, Wikimedia Enterprise Structured Contents (HF), or Kiwix ZIMs for bulk reads; use Wikimedia REST/Action API with maxlag=5 & descriptive User-Agent for incremental sync.
