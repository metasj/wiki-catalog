---
title: "Neuron Polysemanticity"
type: concept
group: "Evaluation and Interpretability"
origin: catalog-expansion
tags: [interpretability, mechanistic]
aliases: ["Polysemantic neurons", "Monosemanticity"]
catalog_sources: [neel-mech-interp]
---

# Neuron Polysemanticity

## Definition

The property of a single neural network unit activating strongly for multiple unrelated, distinct concepts rather than a single interpretable feature.

## Context

Observed across both vision networks and Transformer MLP layers, polysemanticity frustrated early efforts to label individual neurons. [[omn/superposition|Superposition]] provides the leading explanation: neurons are privileged or rotated bases through which more sparse features than neurons are compressed.

## Key ideas

- Contrasts with monosemantic neurons or features that correspond cleanly to one concept.
- Can arise from superposition, incidental training correlation, or redundant capacity.
- Sparse dictionary learning and transcoders aim to map polysemantic neuron activations into monosemantic feature bases.

## Reference wiki sources

- **[[d:source/omn-neel-mech-interp|Mechanistic Interpretability Explainer & Glossary (Neel Nanda)]]**: [Neuron polysemanticity](https://www.neelnanda.io/mechanistic-interpretability/glossary)

## Open questions

- Can architectural changes during pretraining encourage monosemanticity without incurring an unacceptable performance penalty?

## Connections

- [[omn/superposition]]
- [[omn/mechanistic-interpretability]]
- [[omn/sparse-coding]]
- [[omn/interpretability]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
