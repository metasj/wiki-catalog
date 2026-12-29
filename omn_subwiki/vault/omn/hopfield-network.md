---
title: "Hopfield Networks"
type: concept
group: "Architectures"
origin: catalog-expansion
tags: [architecture, memory, foundations]
aliases: ["Associative memory network", "Modern Hopfield Network"]
catalog_sources: [scholarpedia-ml]
---

# Hopfield Networks

## Definition

Recurrent associative memory networks whose symmetric weights define an energy landscape with stored patterns as local-minimum attractors.

## Context

John Hopfield's 1982 formulation connected neural dynamics to statistical physics spin glasses. Modern continuous Hopfield networks (Ramsauer et al., 2020) showed that their exponential-capacity update rule is mathematically equivalent to the [[omn/self-attention|self-attention]] mechanism of [[omn/transformer|Transformers]].

## Key ideas

- Retrieves complete stored memories from partial or noisy cues via energy minimization.
- Classical binary networks store ~0.14N patterns; modern continuous variants achieve exponential storage capacity.
- Provides a theoretical associative-memory interpretation of Transformer attention layers.

## Reference wiki sources

- **[[d:source/omn-scholarpedia-ml|Scholarpedia: Computational Intelligence & Machine Learning]]**: [Hopfield network](http://www.scholarpedia.org/article/Hopfield_network)

## Open questions

- How closely do key-value lookups inside trained Transformers behave like continuous Hopfield associative memories?

## Connections

- [[omn/boltzmann-machine]]
- [[omn/self-attention]]
- [[omn/transformer]]
- [[omn/artificial-neural-network]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
