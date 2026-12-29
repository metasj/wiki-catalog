---
title: "Boltzmann Machines"
type: concept
group: "Architectures"
origin: catalog-expansion
tags: [architecture, generative, energy-based]
aliases: ["BM", "Energy-based neural network"]
catalog_sources: [scholarpedia-ml]
---

# Boltzmann Machines

## Definition

Stochastic recurrent neural networks defined by an energy function over visible and hidden binary units whose equilibrium states follow a Boltzmann distribution.

## Context

Pioneered by Ackley, Hinton, and Sejnowski (1985), Boltzmann machines generalized [[omn/hopfield-network|Hopfield networks]] with stochastic units and hidden variables. Unrestricted Boltzmann machines are slow to train via [[omn/markov-chain-monte-carlo|MCMC]], motivating bipartite [[omn/restricted-boltzmann-machines|Restricted Boltzmann Machines]] and deep belief networks.

## Key ideas

- Defines probability `P(v, h) proportional to exp(-E(v, h))` via symmetric pairwise weights.
- Learning contrasts positive-phase data statistics against negative-phase model samples.
- Laid conceptual foundations for energy-based generative modeling and contrastive divergence.

## Reference wiki sources

- **[[d:source/omn-scholarpedia-ml|Scholarpedia: Computational Intelligence & Machine Learning]]**: [Boltzmann machine](http://www.scholarpedia.org/article/Boltzmann_machine)

## Open questions

- Can modern hardware or diffusion-style samplers revive energy-based models for compositional reasoning?

## Connections

- [[omn/restricted-boltzmann-machines]]
- [[omn/hopfield-network]]
- [[omn/markov-chain-monte-carlo]]
- [[omn/unsupervised-learning]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
