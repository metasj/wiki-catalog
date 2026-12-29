---
title: "Loss Functions"
type: concept
group: "Training and Optimization"
origin: catalog-expansion
tags: [training, optimization, foundations]
aliases: ["Objective function", "Cost function", "Risk function"]
catalog_sources: [ml-glossary]
---

# Loss Functions

## Definition

Differentiable scalar functions that quantify the discrepancy between a model's predictions and desired targets, guiding parameter optimization.

## Context

The choice of loss function encodes task geometry and statistical assumptions: mean squared error corresponds to Gaussian likelihood, [[omn/cross-entropy|cross-entropy]] to categorical likelihood, contrastive losses (InfoNCE) align [[omn/sentence-embeddings|embeddings]], and preference losses (DPO) shape [[omn/post-training|LLM behavior]].

## Key ideas

- Bridges probabilistic modeling (maximum likelihood) with continuous optimization.
- Auxiliary losses (e.g., load-balancing in [[omn/mixture-of-experts|MoE]]) enforce structural constraints during training.
- Misalignment between a proxy loss and true human goals leads to [[omn/reward-hacking|specification gaming]].

## Reference wiki sources

- **[[d:source/omn-ml-glossary|ML Glossary (ml-cheatsheet)]]**: [Loss Functions](https://ml-cheatsheet.readthedocs.io/en/latest/loss_functions.html)

## Open questions

- Can we design pretraining losses that reward long-horizon reasoning and world-model consistency more directly than token-by-token cross-entropy?

## Connections

- [[omn/cross-entropy]]
- [[omn/gradient-descent]]
- [[omn/backpropagation]]
- [[omn/regularization]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
