---
title: "Grokking"
type: concept
group: "Training and Optimization"
origin: catalog-expansion
tags: [training, generalization, mechanistic]
aliases: ["Delayed generalization"]
catalog_sources: [neel-mech-interp]
---

# Grokking

## Definition

A training phenomenon in which a neural network initially memorizes its training set with near-random validation accuracy, then suddenly transitions to near-perfect generalization long after training loss has converged.

## Context

Discovered by Power et al. (2022) on small algorithmic datasets (modular arithmetic) and reverse-engineered mechanistically by Nanda et al. (2023), grokking illustrates a competition between fast-forming memorization circuits and slower, lower-norm generalizing circuits favored by [[omn/regularization|weight decay]].

## Key ideas

- Proceeds through distinct phases: memorization, gradual circuit formation, and cleanup of memorizing weights.
- Strongly promoted by weight decay and small training data regimes near the interpolation threshold.
- Provides a controlled laboratory for studying emergent phase transitions and internal algorithm formation.

## Reference wiki sources

- **[[d:source/omn-neel-mech-interp|Mechanistic Interpretability Explainer & Glossary (Neel Nanda)]]**: [Grokking](https://www.neelnanda.io/mechanistic-interpretability/glossary)

## Open questions

- Do analogous hidden phase transitions occur during large-scale natural-language pretraining even when aggregate loss curves look smooth?

## Connections

- [[omn/overfitting]]
- [[omn/regularization]]
- [[omn/mechanistic-interpretability]]
- [[omn/scaling-laws]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
