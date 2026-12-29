---
title: "Highway Networks and Deep Information Flow"
type: concept
group: "Architectures"
origin: literature-2000-2026
year: 2015
tags: [architecture, optimization, history]
primary_source: "https://arxiv.org/abs/1507.06228"
---

# Highway Networks and Deep Information Flow

*Added from the 2015 literature gap brainstorm ([[omn/literature-2000-2026]]).*

## Definition

Very deep feedforward architectures using learned LSTM-inspired transform and carry gates to allow unimpeded information and gradient flow across hundreds of layers.

## Historical significance

First demonstrated training 100+ layer feedforward networks end-to-end, directly preceding ResNet's simplified ungated identity skip connections.

## Primary literature

- [Srivastava, Greff, & Schmidhuber (2015), Training Very Deep Networks, NeurIPS 2015](https://arxiv.org/abs/1507.06228)

## Open questions

- Do learned gated residual highways improve deep Transformer expressivity over plain additive residual streams?

## Connections

- [[omn/residual-networks]]
- [[omn/lstm]]
- [[omn/deep-learning]]
- [[omn/literature-2000-2026|Literature Brainstorm (2000–2026)]]
- [[omn/union-index|Union Index]]
- [[omn/Contents]]
