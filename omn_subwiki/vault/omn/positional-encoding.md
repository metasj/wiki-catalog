---
id: n09d0f09egphd
type: concept
created: 2026-12-25
updated: 2026-12-25
sources: ["sources/roformer"]
tags: [mechanism]
derived_from: concepts/positional-encoding
origin: base-concepts
---
# Positional Encoding

![[positional-encoding-waves.png|420]]

*The wave-like signals of the first Transformer, computed for 100 positions and 128 dimensions. Each row is one position. [[positional-encoding-waves.png|About this image]].*

## Definition

Information about word order that is added to a model which otherwise treats its input as an unordered set.

## Context

Recurrent networks know the order because they read in order. [[omn/self-attention|Self-attention]] does not. The first [[omn/transformer|Transformer]] added wave-like signals to its inputs; later models work with the relative distance between words.

## Canonical paper

[[sources/roformer|RoFormer: Enhanced Transformer with Rotary Position Embedding]] (Su et al., 2021). It encodes position by rotating vectors, so that attention depends on relative distance.

## Open questions

- Which encodings still work on texts much longer than those seen in training?

## Connections

- [[omn/self-attention]]
- [[omn/transformer]]
- [[sources/roformer]]
- [[List of NLP research areas]]
