---
title: "Proximal Policy Optimization (PPO)"
type: concept
group: "Training and Optimization"
origin: literature-2000-2026
year: 2017
tags: [rl, optimization, post-training]
primary_source: "https://arxiv.org/abs/1707.06347"
---

# Proximal Policy Optimization (PPO)

*Added from the 2017 literature gap brainstorm ([[omn/literature-2000-2026]]).*

## Definition

A first-order actor-critic policy-gradient algorithm that stabilizes reinforcement learning by clipping the probability ratio between updated and old policies within a trust-region interval.

## Historical significance

Replaced complex second-order TRPO as the default general-purpose RL algorithm and served as the primary policy optimizer for InstructGPT and early RLHF.

## Primary literature

- [Schulman, Wolski, Dhariwal, Radford, & Klimov (2017), Proximal Policy Optimization Algorithms, arXiv:1707.06347](https://arxiv.org/abs/1707.06347)

## Open questions

- In what LLM post-training settings does a learned value critic (PPO) still outperform critic-free group estimators like GRPO?

## Connections

- [[omn/policy-gradient-methods]]
- [[omn/grpo]]
- [[omn/instruction-tuning]]
- [[omn/reinforcement-learning]]
- [[omn/literature-2000-2026|Literature Brainstorm (2000–2026)]]
- [[omn/union-index|Union Index]]
- [[omn/Contents]]
