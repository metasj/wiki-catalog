---
title: "Activation Functions"
type: concept
group: "Architectures"
origin: catalog-expansion
tags: [architecture, foundations]
aliases: ["Nonlinearity", "ReLU", "GELU", "SwiGLU", "Sigmoid"]
catalog_sources: [ml-glossary]
---

# Activation Functions

## Definition

Elementwise nonlinear functions applied inside neural network layers so that stacking layers increases expressive power beyond a single linear transformation.

## Context

Early networks used saturating sigmoid and tanh functions, which contributed to vanishing gradients. ReLU enabled deep [[omn/convolutional-neural-networks|CNNs]], while smooth and gated variants—GELU, SiLU/Swish, and SwiGLU—became standard in modern [[omn/transformer|Transformer]] feed-forward blocks.

## Key ideas

- Without nonlinear activations, any multi-layer neural network collapses algebraically to one linear map.
- Smooth gated units like SwiGLU improve LLM pretraining loss per FLOP over vanilla ReLU.
- Choice of activation affects gradient flow, dead neurons, and [[omn/mechanistic-interpretability|neuron interpretability]].

## Reference wiki sources

- **[[d:source/omn-ml-glossary|ML Glossary (ml-cheatsheet)]]**: [Activation Functions](https://ml-cheatsheet.readthedocs.io/en/latest/activation_functions.html)

## Open questions

- Why do gated linear units (SwiGLU/GEGLU) empirically outperform ungated activations across Transformer scales?

## Connections

- [[omn/artificial-neural-network]]
- [[omn/multilayer-perceptrons]]
- [[omn/transformer]]
- [[omn/backpropagation]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
