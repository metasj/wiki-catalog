---
id: nctm7vpnd1zby
type: concept
created: 2026-12-25
updated: 2026-12-25
sources: ["sources/mamba"]
tags: [architecture, efficiency]
derived_from: concepts/state-space-models
origin: base-concepts
---
# State Space Models

## Definition

Sequence models that carry a compact running state forward instead of looking back at every position.

## Context

They return to an idea that the [[omn/transformer|Transformer]] had dropped, reading in order, in a form that trains in parallel. Their cost grows in step with length.

## Canonical paper

[[sources/mamba|Mamba: Linear-Time Sequence Modeling with Selective State Spaces]] (Gu and Dao, 2023). Mamba lets the state depend on the input, which closed much of the gap to Transformers on language.

## Open questions

- Which tasks need exact recall of earlier text, and suffer from a compact state?

## Connections

- [[omn/transformer]]
- [[omn/efficient-attention]]
- [[omn/sequence-to-sequence]]
- [[sources/mamba]]
- [[List of NLP research areas]]
