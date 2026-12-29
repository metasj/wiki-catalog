---
id: n02qx147rtj2h
type: concept
created: 2026-07-04
updated: 2026-12-25
sources: ["sources/attention-is-all-you-need", "sources/roformer", "sources/t5", "sources/bert-pretraining"]
tags: [architecture]
---

# Transformer

![[transformer-architecture.png|420]]

*The full Transformer, with the encoder on the left and the decoder on the right. This drawing puts the normalization steps before each layer, as later models do. [[transformer-architecture.png|About this image]].*

## Definition

Neural architecture using self-attention layers instead of recurrence for sequence modeling.

## Context

Before 2017, most sequence models were recurrent networks trained as [[concepts/sequence-to-sequence|encoder and decoder]], with [[concepts/attention|attention]] between the two halves. They read one token at a time, which made training hard to run in parallel. The Transformer kept the attention and dropped the recurrence. Later work made it cheaper on long texts ([[concepts/efficient-attention|efficient attention]]) and tried to replace it ([[concepts/state-space-models|state space models]]).

## Canonical paper

[[sources/attention-is-all-you-need|Attention Is All You Need]] (Vaswani et al., 2017). It introduced the architecture, first for [[concepts/machine-translation|machine translation]].

## Open questions

- Which parts of the design are essential, and which are habits kept from the first paper?

## Connections

- [[concepts/self-attention]]
- [[concepts/pretraining]]
- [[concepts/attention]]
- [[concepts/positional-encoding]]
- [[concepts/sequence-to-sequence]]
- [[concepts/efficient-attention]]
- [[concepts/mixture-of-experts]]
- [[concepts/state-space-models]]
- [[concepts/machine-translation]]
- [[concepts/multimodal-models]]
- [[sources/attention-is-all-you-need]]
- [[sources/roformer]]
- [[sources/t5]]
- [[sources/bert-pretraining]]
- [[List of NLP research areas]]
