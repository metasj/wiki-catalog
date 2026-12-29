---
title: "Deep Belief Networks and Layerwise Pretraining"
type: concept
group: "Architectures"
origin: literature-2000-2026
year: 2006
tags: [architecture, history, deep-learning]
primary_source: "https://doi.org/10.1162/neco.2006.18.7.1527"
---

# Deep Belief Networks and Layerwise Pretraining

*Added from the 2006 literature gap brainstorm ([[omn/literature-2000-2026]]).*

## Definition

Multi-layer generative neural networks constructed by greedily stacking Restricted Boltzmann Machines pretrained unsupervised layer by layer before supervised fine-tuning.

## Historical significance

Broke the decade-long belief that deep neural networks could not be trained effectively, launching the modern 'deep learning' brand and wave of research.

## Primary literature

- [Hinton, Osindero, & Teh (2006), A Fast Learning Algorithm for Deep Belief Nets, Neural Computation 18(7):1527–1554](https://doi.org/10.1162/neco.2006.18.7.1527)

## Open questions

- Are there regimes where layerwise progressive growing still reduces total pretraining FLOPs for large Transformers?

## Connections

- [[omn/restricted-boltzmann-machines]]
- [[omn/deep-learning]]
- [[omn/pretraining]]
- [[omn/literature-2000-2026|Literature Brainstorm (2000–2026)]]
- [[omn/union-index|Union Index]]
- [[omn/Contents]]
