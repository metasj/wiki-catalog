---
title: "Layer Normalization"
type: concept
group: "Architectures"
origin: literature-2000-2026
year: 2016
tags: [architecture, optimization]
primary_source: "https://arxiv.org/abs/1607.06450"
---

# Layer Normalization

*Added from the 2016 literature gap brainstorm ([[omn/literature-2000-2026]]).*

## Definition

Normalizing activations across all hidden features of a single token/example independently of batch size, removing BatchNorm's cross-batch dependency.

## Historical significance

Became an indispensable stabilizing component of every Transformer block (later streamlined into RMSNorm in modern LLMs).

## Primary literature

- [Ba, Kiros, & Hinton (2016), Layer Normalization, arXiv:1607.06450](https://arxiv.org/abs/1607.06450)

## Open questions

- How do LayerNorm/RMSNorm nonlinearities interact with linear feature representations in mechanistic interpretability?

## Connections

- [[omn/batch-normalization]]
- [[omn/transformer]]
- [[omn/residual-networks]]
- [[omn/literature-2000-2026|Literature Brainstorm (2000–2026)]]
- [[omn/union-index|Union Index]]
- [[omn/Contents]]
