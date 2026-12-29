---
title: "Temporal Difference Learning"
type: concept
group: "Training and Optimization"
origin: catalog-expansion
tags: [training, rl]
aliases: ["TD learning", "Q-learning", "SARSA"]
catalog_sources: [scholarpedia-ml]
---

# Temporal Difference Learning

## Definition

A family of model-free reinforcement learning methods that update value estimates by bootstrapping from subsequent estimated values before an episode ends.

## Context

Introduced by Richard Sutton (1988), TD learning combines ideas from Monte Carlo sampling and dynamic programming. It underpins Q-learning, SARSA, TD(lambda), and the value-critic heads in actor-critic and PPO implementations.

## Key ideas

- Learns from the temporal-difference error between predicted value and observed reward plus discounted next-state value.
- Supports online, step-by-step updates without requiring an explicit transition model of the environment.
- Combining off-policy TD bootstrapping with deep function approximation can cause instability ('deadly triad').

## Reference wiki sources

- **[[d:source/omn-scholarpedia-ml|Scholarpedia: Computational Intelligence & Machine Learning]]**: [Temporal difference learning](http://www.scholarpedia.org/article/Temporal_difference_learning)

## Open questions

- Can token-level or step-level temporal-difference critics reliably assign credit across multi-thousand-token reasoning chains?

## Connections

- [[omn/reinforcement-learning]]
- [[omn/policy-gradient-methods]]
- [[omn/reward-hacking]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
