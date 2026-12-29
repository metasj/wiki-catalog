---
title: "Model-Agnostic Meta-Learning (MAML)"
type: concept
group: "Training and Optimization"
origin: literature-2000-2026
year: 2017
tags: [training, meta-learning, generalization]
primary_source: "https://arxiv.org/abs/1703.03400"
---

# Model-Agnostic Meta-Learning (MAML)

*Added from the 2017 literature gap brainstorm ([[omn/literature-2000-2026]]).*

## Definition

A bi-level optimization algorithm that learns a parameter initialization explicitly optimized so a few gradient steps on any new task yield strong generalization.

## Historical significance

Became the canonical optimization-based meta-learning algorithm and directly informed recent test-time training (TTT) architectures that update fast weights during inference.

## Primary literature

- [Finn, Abbeel, & Levine (2017), Model-Agnostic Meta-Learning for Fast Adaptation of Deep Networks, ICML 2017](https://arxiv.org/abs/1703.03400)

## Open questions

- How does bi-level meta-learning compare to scale-driven in-context learning for rapid test-time adaptation?

## Connections

- [[omn/metalearning]]
- [[omn/in-context-learning]]
- [[omn/fine-tuning]]
- [[omn/literature-2000-2026|Literature Brainstorm (2000–2026)]]
- [[omn/union-index|Union Index]]
- [[omn/Contents]]
