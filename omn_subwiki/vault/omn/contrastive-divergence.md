---
title: "Contrastive Divergence"
type: concept
group: "Training and Optimization"
origin: literature-2000-2026
year: 2002
tags: [training, generative, probabilistic]
primary_source: "https://doi.org/10.1162/089976602760128018"
---

# Contrastive Divergence

*Added from the 2002 literature gap brainstorm ([[omn/literature-2000-2026]]).*

## Definition

An approximate gradient method for energy-based models that replaces intractable equilibrium MCMC sampling with a few steps of Gibbs sampling initialized at the training data.

## Historical significance

Made training Restricted Boltzmann Machines computationally feasible, directly catalyzing the 2006 deep-belief-network breakthrough that reignited neural network research.

## Primary literature

- [Hinton (2002), Training Products of Experts by Minimizing Contrastive Divergence, Neural Computation 14(8):1771–1800](https://doi.org/10.1162/089976602760128018)

## Open questions

- How do modern score-matching and flow-matching objectives compare theoretically to short-run contrastive divergence?

## Connections

- [[omn/restricted-boltzmann-machines]]
- [[omn/boltzmann-machine]]
- [[omn/markov-chain-monte-carlo]]
- [[omn/literature-2000-2026|Literature Brainstorm (2000–2026)]]
- [[omn/union-index|Union Index]]
- [[omn/Contents]]
