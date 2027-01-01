---
title: Wiktionnaire
source: https://fr.wiktionary.org/wiki/Wiktionnaire:Page_d%E2%80%99accueil
license: CC-BY-SA-4.0
language: fr
tags: [tier-1, farm-wikimedia, engine-mediawiki, risk-clean, lang-fr]
---
# Wiktionnaire

> [!infobox] Wiktionnaire
> wiki_id: fr.wiktionary.org
> tier: 1
> kind: wiki
> engine: MediaWiki 1.48.0-wmf.9
> farm: wikimedia
> license: CC-BY-SA-4.0 (verified_api)
> good_pages: 7,073,154
> total_pages: 7,967,893
> files: 6
> risk_noise: clean (15/100, risk_noise_eval_v0.1.0)
> endangered: low (0/100, rescue_priority=0.0)
> engagement_mode: hf_dataset

## Known Sources & Mirrors
- **api_mediawiki**: [MediaWiki Action API](https://fr.wiktionary.org/w/api.php) (`api_json`)
- **hf_dataset**: [Kaikki Wiktionary Ultimate SQLite (HF)](https://huggingface.co/datasets/wave101828228/Kaikki-Wiktionary-Ultimate-SQLite) (`sqlite`)
- **kiwix_zim**: [Kiwix ZIM: wiktionary_fr_all (nopic)](https://lb.download.kiwix.org/zim/wiktionary/wiktionary_fr_all_nopic_2026-08.zim) (`zim`) — 2026-08-20
- **live_web**: [Live website](https://fr.wiktionary.org/wiki/Wiktionnaire:Page_d%E2%80%99accueil) (`html`)
- **mcp_server**: [wiki-mcp Wikimedia gateway](https://github.com/metasj/wiki-mcp) (`mcp`)
- **official_dump**: [Wikimedia Official XML Dumps](https://dumps.wikimedia.org/frwiktionary/latest/) (`mediawiki_xml_bz2`)
- **registry_ref**: [WikiStats table: wiktionaries](https://wikistats.wmcloud.org/display.php?t=wiktionaries) (`csv`)

## Risk + Noise & Endangered Status
- Risk+Noise: **15/100** (`clean`, evaluator `risk_noise_eval_v0.1.0`)
- Risk+Noise signals: `quality:high_stub_ratio`
- Endangered: **0/100** (`low`), Rescue priority: **0.0**

## Healthiest Engagement Policy
- Preferred channel: `hf_dataset`
- Recommended rate limit: `1.0 req/s` with `maxlag=5`
- Notes: Prefer dumps.wikimedia.org, Wikimedia Enterprise Structured Contents (HF), or Kiwix ZIMs for bulk reads; use Wikimedia REST/Action API with maxlag=5 & descriptive User-Agent for incremental sync.
