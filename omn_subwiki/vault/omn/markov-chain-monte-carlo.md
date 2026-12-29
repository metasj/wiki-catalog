---
title: "Markov Chain Monte Carlo"
type: concept
group: "Foundations and Theory"
origin: catalog-expansion
tags: [foundations, probabilistic, sampling]
aliases: ["MCMC", "Metropolis-Hastings", "Gibbs sampling", "HMC"]
catalog_sources: [pathmind-ai-wiki]
---

# Markov Chain Monte Carlo

## Definition

A class of sampling algorithms that construct a Markov chain whose stationary distribution matches a target probability distribution, enabling expectation estimation in high dimensions.

## Context

MCMC methods—Metropolis-Hastings, Gibbs sampling, and Hamiltonian Monte Carlo—were central to Bayesian NLP (such as LDA topic modeling) and training [[omn/boltzmann-machine|Boltzmann machines]]. In deep learning, Langevin dynamics and score-based diffusion models connect closely to MCMC sampling.

## Key ideas

- Requires evaluating unnormalized densities rather than intractable partition functions.
- Mixing time and autocorrelation govern effective sample size in multimodal landscapes.
- Recently revisited for constrained or energy-guided decoding in language models.

## Reference wiki sources

- **[[d:source/omn-pathmind-ai-wiki|Pathmind Artificial Intelligence Wiki]]**: [Markov Chain Monte Carlo](https://wiki.pathmind.com/markov-chain-monte-carlo)

## Open questions

- Can parallelized MCMC or Sequential Monte Carlo methods make constrained, reward-guided LLM decoding practical at low latency?

## Connections

- [[omn/boltzmann-machine]]
- [[omn/restricted-boltzmann-machines]]
- [[omn/hidden-markov-models]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
