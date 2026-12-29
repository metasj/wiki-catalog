---
title: "Superposition in Neural Networks"
type: concept
group: "Evaluation and Interpretability"
origin: catalog-expansion
tags: [interpretability, representation, mechanistic]
aliases: ["Feature superposition", "Toy model of superposition"]
catalog_sources: [neel-mech-interp]
---

# Superposition in Neural Networks

## Definition

The phenomenon in which a neural network represents significantly more independent features than it has dimensions by packing them as nearly orthogonal directions in activation space.

## Context

Formalized by Elhage et al. (2022) in 'Toy Models of Superposition,' superposition exploits the Johnson-Lindenstrauss geometry of high-dimensional spaces when features are sparse. It explains why individual neurons appear [[omn/polysemanticity|polysemantic]] and motivated [[omn/sparse-coding|sparse autoencoders]] to recover monosemantic feature directions.

## Key ideas

- High-dimensional spaces contain exponentially many almost-orthogonal vectors.
- Sparsity allows networks to tolerate small interference between co-occurring features in exchange for vastly higher capacity.
- Complicates naive neuron-by-neuron inspection of hidden layers.

## Reference wiki sources

- **[[d:source/omn-neel-mech-interp|Mechanistic Interpretability Explainer & Glossary (Neel Nanda)]]**: [Representations of Features & Superposition](https://www.neelnanda.io/mechanistic-interpretability/glossary)

## Open questions

- Does superposition occur predominantly in feature representations, or also in computational circuits ('computation in superposition')?

## Connections

- [[omn/polysemanticity]]
- [[omn/mechanistic-interpretability]]
- [[omn/sparse-coding]]
- [[omn/transformer-circuits]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
