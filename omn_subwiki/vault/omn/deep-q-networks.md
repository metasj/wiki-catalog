---
title: "Deep Q-Networks (DQN) and Experience Replay"
type: concept
group: "Training and Optimization"
origin: literature-2000-2026
year: 2013
tags: [rl, deep-learning, history]
primary_source: "https://arxiv.org/abs/1312.5602"
---

# Deep Q-Networks (DQN) and Experience Replay

*Added from the 2013 literature gap brainstorm ([[omn/literature-2000-2026]]).*

## Definition

Combining deep convolutional value approximation with experience replay buffers and target networks to learn control policies directly from raw high-dimensional sensory inputs.

## Historical significance

Launched the modern deep reinforcement learning era by stabilizing off-policy TD learning with deep neural networks.

## Primary literature

- [Mnih et al. (2013/2015), Playing Atari with Deep Reinforcement Learning, NeurIPS 2013 Workshop / Nature 2015](https://arxiv.org/abs/1312.5602)

## Open questions

- How can off-policy experience replay be harnessed effectively for long-horizon LLM agent training without distribution collapse?

## Connections

- [[omn/reinforcement-learning]]
- [[omn/temporal-difference-learning]]
- [[omn/convolutional-neural-networks]]
- [[omn/literature-2000-2026|Literature Brainstorm (2000–2026)]]
- [[omn/union-index|Union Index]]
- [[omn/Contents]]
