---
title: Chinese Wiktionary
source: https://zh.wiktionary.org/wiki/Wiktionary:%E9%A6%96%E9%A1%B5
license: CC-BY-SA-4.0
language: zh
tags: [tier-1, farm-wikimedia, engine-mediawiki, risk-clean, lang-zh]
---
# Chinese Wiktionary

> [!infobox] Chinese Wiktionary
> wiki_id: zh.wiktionary.org
> tier: 1
> kind: wiki
> engine: MediaWiki 1.48.0-wmf.9
> farm: wikimedia
> license: CC-BY-SA-4.0 (verified_api)
> good_pages: 2,666,584
> total_pages: 3,596,011
> files: 1
> risk_noise: clean (15/100, risk_noise_eval_v0.1.0)
> endangered: low (0/100, rescue_priority=0.0)
> engagement_mode: hf_dataset

## Known Sources & Mirrors
- **api_mediawiki**: [MediaWiki Action API](https://zh.wiktionary.org/w/api.php) (`api_json`)
- **hf_dataset**: [Kaikki Wiktionary Ultimate SQLite (HF)](https://huggingface.co/datasets/wave101828228/Kaikki-Wiktionary-Ultimate-SQLite) (`sqlite`)
- **kiwix_zim**: [Kiwix ZIM: wiktionary_zh_all (nopic)](https://lb.download.kiwix.org/zim/wiktionary/wiktionary_zh_all_nopic_2026-12.zim) (`zim`) — 2026-12-08
- **live_web**: [Live website](https://zh.wiktionary.org/wiki/Wiktionary:%E9%A6%96%E9%A1%B5) (`html`)
- **mcp_server**: [wiki-mcp Wikimedia gateway](https://github.com/metasj/wiki-mcp) (`mcp`)
- **official_dump**: [Wikimedia Official XML Dumps](https://dumps.wikimedia.org/zhwiktionary/latest/) (`mediawiki_xml_bz2`)
- **registry_ref**: [WikiStats table: wiktionaries](https://wikistats.wmcloud.org/display.php?t=wiktionaries) (`csv`)

## Risk + Noise & Endangered Status
- Risk+Noise: **15/100** (`clean`, evaluator `risk_noise_eval_v0.1.0`)
- Risk+Noise signals: `quality:high_stub_ratio`
- Endangered: **0/100** (`low`), Rescue priority: **0.0**

## Healthiest Engagement Policy
- Preferred channel: `hf_dataset`
- Recommended rate limit: `1.0 req/s` with `maxlag=5`
- Notes: Prefer dumps.wikimedia.org, Wikimedia Enterprise Structured Contents (HF), or Kiwix ZIMs for bulk reads; use Wikimedia REST/Action API with maxlag=5 & descriptive User-Agent for incremental sync.
