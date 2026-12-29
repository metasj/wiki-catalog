---
title: "Induction Heads"
type: concept
group: "Evaluation and Interpretability"
origin: catalog-expansion
tags: [interpretability, architecture, mechanistic]
aliases: ["Induction circuit"]
catalog_sources: [neel-mech-interp]
---

# Induction Heads

## Definition

A two-layer attention circuit in Transformers that completes repeated patterns `[A][B] ... [A] -> [B]` by attending to the token that previously followed the current token.

## Context

Discovered by Olsson et al. (2022), induction heads form via a sharp phase change during training that coincides directly with a sudden jump in [[omn/in-context-learning|in-context learning]] performance. A previous-token head writes context into the residual stream, which a second-layer induction head matches via K-composition.

## Key ideas

- Canonical example of multi-layer cross-head composition inside [[omn/transformer-circuits|Transformer circuits]].
- Generalizes beyond literal copying to fuzzy semantic and translation-based pattern completion.
- Serves as a standard model organism for studying emergence and phase transitions in pretraining.

## Reference wiki sources

- **[[d:source/omn-neel-mech-interp|Mechanistic Interpretability Explainer & Glossary (Neel Nanda)]]**: [Induction head](https://www.neelnanda.io/mechanistic-interpretability/glossary)

## Open questions

- How large a fraction of complex few-shot in-context learning in frontier LLMs is driven by generalized induction circuits versus higher-level task vectors?

## Connections

- [[omn/transformer-circuits]]
- [[omn/in-context-learning]]
- [[omn/self-attention]]
- [[omn/mechanistic-interpretability]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
