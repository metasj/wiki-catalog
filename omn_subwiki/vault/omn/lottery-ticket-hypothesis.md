---
title: "The Lottery Ticket Hypothesis"
type: concept
group: "Training and Optimization"
origin: literature-2000-2026
year: 2018
tags: [efficiency, pruning, theory]
primary_source: "https://arxiv.org/abs/1803.03635"
---

# The Lottery Ticket Hypothesis

*Added from the 2018 literature gap brainstorm ([[omn/literature-2000-2026]]).*

## Definition

The empirical observation that dense, randomly initialized neural networks contain sparse subnetworks ('winning tickets') that—when trained in isolation from their original initialization—match the full network's accuracy.

## Historical significance

Won ICLR 2019 Best Paper and reshaped research on neural pruning, sparse training, and why overparameterization aids optimization.

## Primary literature

- [Frankle & Carbin (2018/2019), The Lottery Ticket Hypothesis: Finding Sparse, Trainable Neural Networks, ICLR 2019 (arXiv:1803.03635)](https://arxiv.org/abs/1803.03635)

## Open questions

- Why has dynamic sparse training from scratch struggled to match dense pretraining plus post-hoc structured pruning or MoE at LLM scale?

## Connections

- [[omn/overfitting]]
- [[omn/mixture-of-experts]]
- [[omn/quantization]]
- [[omn/literature-2000-2026|Literature Brainstorm (2000–2026)]]
- [[omn/union-index|Union Index]]
- [[omn/Contents]]
