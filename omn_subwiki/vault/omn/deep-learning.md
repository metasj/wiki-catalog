---
title: "Deep Learning"
type: concept
group: "Foundations and Theory"
origin: catalog-expansion
tags: [foundations, architecture]
aliases: ["DL", "Deep neural networks"]
catalog_sources: [wikipedia-ai]
---

# Deep Learning

## Definition

Machine learning based on multi-layer artificial neural networks that learn hierarchical representations directly from raw inputs.

## Context

Unlike classical feature-engineered pipelines, deep networks compose nonlinear layers trained end-to-end with [[omn/backpropagation|backpropagation]]. Breakthroughs in [[omn/convolutional-neural-networks|CNNs]], [[omn/recurrent-neural-networks|RNNs]], [[omn/residual-networks|residual connections]], and the [[omn/transformer|Transformer]] unified vision, speech, and language under scalable representation learning.

## Key ideas

- Depth enables compositional feature hierarchies from low-level tokens or edges to abstract semantics.
- Trainability at scale depends on [[omn/activation-functions|nonlinear activations]], [[omn/residual-networks|skip connections]], normalization, and GPU/TPU parallelism.
- Empirical [[omn/scaling-laws|scaling laws]] show smooth loss improvements as parameters, data, and compute grow together.

## Reference wiki sources

- **[[d:source/omn-wikipedia-ai|Wikipedia: AI, ML & NLP Glossaries and Outlines]]**: [Deep learning](https://en.wikipedia.org/wiki/Deep_learning)

## Open questions

- What architectural inductive biases remain necessary when data and compute scale by further orders of magnitude?

## Connections

- [[omn/machine-learning]]
- [[omn/artificial-neural-network]]
- [[omn/backpropagation]]
- [[omn/transformer]]
- [[omn/scaling-laws]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
