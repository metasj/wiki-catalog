---
title: "Gated Recurrent Units"
type: concept
group: "Architectures"
origin: catalog-expansion
tags: [architecture, sequence-modeling]
aliases: ["GRU"]
catalog_sources: [d2l]
---

# Gated Recurrent Units

## Definition

A streamlined gated recurrent neural network cell that combines cell and hidden state using two gates—update and reset—instead of an LSTM's three.

## Context

Proposed by Cho et al. (2014) alongside early neural [[omn/sequence-to-sequence|encoder-decoder]] models, GRUs achieved performance comparable to [[omn/lstm|LSTMs]] on many NLP tasks with fewer parameters and faster per-step computation.

## Key ideas

- Update gate interpolates between previous hidden state and candidate new state; reset gate modulates past state relevance.
- Simpler parameterization than LSTM while retaining protection against vanishing gradients.
- Influenced later minimal gated recurrence designs in linear-RNN and state-space models.

## Reference wiki sources

- **[[d:source/omn-d2l|Dive into Deep Learning (D2L.ai)]]**: [Gated Recurrent Units (GRU)](https://d2l.ai/chapter_recurrent-modern/gru.html)

## Open questions

- What minimal gating complexity is necessary for recurrent networks to track formal languages and state machines?

## Connections

- [[omn/lstm]]
- [[omn/recurrent-neural-networks]]
- [[omn/sequence-to-sequence]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
