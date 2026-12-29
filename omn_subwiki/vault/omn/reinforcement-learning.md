---
title: "Reinforcement Learning"
type: concept
group: "Training and Optimization"
origin: catalog-expansion
tags: [training, rl]
aliases: ["RL"]
catalog_sources: [wikipedia-ai]
---

# Reinforcement Learning

## Definition

Learning a policy for sequential decision-making by interacting with an environment to maximize cumulative expected reward.

## Context

Formulated around Markov Decision Processes (MDPs), reinforcement learning balances exploration and exploitation via value estimation ([[omn/temporal-difference-learning|TD learning]]) or direct [[omn/policy-gradient-methods|policy gradients]]. In modern language models, RL powers preference alignment ([[omn/instruction-tuning|RLHF]]) and verifiable reasoning optimization ([[omn/grpo|GRPO]]).

## Key ideas

- Agents observe states, take actions, and receive scalar rewards that may be delayed over long horizons.
- Value-based, policy-gradient, and actor-critic families trade off sample efficiency, variance, and stability.
- Misspecified reward proxies can induce [[omn/reward-hacking|reward hacking]] rather than intended behavior.

## Reference wiki sources

- **[[d:source/omn-wikipedia-ai|Wikipedia: AI, ML & NLP Glossaries and Outlines]]**: [Reinforcement learning](https://en.wikipedia.org/wiki/Reinforcement_learning)

## Open questions

- How can reinforcement learning scale reliably to open-ended, long-horizon tasks where rewards are sparse or hard to verify?

## Connections

- [[omn/policy-gradient-methods]]
- [[omn/temporal-difference-learning]]
- [[omn/instruction-tuning]]
- [[omn/grpo]]
- [[omn/reward-hacking]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
