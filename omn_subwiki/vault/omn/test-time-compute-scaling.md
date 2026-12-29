---
title: "Test-Time Compute Scaling"
type: concept
group: "Generation and Control"
origin: literature-2000-2026
year: 2024
tags: [reasoning, scaling, inference]
primary_source: "https://arxiv.org/abs/2408.03314"
---

# Test-Time Compute Scaling

*Added from the 2024 literature gap brainstorm ([[omn/literature-2000-2026]]).*

## Definition

Allocating variable extra computation at inference time—via iterative revision, extended chain-of-thought, or verifier-guided search—as a second scaling axis complementary to pretraining compute.

## Historical significance

Established formal compute-optimal trade-offs between model size and inference compute right as reasoning models (OpenAI o1, DeepSeek-R1) unlocked a new paradigm of inference-time scaling.

## Primary literature

- [Snell, Lee, Xu, & Kumar (2024), Scaling LLM Test-Time Compute Optimally Can Be More Effective Than Scaling Model Parameters, arXiv:2408.03314](https://arxiv.org/abs/2408.03314)

## Open questions

- Where do inference-time thinking tokens hit hard diminishing returns compared to weight-updating test-time training?

## Connections

- [[omn/scaling-laws]]
- [[omn/chain-of-thought]]
- [[omn/tree-of-thoughts]]
- [[omn/grpo]]
- [[omn/literature-2000-2026|Literature Brainstorm (2000–2026)]]
- [[omn/union-index|Union Index]]
- [[omn/Contents]]
