---
title: "Logit Lens"
type: concept
group: "Evaluation and Interpretability"
origin: catalog-expansion
tags: [interpretability, mechanistic]
aliases: ["Tuned lens", "Intermediate unembedding"]
catalog_sources: [neel-mech-interp]
---

# Logit Lens

## Definition

An inspection technique that applies a Transformer's final layer normalization and unembedding matrix directly to intermediate residual-stream layers to read out evolving next-token predictions.

## Context

Introduced by nostalgebraist (2020), the logit lens showed that decoder Transformers iteratively refine a token distribution in vocabulary space across depth. The Tuned Lens (Belrose et al., 2023) adds learned per-layer affine translators to correct rotational drift in early layers.

## Key ideas

- Reveals when during the forward pass a model settles on an answer or retrieves a fact.
- Supports the view of the residual stream as a shared, gradually refined representation space.
- Useful for diagnosing early-exit opportunities and internal reasoning steps.

## Reference wiki sources

- **[[d:source/omn-neel-mech-interp|Mechanistic Interpretability Explainer & Glossary (Neel Nanda)]]**: [Logit lens](https://www.neelnanda.io/mechanistic-interpretability/glossary)

## Open questions

- To what extent do intermediate logit-lens predictions reflect true internal computation versus surface projections of residual subspaces?

## Connections

- [[omn/transformer-circuits]]
- [[omn/direct-logit-attribution]]
- [[omn/mechanistic-interpretability]]
- [[omn/residual-networks]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
