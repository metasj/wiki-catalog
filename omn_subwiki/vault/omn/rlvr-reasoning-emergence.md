---
title: "Reinforcement Learning with Verifiable Rewards (RLVR)"
type: concept
group: "Training and Optimization"
origin: literature-2000-2026
year: 2025
tags: [rl, reasoning, post-training]
primary_source: "https://arxiv.org/abs/2501.12948"
---

# Reinforcement Learning with Verifiable Rewards (RLVR)

*Added from the 2025 literature gap brainstorm ([[omn/literature-2000-2026]]).*

## Definition

Post-training language models at scale using pure reinforcement learning against deterministic, rule-based verifiers (math answers, unit tests, formal checkers) rather than learned human preference reward models.

## Historical significance

DeepSeek-R1 demonstrated that pure RLVR with GRPO spontaneously elicits self-verification, backtracking, and extended test-time thinking—and that those reasoning traces can be distilled cleanly into small dense models.

## Primary literature

- [DeepSeek-AI (2025), DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning, arXiv:2501.12948](https://arxiv.org/abs/2501.12948)

## Open questions

- How can RLVR extend beyond formally verifiable math and code into open-ended scientific, legal, and creative domains?

## Connections

- [[omn/grpo]]
- [[omn/post-training]]
- [[omn/test-time-compute-scaling]]
- [[omn/chain-of-thought]]
- [[omn/knowledge-distillation]]
- [[omn/literature-2000-2026|Literature Brainstorm (2000–2026)]]
- [[omn/union-index|Union Index]]
- [[omn/Contents]]
