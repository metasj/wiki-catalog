---
title: "Echo State Networks"
type: concept
group: "Architectures"
origin: catalog-expansion
tags: [architecture, sequence-modeling]
aliases: ["ESN", "Reservoir computing"]
catalog_sources: [scholarpedia-ml]
---

# Echo State Networks

## Definition

Recurrent neural networks with a large, randomly initialized, fixed recurrent reservoir where only a linear readout layer is trained.

## Context

Proposed by Herbert Jaeger (2001) alongside Liquid State Machines, echo state networks avoid the cost and instability of backpropagation through time by enforcing the 'echo state property' (controlled spectral radius) so reservoir dynamics fade past inputs smoothly.

## Key ideas

- Separates rich nonlinear temporal dynamics (fixed random reservoir) from fast convex learning (linear readout).
- Excels at chaotic time-series prediction and low-power edge or physical computing substrates.
- Highlights how much sequence computation comes from random high-dimensional projections alone.

## Reference wiki sources

- **[[d:source/omn-scholarpedia-ml|Scholarpedia: Computational Intelligence & Machine Learning]]**: [Echo state network](http://www.scholarpedia.org/article/Echo_state_network)

## Open questions

- What lessons from reservoir computing carry over to freezing backbone layers or hybrid state-space adapters in language models?

## Connections

- [[omn/recurrent-neural-networks]]
- [[omn/state-space-models]]
- [[omn/linear-regression]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
