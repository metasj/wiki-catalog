---
title: Chinese Wikisource
source: https://zh.wikisource.org/wiki/Wikisource:%E9%A6%96%E9%A1%B5
license: CC-BY-SA-4.0
language: zh
tags: [tier-1, farm-wikimedia, engine-mediawiki, risk-clean, lang-zh]
---
# Chinese Wikisource

> [!infobox] Chinese Wikisource
> wiki_id: zh.wikisource.org
> tier: 1
> kind: wiki
> engine: MediaWiki 1.48.0-wmf.9
> farm: wikimedia
> license: CC-BY-SA-4.0 (verified_api)
> good_pages: 5,466,190
> total_pages: 11,491,857
> files: 228
> risk_noise: clean (0/100, risk_noise_eval_v0.1.0)
> endangered: low (0/100, rescue_priority=0.0)
> engagement_mode: hf_dataset

## Known Sources & Mirrors
- **api_mediawiki**: [MediaWiki Action API](https://zh.wikisource.org/w/api.php) (`api_json`)
- **hf_dataset**: [wikimedia/wikisource (HF)](https://huggingface.co/datasets/wikimedia/wikisource) (`parquet`)
- **kiwix_zim**: [Kiwix ZIM: wikisource_zh_all (maxi)](https://lb.download.kiwix.org/zim/wikisource/wikisource_zh_all_maxi_2026-02.zim) (`zim`) — 2026-02-28
- **kiwix_zim**: [Kiwix ZIM: wikisource_zh_all (nopic)](https://lb.download.kiwix.org/zim/wikisource/wikisource_zh_all_nopic_2026-06.zim) (`zim`) — 2026-06-01
- **live_web**: [Live website](https://zh.wikisource.org/wiki/Wikisource:%E9%A6%96%E9%A1%B5) (`html`)
- **mcp_server**: [wiki-mcp Wikimedia gateway](https://github.com/metasj/wiki-mcp) (`mcp`)
- **official_dump**: [Wikimedia Official XML Dumps](https://dumps.wikimedia.org/zhwikisource/latest/) (`mediawiki_xml_bz2`)
- **registry_ref**: [WikiStats table: wikisources](https://wikistats.wmcloud.org/display.php?t=wikisources) (`csv`)

## Risk + Noise & Endangered Status
- Risk+Noise: **0/100** (`clean`, evaluator `risk_noise_eval_v0.1.0`)
- Endangered: **0/100** (`low`), Rescue priority: **0.0**

## Healthiest Engagement Policy
- Preferred channel: `hf_dataset`
- Recommended rate limit: `1.0 req/s` with `maxlag=5`
- Notes: Prefer dumps.wikimedia.org, Wikimedia Enterprise Structured Contents (HF), or Kiwix ZIMs for bulk reads; use Wikimedia REST/Action API with maxlag=5 & descriptive User-Agent for incremental sync.
