---
id: n02qx147rtj2h
type: concept
created: 2026-07-04
updated: 2026-12-25
sources: ["sources/attention-is-all-you-need", "sources/roformer", "sources/t5", "sources/bert-pretraining"]
tags: [architecture]
derived_from: concepts/transformer
origin: base-concepts
catalog_sources: [wikipedia-ai]
---
# Transformer

![[transformer-architecture.png|420]]

*The full Transformer, with the encoder on the left and the decoder on the right. This drawing puts the normalization steps before each layer, as later models do. [[transformer-architecture.png|About this image]].*

## Definition

Neural architecture using self-attention layers instead of recurrence for sequence modeling.

## Context

Before 2017, most sequence models were recurrent networks trained as [[omn/sequence-to-sequence|encoder and decoder]], with [[omn/attention|attention]] between the two halves. They read one token at a time, which made training hard to run in parallel. The Transformer kept the attention and dropped the recurrence. Later work made it cheaper on long texts ([[omn/efficient-attention|efficient attention]]) and tried to replace it ([[omn/state-space-models|state space models]]).

## Canonical paper

[[sources/attention-is-all-you-need|Attention Is All You Need]] (Vaswani et al., 2017). It introduced the architecture, first for [[omn/machine-translation|machine translation]].

## Open questions

- Which parts of the design are essential, and which are habits kept from the first paper?

## Perspectives from cataloged wikis

- **[[d:source/omn-wikipedia-ai|Wikipedia: AI, ML & NLP Glossaries and Outlines]]** — [Transformer](https://en.wikipedia.org/wiki/Transformer_(deep_learning_architecture)): Frames the Transformer within the broader deep learning taxonomy, detailing encoder-only (BERT), decoder-only (GPT), and encoder-decoder (T5) variants and hardware parallelism.

## Connections

- [[omn/self-attention]]
- [[omn/pretraining]]
- [[omn/attention]]
- [[omn/positional-encoding]]
- [[omn/sequence-to-sequence]]
- [[omn/efficient-attention]]
- [[omn/mixture-of-experts]]
- [[omn/state-space-models]]
- [[omn/machine-translation]]
- [[omn/multimodal-models]]
- [[sources/attention-is-all-you-need]]
- [[sources/roformer]]
- [[sources/t5]]
- [[sources/bert-pretraining]]
- [[List of NLP research areas]]
