---
title: "Adam Optimizer"
type: concept
group: "Training and Optimization"
origin: literature-2000-2026
year: 2014
tags: [optimization, training]
primary_source: "https://arxiv.org/abs/1412.6980"
---

# Adam Optimizer

*Added from the 2014 literature gap brainstorm ([[omn/literature-2000-2026]]).*

## Definition

An adaptive first-order optimizer combining bias-corrected exponential moving averages of first moments (momentum) and second moments (uncentered variance) for every parameter.

## Historical significance

One of the most cited papers in all of science; together with its decoupled weight-decay variant AdamW (2017), Adam became the universal default optimizer for deep learning and LLMs.

## Primary literature

- [Kingma & Ba (2014/2015), Adam: A Method for Stochastic Optimization, ICLR 2015 (arXiv:1412.6980)](https://arxiv.org/abs/1412.6980)

## Open questions

- Why does Adam outperform SGD so dramatically on Transformer architectures compared to convolutional vision networks?

## Connections

- [[omn/optimizers]]
- [[omn/gradient-descent]]
- [[omn/regularization]]
- [[omn/literature-2000-2026|Literature Brainstorm (2000–2026)]]
- [[omn/union-index|Union Index]]
- [[omn/Contents]]
