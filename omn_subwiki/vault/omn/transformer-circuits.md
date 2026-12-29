---
title: "Transformer Circuits"
type: concept
group: "Evaluation and Interpretability"
origin: catalog-expansion
tags: [interpretability, architecture, mechanistic]
aliases: ["QK and OV circuits", "Residual stream circuits"]
catalog_sources: [neel-mech-interp]
---

# Transformer Circuits

## Definition

A mathematical framework decomposing Transformers into an additive residual stream communicated between independent attention heads (split into QK and OV circuits) and MLP layers.

## Context

Introduced by Elhage et al. (2021), the circuits view replaces the standard layer-by-layer picture with a sum of paths through the network: each attention head's QK circuit decides *where* to attend, while its OV circuit decides *what* information to move from source to destination tokens.

## Key ideas

- The residual stream acts as a shared linear communication bus written to additively by every component.
- Attention heads compose via Q-, K-, and V-composition to build multi-step algorithms like [[omn/induction-heads|induction heads]] and Indirect Object Identification.
- Enables exact path decomposition and [[omn/direct-logit-attribution|direct logit attribution]].

## Reference wiki sources

- **[[d:source/omn-neel-mech-interp|Mechanistic Interpretability Explainer & Glossary (Neel Nanda)]]**: [Transformer Circuits](https://www.neelnanda.io/mechanistic-interpretability/glossary)

## Open questions

- Can automated circuit discovery scale cleanly to 100+ layer frontier models with millions of sparse features?

## Connections

- [[omn/mechanistic-interpretability]]
- [[omn/induction-heads]]
- [[omn/residual-networks]]
- [[omn/direct-logit-attribution]]
- [[omn/activation-patching]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
