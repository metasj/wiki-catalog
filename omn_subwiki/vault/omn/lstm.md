---
title: "Long Short-Term Memory"
type: concept
group: "Architectures"
origin: catalog-expansion
tags: [architecture, sequence-modeling]
aliases: ["LSTM"]
catalog_sources: [d2l]
---

# Long Short-Term Memory

## Definition

A gated recurrent neural network architecture with an explicit memory cell and input, forget, and output gates designed to preserve gradients across long sequences.

## Context

Introduced by Hochreiter and Schmidhuber (1997), LSTMs solved the worst vanishing-gradient failures of vanilla [[omn/recurrent-neural-networks|RNNs]] and powered the first generation of neural [[omn/machine-translation|machine translation]], [[omn/speech-recognition|ASR]], and [[omn/contextual-embeddings|ELMo]] before Transformers enabled full sequence parallelism.

## Key ideas

- An additive constant-error carousel (cell state) lets information flow unchanged across many time steps.
- Learned sigmoid gates dynamically control what to write, retain, and expose from memory.
- Bidirectional LSTMs (BiLSTMs) read sequences in both directions for encoding tasks.

## Reference wiki sources

- **[[d:source/omn-d2l|Dive into Deep Learning (D2L.ai)]]**: [Long Short-Term Memory (LSTM)](https://d2l.ai/chapter_recurrent-modern/lstm.html)

## Open questions

- Can parallelizable modernized LSTM variants (e.g., xLSTM) compete with Transformers and Mamba at billion-parameter scale?

## Connections

- [[omn/recurrent-neural-networks]]
- [[omn/gru]]
- [[omn/sequence-to-sequence]]
- [[omn/state-space-models]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
