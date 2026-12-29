---
title: "Backpropagation"
type: concept
group: "Training and Optimization"
origin: catalog-expansion
tags: [training, optimization, foundations]
aliases: ["Reverse-mode automatic differentiation", "Backprop"]
catalog_sources: [ml-glossary]
---

# Backpropagation

## Definition

An efficient reverse-mode automatic differentiation algorithm that computes gradients of a scalar loss with respect to every weight in a neural network via the chain rule.

## Context

Popularized for neural networks by Rumelhart, Hinton, and Williams (1986), backpropagation computes exact gradients in a single backward pass whose cost is a small constant multiple of [[omn/forward-propagation|forward propagation]]. Memory requirements for storing intermediate activations motivate activation checkpointing and [[omn/efficient-attention|FlashAttention]].

## Key ideas

- Reuses intermediate sensitivities layer by layer from outputs back to inputs.
- Forms the core of modern autograd frameworks (PyTorch, JAX).
- Can suffer from vanishing or exploding gradients in very deep or recurrent networks without [[omn/residual-networks|skip connections]] and normalization.

## Reference wiki sources

- **[[d:source/omn-ml-glossary|ML Glossary (ml-cheatsheet)]]**: [Backpropagation](https://ml-cheatsheet.readthedocs.io/en/latest/backpropagation.html)

## Open questions

- Can biologically plausible or forward-only local learning algorithms ever match backpropagation's compute efficiency at frontier scale?

## Connections

- [[omn/forward-propagation]]
- [[omn/gradient-descent]]
- [[omn/optimizers]]
- [[omn/deep-learning]]
- [[omn/residual-networks]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
