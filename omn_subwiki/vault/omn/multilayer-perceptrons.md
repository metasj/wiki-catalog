---
title: "Multilayer Perceptrons"
type: concept
group: "Architectures"
origin: catalog-expansion
tags: [architecture, foundations]
aliases: ["MLP", "Feedforward neural network", "FFN"]
catalog_sources: [d2l]
---

# Multilayer Perceptrons

## Definition

Feedforward neural networks composed of stacked fully connected linear layers interleaved with elementwise nonlinear activation functions.

## Context

MLPs overcame the linear-separability limits of single-layer perceptrons and remain a critical building block inside every [[omn/transformer|Transformer]] block, where position-wise MLP/FFN layers house the majority of parameters and are widely implicated in factual knowledge storage.

## Key ideas

- Universal approximators for continuous functions on compact domains given sufficient width.
- In Transformers, wide gated MLPs alternate with [[omn/self-attention|self-attention]] layers and can be sparsified into [[omn/mixture-of-experts|Mixture of Experts]].
- Regularized with [[omn/dropout|dropout]] and weight decay.

## Reference wiki sources

- **[[d:source/omn-d2l|Dive into Deep Learning (D2L.ai)]]**: [Multilayer Perceptrons](https://d2l.ai/chapter_multilayer-perceptrons/index.html)

## Open questions

- What exact division of labor exists between MLP key-value memories and attention routing in large Transformers?

## Connections

- [[omn/artificial-neural-network]]
- [[omn/activation-functions]]
- [[omn/transformer]]
- [[omn/mixture-of-experts]]
- [[omn/dropout]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
