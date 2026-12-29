---
title: "Deep Double Descent"
type: concept
group: "Foundations and Theory"
origin: literature-2000-2026
year: 2019
tags: [theory, generalization, scaling]
primary_source: "https://doi.org/10.1073/pnas.1903070116"
---

# Deep Double Descent

*Added from the 2019 literature gap brainstorm ([[omn/literature-2000-2026]]).*

## Definition

The phenomenon in which test error initially falls, spikes sharply around the interpolation threshold where a model barely fits training data, and then decreases again as model size or training epochs grow further.

## Historical significance

Reconciled classical bias-variance theory with the empirical success of massively overparameterized deep networks.

## Primary literature

- [Belkin, Hsu, Ma, & Mandal (2019), Reconciling Modern Machine-Learning Practice and the Classical Bias-Variance Trade-off, PNAS 116(32):15849–15854; Nakkiran et al. (2019)](https://doi.org/10.1073/pnas.1903070116)

## Open questions

- How do double-descent interpolation peaks manifest in multi-epoch LLM pretraining or fine-tuning on noisy preference data?

## Connections

- [[omn/overfitting]]
- [[omn/regularization]]
- [[omn/scaling-laws]]
- [[omn/grokking]]
- [[omn/literature-2000-2026|Literature Brainstorm (2000–2026)]]
- [[omn/union-index|Union Index]]
- [[omn/Contents]]
