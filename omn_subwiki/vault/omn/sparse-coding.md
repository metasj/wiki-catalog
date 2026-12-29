---
title: "Sparse Coding"
type: concept
group: "Representations"
origin: catalog-expansion
tags: [representation, interpretability, foundations]
aliases: ["Dictionary learning", "Sparse representation"]
catalog_sources: [scholarpedia-ml]
---

# Sparse Coding

## Definition

Representing signals as linear combinations of a small number of active basis elements drawn from an overcomplete dictionary.

## Context

Originally proposed in computational neuroscience (Olshausen & Field, 1996) to explain V1 receptive fields, sparse coding experienced a major renaissance in [[omn/mechanistic-interpretability|mechanistic interpretability]] via Sparse Autoencoders (SAEs) trained to decompose [[omn/superposition|superposed]] LLM activations into monosemantic features.

## Key ideas

- Overcomplete dictionaries allow far more concepts than embedding dimensions when activations are sparse.
- Balances reconstruction fidelity against an L1 or top-k sparsity penalty.
- Connects neuroscience, compressed sensing, and modern LLM feature dictionaries.

## Reference wiki sources

- **[[d:source/omn-scholarpedia-ml|Scholarpedia: Computational Intelligence & Machine Learning]]**: [Sparse coding](http://www.scholarpedia.org/article/Sparse_coding)

## Open questions

- Do sparse autoencoder dictionaries recover true causal computational units of a Transformer or merely convenient descriptive bases?

## Connections

- [[omn/superposition]]
- [[omn/polysemanticity]]
- [[omn/mechanistic-interpretability]]
- [[omn/autoencoders]]
- [[omn/dimensionality-reduction]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
