---
title: "Policy Gradient Methods"
type: concept
group: "Training and Optimization"
origin: catalog-expansion
tags: [training, rl, optimization]
aliases: ["REINFORCE", "PPO", "Policy optimization"]
catalog_sources: [scholarpedia-ml]
---

# Policy Gradient Methods

## Definition

Reinforcement learning algorithms that directly parameterize a stochastic policy and optimize expected return by gradient ascent.

## Context

Starting from REINFORCE and the policy gradient theorem (Sutton et al., 2000), modern variants like TRPO, PPO, and [[omn/grpo|GRPO]] stabilize updates with clipped trust regions and advantage baselines. Policy gradient methods are the primary RL engine behind [[omn/instruction-tuning|RLHF]] and reasoning-model post-training.

## Key ideas

- Estimates gradients of expected reward using log-probabilities weighted by return or advantage.
- Baselines and critic networks (actor-critic) reduce gradient variance without introducing bias.
- KL-divergence penalties keep updated language policies close to a reference pretrained model.

## Reference wiki sources

- **[[d:source/omn-scholarpedia-ml|Scholarpedia: Computational Intelligence & Machine Learning]]**: [Policy gradient methods](http://www.scholarpedia.org/article/Policy_gradient_methods)

## Open questions

- How sensitive is LLM post-training to on-policy RL (PPO/GRPO) versus offline preference objectives like DPO?

## Connections

- [[omn/reinforcement-learning]]
- [[omn/temporal-difference-learning]]
- [[omn/grpo]]
- [[omn/instruction-tuning]]
- [[omn/post-training]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
