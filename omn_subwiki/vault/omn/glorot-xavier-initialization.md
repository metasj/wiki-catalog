---
title: "Variance-Preserving Weight Initialization (Glorot/He)"
type: concept
group: "Training and Optimization"
origin: literature-2000-2026
year: 2010
tags: [training, optimization, architecture]
primary_source: "https://proceedings.mlr.press/v9/glorot10a.html"
---

# Variance-Preserving Weight Initialization (Glorot/He)

*Added from the 2010 literature gap brainstorm ([[omn/literature-2000-2026]]).*

## Definition

Principled initialization schemes that scale initial layer weights inversely with fan-in and fan-out so forward activations and backward gradients neither vanish nor explode across depth.

## Historical significance

Solved one of the core obstacles to training deep networks from scratch and evolved into Maximal Update Parameterization (muP) for width-transferable LLM hyperparameter scaling.

## Primary literature

- [Glorot & Bengio (2010), Understanding the Difficulty of Training Deep Feedforward Neural Networks, AISTATS 2010](https://proceedings.mlr.press/v9/glorot10a.html)

## Open questions

- Can initialization and parameterization theory completely eliminate per-scale hyperparameter tuning for trillion-parameter models?

## Connections

- [[omn/deep-learning]]
- [[omn/backpropagation]]
- [[omn/activation-functions]]
- [[omn/literature-2000-2026|Literature Brainstorm (2000–2026)]]
- [[omn/union-index|Union Index]]
- [[omn/Contents]]
