---
title: "Restricted Boltzmann Machines"
type: concept
group: "Architectures"
origin: catalog-expansion
tags: [architecture, generative, history]
aliases: ["RBM"]
catalog_sources: [pathmind-ai-wiki]
---

# Restricted Boltzmann Machines

## Definition

Bipartite energy-based neural networks with connections only between visible and hidden layers—and none within either layer—enabling fast block-Gibbs inference.

## Context

Stacking RBMs trained via Hinton's Contrastive Divergence (2002) into Deep Belief Networks helped spark the 2006 deep learning revival by showing that deep networks could be pretrained unsupervised before supervised fine-tuning.

## Key ideas

- Conditional independence of hidden units given visible units (and vice versa) makes sampling parallelizable.
- Contrastive Divergence approximates the intractable log-likelihood gradient with short MCMC chains.
- Historically pivotal bridge between classical connectionism and modern [[omn/deep-learning|deep learning]].

## Reference wiki sources

- **[[d:source/omn-pathmind-ai-wiki|Pathmind Artificial Intelligence Wiki]]**: [Restricted Boltzmann Machine](https://wiki.pathmind.com/restricted-boltzmann-machine)

## Open questions

- Do energy-based bipartite primitives retain niche advantages in quantum state tomography or combinatorial optimization?

## Connections

- [[omn/boltzmann-machine]]
- [[omn/markov-chain-monte-carlo]]
- [[omn/deep-learning]]
- [[omn/autoencoders]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
