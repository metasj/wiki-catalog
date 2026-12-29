---
title: English Wikipedia
source: https://en.wikipedia.org/wiki/Main_Page
license: CC-BY-SA-4.0
language: en
tags: [tier-1, farm-wikimedia, engine-mediawiki, risk-clean, lang-en]
---
# English Wikipedia

> [!infobox] English Wikipedia
> wiki_id: en.wikipedia.org
> tier: 1
> kind: wiki
> engine: MediaWiki 1.48.0-wmf.9
> farm: wikimedia
> license: CC-BY-SA-4.0 (verified_api)
> good_pages: 7,282,302
> total_pages: 66,662,718
> files: 982,441
> risk_noise: clean (0/100, risk_noise_eval_v0.1.0)
> endangered: low (0/100, rescue_priority=0.0)
> engagement_mode: hf_dataset

## Known Sources & Mirrors
- **api_mediawiki**: [MediaWiki Action API](https://en.wikipedia.org/w/api.php) (`api_json`)
- **hf_dataset**: [HuggingFaceFW/finewiki (HF)](https://huggingface.co/datasets/HuggingFaceFW/finewiki) (`parquet`)
- **hf_dataset**: [wikimedia/structured-wikipedia (Enterprise Parquet)](https://huggingface.co/datasets/wikimedia/structured-wikipedia) (`parquet`)
- **hf_dataset**: [wikimedia/wikipedia (HF)](https://huggingface.co/datasets/wikimedia/wikipedia) (`parquet`)
- **kiwix_zim**: [Kiwix ZIM: wikipedia_en_all (maxi)](https://lb.download.kiwix.org/zim/wikipedia/wikipedia_en_all_maxi_2026-12.zim) (`zim`) — 2026-12-11
- **kiwix_zim**: [Kiwix ZIM: wikipedia_en_all (mini)](https://lb.download.kiwix.org/zim/wikipedia/wikipedia_en_all_mini_2026-09.zim) (`zim`) — 2026-09-09
- **kiwix_zim**: [Kiwix ZIM: wikipedia_en_all (nopic)](https://lb.download.kiwix.org/zim/wikipedia/wikipedia_en_all_nopic_2026-06.zim) (`zim`) — 2026-06-17
- **live_web**: [Live website](https://en.wikipedia.org/wiki/Main_Page) (`html`)
- **mcp_server**: [wiki-mcp Wikimedia gateway](https://github.com/metasj/wiki-mcp) (`mcp`)
- **official_dump**: [Wikimedia Official XML Dumps](https://dumps.wikimedia.org/enwiki/latest/) (`mediawiki_xml_bz2`)
- **registry_ref**: [WikiStats table: wikipedias](https://wikistats.wmcloud.org/display.php?t=wikipedias) (`csv`)

## Risk + Noise & Endangered Status
- Risk+Noise: **0/100** (`clean`, evaluator `risk_noise_eval_v0.1.0`)
- Endangered: **0/100** (`low`), Rescue priority: **0.0**

## Healthiest Engagement Policy
- Preferred channel: `hf_dataset`
- Recommended rate limit: `1.0 req/s` with `maxlag=5`
- Notes: Prefer dumps.wikimedia.org, Wikimedia Enterprise Structured Contents (HF), or Kiwix ZIMs for bulk reads; use Wikimedia REST/Action API with maxlag=5 & descriptive User-Agent for incremental sync.
