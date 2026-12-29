---
title: Stack Exchange Network (180+ Q&A sites)
source: https://stackexchange.com/sites
license: CC-BY-SA-4.0
language: mul
qid: Q3495447
tags: [tier-1, farm-stackexchange, engine-custom, risk-clean, lang-mul]
---
# Stack Exchange Network (180+ Q&A sites)

Q&A across programming, math, physics, history, linguistics, cooking, etc.

> [!infobox] Stack Exchange Network (180+ Q&A sites)
> wiki_id: stackexchange.com
> tier: 1
> kind: qa_corpus
> engine: custom
> farm: stackexchange
> license: CC-BY-SA-4.0 (verified_api)
> good_pages: 25,000,000
> total_pages: 60,000,000
> files: 0
> risk_noise: clean (0/100, risk_noise_eval_v0.1.0)
> endangered: low (15/100, rescue_priority=110.97)
> engagement_mode: hf_dataset

## Known Sources & Mirrors
- **hf_dataset**: [Common Pile StackExchange](https://huggingface.co/datasets/common-pile/stack_exchange) (`jsonl_gz`)
- **live_web**: [Live website](https://stackexchange.com/sites) (`html`)
- **official_dump**: [Internet Archive Stack Exchange XML data dumps](https://archive.org/details/stackexchange) (`xml_7z`)

## Risk + Noise & Endangered Status
- Risk+Noise: **0/100** (`clean`, evaluator `risk_noise_eval_v0.1.0`)
- Endangered: **15/100** (`low`), Rescue priority: **110.97**
- Endangered factors: `zero_active_users_high_content`

## Healthiest Engagement Policy
- Preferred channel: `hf_dataset`
- Recommended rate limit: `1.0 req/s`
