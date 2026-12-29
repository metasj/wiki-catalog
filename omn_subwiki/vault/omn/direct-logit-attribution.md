---
title: "Direct Logit Attribution"
type: concept
group: "Evaluation and Interpretability"
origin: catalog-expansion
tags: [interpretability, mechanistic]
aliases: ["DLA", "Logit attribution"]
catalog_sources: [neel-mech-interp]
---

# Direct Logit Attribution

## Definition

Decomposing a Transformer's output logit (or logit difference between two candidate tokens) linearly into the exact additive contributions of each attention head, MLP layer, and embedding.

## Context

Because the final residual stream is the exact sum of outputs from every preceding component, projecting each component's output onto the unembedding direction cleanly identifies which heads and MLPs directly promote or suppress a target prediction.

## Key ideas

- Exact linear decomposition (up to final layer normalization scaling).
- Captures direct effects on output logits but misses indirect effects mediated through downstream layers (which require [[omn/activation-patching|activation patching]]).
- Fast first-pass diagnostic in circuit discovery workflows.

## Reference wiki sources

- **[[d:source/omn-neel-mech-interp|Mechanistic Interpretability Explainer & Glossary (Neel Nanda)]]**: [Direct Logit Attribution](https://www.neelnanda.io/mechanistic-interpretability/glossary)

## Open questions

- How should direct attribution be combined with multi-hop path attribution when analyzing deep 80+ layer models?

## Connections

- [[omn/transformer-circuits]]
- [[omn/logit-lens]]
- [[omn/activation-patching]]
- [[omn/mechanistic-interpretability]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
