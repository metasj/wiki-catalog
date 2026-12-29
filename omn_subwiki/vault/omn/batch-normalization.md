---
title: "Batch Normalization"
type: concept
group: "Architectures"
origin: catalog-expansion
tags: [architecture, training, optimization]
aliases: ["BatchNorm", "LayerNorm", "RMSNorm"]
catalog_sources: [d2l]
---

# Batch Normalization

## Definition

A normalization layer that rescales and shifts intermediate layer activations using mini-batch mean and variance statistics to stabilize and accelerate deep network training.

## Context

Introduced by Ioffe and Szegedy (2015), BatchNorm transformed vision CNN training by permitting higher learning rates and smoother optimization landscapes. In NLP and [[omn/transformer|Transformers]], variable sequence lengths and autoregressive decoding led to per-token normalization layers—LayerNorm and RMSNorm—replacing BatchNorm.

## Key ideas

- Normalizes activations and applies learnable affine scale and shift parameters.
- Uses running population statistics at inference time, creating train/eval discrepancies if batch sizes are tiny.
- Pre-norm LayerNorm/RMSNorm placement is now standard for stable deep Transformer training.

## Reference wiki sources

- **[[d:source/omn-d2l|Dive into Deep Learning (D2L.ai)]]**: [Batch Normalization](https://d2l.ai/chapter_convolutional-modern/batch-norm.html)

## Open questions

- Can normalization-free Transformer initializations or dynamic tanh layers eliminate the systems overhead of RMSNorm at scale?

## Connections

- [[omn/residual-networks]]
- [[omn/convolutional-neural-networks]]
- [[omn/transformer]]
- [[omn/optimizers]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
