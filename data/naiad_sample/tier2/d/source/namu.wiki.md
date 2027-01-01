---
title: Namuwiki
source: https://namu.wiki/
license: CC-BY-NC-SA-2.0-KR
language: ko
qid: Q19832200
tags: [tier-2, farm-independent, engine-theseed, risk-clean, lang-ko]
---
# Namuwiki

Korean-language general & pop-culture encyclopedia

> [!infobox] Namuwiki
> wiki_id: namu.wiki
> tier: 2
> kind: wiki
> engine: theseed
> farm: independent
> license: CC-BY-NC-SA-2.0-KR (curated_list)
> good_pages: 1,200,000
> total_pages: 2,000,000
> files: 0
> risk_noise: clean (0/100, risk_noise_eval_v0.1.0)
> endangered: low (23/100, rescue_priority=139.82)
> engagement_mode: polite_web_crawl

## Known Sources & Mirrors
- **hf_dataset**: [heegyu/namuwiki](https://huggingface.co/datasets/heegyu/namuwiki) (`parquet`)
- **hf_dataset**: [wseo/namuwiki](https://huggingface.co/datasets/wseo/namuwiki) (`parquet`)
- **live_web**: [Live website](https://namu.wiki/) (`html`)
- **registry_ref**: [kowiki: 한국어_위키_목록](https://ko.wikipedia.org/wiki/한국어_위키_목록) (`wikitext`)
- **registry_ref**: [Wikidata Q19832999](https://www.wikidata.org/wiki/Q19832999) (`sparql`)

## Risk + Noise & Endangered Status
- Risk+Noise: **0/100** (`clean`, evaluator `risk_noise_eval_v0.1.0`)
- Endangered: **23/100** (`low`), Rescue priority: **139.82**
- Endangered factors: `self_hosted_single_operator_risk`, `zero_active_users_high_content`

## Healthiest Engagement Policy
- Preferred channel: `polite_web_crawl`
- Recommended rate limit: `0.5 req/s`

## Future Public Domain / Cultural Snapshot Readiness
- Cultural snapshot coverage: `full_dump`
- Integration readiness: `custom_parser_needed`
- Estimated PD horizon: `2120`
- Notes: CC BY-NC-SA 2.0 KR; uses NamuMark syntax (TheSeed engine). Regular community JSON dumps exist.
