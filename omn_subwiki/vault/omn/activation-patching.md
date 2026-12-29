---
title: "Activation Patching"
type: concept
group: "Evaluation and Interpretability"
origin: catalog-expansion
tags: [interpretability, mechanistic, causal]
aliases: ["Causal tracing", "Interchange intervention", "Path patching"]
catalog_sources: [neel-mech-interp]
---

# Activation Patching

## Definition

A causal interpretability technique that runs a model on a clean and corrupted input, swaps specific internal activations between runs, and measures the effect on the output.

## Context

Also known as causal tracing (Meng et al., 2022) or interchange intervention (Geiger et al., 2021), activation patching distinguishes components that are merely correlated with a behavior from those causally necessary to produce it. Faster linear approximations include attribution patching.

## Key ideas

- Pinpoints exact layers, token positions, and attention heads mediating a behavior (e.g., factual recall or IOI).
- Path patching isolates effects along specific edges between upstream and downstream components.
- Results depend sensitively on choosing an appropriate counterfactual corruption distribution.

## Reference wiki sources

- **[[d:source/omn-neel-mech-interp|Mechanistic Interpretability Explainer & Glossary (Neel Nanda)]]**: [Activation Patching](https://www.neelnanda.io/mechanistic-interpretability/glossary)

## Open questions

- How can activation patching avoid false negatives caused by backup circuits (self-repair / Hydra effect) in large Transformers?

## Connections

- [[omn/mechanistic-interpretability]]
- [[omn/transformer-circuits]]
- [[omn/direct-logit-attribution]]
- [[omn/interpretability]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
