---
title: "Residual Networks"
type: concept
group: "Architectures"
origin: catalog-expansion
tags: [architecture, foundations]
aliases: ["ResNet", "Skip connections", "Residual stream"]
catalog_sources: [d2l]
---

# Residual Networks

## Definition

Deep neural architectures that add identity shortcut (skip) connections around layers so each block learns a residual perturbation `x + F(x)` rather than a full transformation.

## Context

Introduced by He et al. (2015) to train 100+ layer vision networks without degradation, residual connections became equally foundational to the [[omn/transformer|Transformer]]. In [[omn/mechanistic-interpretability|mechanistic interpretability]], the additive highway formed by skip connections is analyzed as the 'residual stream.'

## Key ideas

- Identity shortcuts provide an unimpeded gradient highway during [[omn/backpropagation|backpropagation]].
- Enables scaling depth to hundreds of layers without optimization collapse.
- Turns a Transformer into an additive composition of attention and MLP contributions.

## Reference wiki sources

- **[[d:source/omn-d2l|Dive into Deep Learning (D2L.ai)]]**: [Residual Networks (ResNet) and ResNeXt](https://d2l.ai/chapter_convolutional-modern/resnet.html)

## Open questions

- How does residual stream scaling (e.g., hyper-connections or learned residual weights) change feature geometry across depth?

## Connections

- [[omn/deep-learning]]
- [[omn/convolutional-neural-networks]]
- [[omn/transformer]]
- [[omn/transformer-circuits]]
- [[omn/batch-normalization]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
