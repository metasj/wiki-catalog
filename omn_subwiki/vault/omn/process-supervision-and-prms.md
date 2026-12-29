---
title: "Process Supervision and Process Reward Models (PRMs)"
type: concept
group: "Training and Optimization"
origin: literature-2000-2026
year: 2023
tags: [reasoning, post-training, alignment]
primary_source: "https://arxiv.org/abs/2305.20050"
---

# Process Supervision and Process Reward Models (PRMs)

*Added from the 2023 literature gap brainstorm ([[omn/literature-2000-2026]]).*

## Definition

Rewarding each intermediate reasoning step rather than only the final answer (outcome supervision) to train Process Reward Models that verify and guide multi-step mathematical and logical derivations.

## Historical significance

Showed strong gains for test-time reranking and reduced plausible-sounding reasoning errors, informing both test-time compute scaling and debates over outcome-vs-process RLVR.

## Primary literature

- [Lightman et al. (2023), Let's Verify Step by Step, ICLR 2024 (arXiv:2305.20050)](https://arxiv.org/abs/2305.20050)

## Open questions

- Are Process Reward Models vulnerable to reward hacking during RL training compared to simple verifiable outcome rewards?

## Connections

- [[omn/chain-of-thought]]
- [[omn/reward-hacking]]
- [[omn/scalable-oversight]]
- [[omn/tree-of-thoughts]]
- [[omn/literature-2000-2026|Literature Brainstorm (2000–2026)]]
- [[omn/union-index|Union Index]]
- [[omn/Contents]]
