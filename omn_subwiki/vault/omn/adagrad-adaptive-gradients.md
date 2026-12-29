---
title: "Adaptive Subgradient Optimization (AdaGrad)"
type: concept
group: "Training and Optimization"
origin: literature-2000-2026
year: 2011
tags: [optimization, training]
primary_source: "https://www.jmlr.org/papers/v12/duchi11a.html"
---

# Adaptive Subgradient Optimization (AdaGrad)

*Added from the 2011 literature gap brainstorm ([[omn/literature-2000-2026]]).*

## Definition

An online optimization algorithm that scales each parameter's learning rate inversely with the square root of the sum of its past squared gradients, favoring rare informative features.

## Historical significance

Pioneered per-parameter adaptive learning rates—especially impactful for sparse NLP features—and directly inspired RMSProp, Adam, and AdamW.

## Primary literature

- [Duchi, Hazan, & Singer (2011), Adaptive Subgradient Methods for Online Learning and Stochastic Optimization, JMLR 12:2121–2159](https://www.jmlr.org/papers/v12/duchi11a.html)

## Open questions

- Why do per-parameter diagonal preconditioners work so well on Zipfian language token distributions?

## Connections

- [[omn/optimizers]]
- [[omn/gradient-descent]]
- [[omn/training-data]]
- [[omn/literature-2000-2026|Literature Brainstorm (2000–2026)]]
- [[omn/union-index|Union Index]]
- [[omn/Contents]]
