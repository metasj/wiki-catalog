---
title: "Direct Preference Optimization (DPO)"
type: concept
group: "Training and Optimization"
origin: literature-2000-2026
year: 2023
tags: [post-training, alignment, optimization]
primary_source: "https://arxiv.org/abs/2305.18290"
---

# Direct Preference Optimization (DPO)

*Added from the 2023 literature gap brainstorm ([[omn/literature-2000-2026]]).*

## Definition

An RL-free preference alignment algorithm that analytically eliminates the explicit reward model in KL-constrained RLHF, reducing preference optimization to a simple supervised binary cross-entropy loss on chosen vs. rejected response pairs.

## Historical significance

Dramatically simplified LLM preference tuning across the open-source ecosystem and spawned a large family of offline preference objectives (IPO, KTO, ORPO, SimPO).

## Primary literature

- [Rafailov, Sharma, Mitchell, Ermon, Manning, & Finn (2023), Direct Preference Optimization: Your Language Model is Secretly a Reward Model, NeurIPS 2023 (arXiv:2305.18290)](https://arxiv.org/abs/2305.18290)

## Open questions

- When does online on-policy RL (PPO/GRPO) fundamentally beat offline DPO due to distribution shift between static preference datasets and the evolving policy?

## Connections

- [[omn/post-training]]
- [[omn/instruction-tuning]]
- [[omn/policy-gradient-methods]]
- [[omn/ai-alignment]]
- [[omn/literature-2000-2026|Literature Brainstorm (2000–2026)]]
- [[omn/union-index|Union Index]]
- [[omn/Contents]]
