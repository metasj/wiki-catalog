---
title: English Wiktionary
source: https://en.wiktionary.org/wiki/Wiktionary:Main_Page
license: CC-BY-SA-4.0
language: en
tags: [tier-1, farm-wikimedia, engine-mediawiki, risk-clean, lang-en]
---
# English Wiktionary

> [!infobox] English Wiktionary
> wiki_id: en.wiktionary.org
> tier: 1
> kind: wiki
> engine: MediaWiki 1.48.0-wmf.9
> farm: wikimedia
> license: CC-BY-SA-4.0 (verified_api)
> good_pages: 10,536,544
> total_pages: 12,826,603
> files: 19
> risk_noise: clean (15/100, risk_noise_eval_v0.1.0)
> endangered: low (0/100, rescue_priority=0.0)
> engagement_mode: hf_dataset

## Known Sources & Mirrors
- **api_mediawiki**: [MediaWiki Action API](https://en.wiktionary.org/w/api.php) (`api_json`)
- **hf_dataset**: [Kaikki Wiktionary Ultimate SQLite (HF)](https://huggingface.co/datasets/wave101828228/Kaikki-Wiktionary-Ultimate-SQLite) (`sqlite`)
- **kiwix_zim**: [Kiwix ZIM: wiktionary_en_all (nopic)](https://lb.download.kiwix.org/zim/wiktionary/wiktionary_en_all_nopic_2026-11.zim) (`zim`) — 2026-11-02
- **live_web**: [Live website](https://en.wiktionary.org/wiki/Wiktionary:Main_Page) (`html`)
- **mcp_server**: [wiki-mcp Wikimedia gateway](https://github.com/metasj/wiki-mcp) (`mcp`)
- **official_dump**: [Wikimedia Official XML Dumps](https://dumps.wikimedia.org/enwiktionary/latest/) (`mediawiki_xml_bz2`)
- **registry_ref**: [WikiStats table: wiktionaries](https://wikistats.wmcloud.org/display.php?t=wiktionaries) (`csv`)

## Risk + Noise & Endangered Status
- Risk+Noise: **15/100** (`clean`, evaluator `risk_noise_eval_v0.1.0`)
- Risk+Noise signals: `quality:high_stub_ratio`
- Endangered: **0/100** (`low`), Rescue priority: **0.0**

## Healthiest Engagement Policy
- Preferred channel: `hf_dataset`
- Recommended rate limit: `1.0 req/s` with `maxlag=5`
- Notes: Prefer dumps.wikimedia.org, Wikimedia Enterprise Structured Contents (HF), or Kiwix ZIMs for bulk reads; use Wikimedia REST/Action API with maxlag=5 & descriptive User-Agent for incremental sync.
