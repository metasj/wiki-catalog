---
title: "Optimization Algorithms for Neural Networks"
type: concept
group: "Training and Optimization"
origin: catalog-expansion
tags: [training, optimization]
aliases: ["Adam", "AdamW", "RMSProp", "AdaGrad", "Momentum"]
catalog_sources: [ml-glossary]
---

# Optimization Algorithms for Neural Networks

## Definition

Algorithms that transform raw parameter gradients into parameter updates using momentum, adaptive per-parameter learning rates, or curvature approximations.

## Context

Building on [[omn/gradient-descent|SGD]], optimizers such as AdaGrad, RMSProp, Adam, and decoupled-weight-decay AdamW adapt step sizes to gradient history. AdamW became the default optimizer for [[omn/transformer|Transformer]] pretraining, while memory-efficient variants (Adafactor, 8-bit Adam) and matrix-preconditioned optimizers (Shampoo, Muon) target large-scale efficiency.

## Key ideas

- First-moment momentum smooths noisy mini-batch gradients; second-moment scaling normalizes differing parameter scales.
- Optimizer states (e.g., Adam's two float32 moments) often consume more GPU memory than model weights during training.
- Learning-rate schedules (warmup + cosine or WSD decay) strongly interact with optimizer stability.

## Reference wiki sources

- **[[d:source/omn-ml-glossary|ML Glossary (ml-cheatsheet)]]**: [Optimizers](https://ml-cheatsheet.readthedocs.io/en/latest/optimizers.html)

## Open questions

- How much of the empirical advantage of AdamW over SGD on Transformers stems from heavy-tailed class/token frequency imbalance versus layerwise Hessian structure?

## Connections

- [[omn/gradient-descent]]
- [[omn/backpropagation]]
- [[omn/regularization]]
- [[omn/pretraining]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
