---
title: "Dropout"
type: concept
group: "Training and Optimization"
origin: catalog-expansion
tags: [training, regularization]
aliases: ["Inverted dropout"]
catalog_sources: [d2l]
---

# Dropout

## Definition

A stochastic regularization technique that randomly zeroes out a fraction of neural activations during each training step to prevent co-adaptation of features.

## Context

Introduced by Srivastava et al. (2014), dropout acts like training an exponential ensemble of thinned subnetworks sharing weights. While widely used in supervised [[omn/fine-tuning|fine-tuning]] and small-data regimes, frontier single-epoch LLM [[omn/pretraining|pretraining]] often sets dropout to zero to maximize capacity.

## Key ideas

- Forces redundant, distributed representations rather than brittle reliance on single neurons.
- At inference time, all units remain active (with inverted scaling applied during training).
- Monte Carlo dropout at test time provides a lightweight approximation to Bayesian uncertainty.

## Reference wiki sources

- **[[d:source/omn-d2l|Dive into Deep Learning (D2L.ai)]]**: [Dropout](https://d2l.ai/chapter_multilayer-perceptrons/dropout.html)

## Open questions

- When does non-zero dropout still help in multi-epoch data-constrained LLM pretraining?

## Connections

- [[omn/regularization]]
- [[omn/overfitting]]
- [[omn/multilayer-perceptrons]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
