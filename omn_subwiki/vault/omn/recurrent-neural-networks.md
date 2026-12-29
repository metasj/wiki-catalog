---
title: "Recurrent Neural Networks"
type: concept
group: "Architectures"
origin: catalog-expansion
tags: [architecture, sequence-modeling]
aliases: ["RNN", "Elman network", "Bidirectional RNN"]
catalog_sources: [scholarpedia-ml]
---

# Recurrent Neural Networks

## Definition

Neural architectures for sequential data that maintain a hidden state updated recurrently at each time step using shared weights.

## Context

Before the 2017 [[omn/transformer|Transformer]], RNNs—especially gated variants [[omn/lstm|LSTM]] and [[omn/gru|GRU]]—were the standard backbone for [[omn/language-modeling|language modeling]], [[omn/sequence-to-sequence|seq2seq]] translation, and speech recognition. Vanilla RNNs suffered from vanishing and exploding gradients over long dependencies and sequential training bottlenecks.

## Key ideas

- Compresses variable-length prefix history into a fixed-size hidden state vector with O(1) per-token inference memory.
- Trained via backpropagation through time (BPTT), which limits parallelization across sequence positions.
- Modern linear-recurrence and [[omn/state-space-models|state space models]] revisit RNN efficiency with parallelizable training.

## Reference wiki sources

- **[[d:source/omn-scholarpedia-ml|Scholarpedia: Computational Intelligence & Machine Learning]]**: [Recurrent neural networks](http://www.scholarpedia.org/article/Recurrent_neural_networks)

## Open questions

- Can linear-time recurrent and state-space architectures match Transformer recall on arbitrary in-context needle-in-a-haystack retrieval?

## Connections

- [[omn/lstm]]
- [[omn/gru]]
- [[omn/state-space-models]]
- [[omn/transformer]]
- [[omn/sequence-to-sequence]]
- [[omn/echo-state-network]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
