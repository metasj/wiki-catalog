---
id: n2sakbc31jx3d
type: concept
created: 2026-12-25
updated: 2026-12-25
sources: ["sources/longformer", "sources/flashattention", "sources/mamba"]
tags: [mechanism, efficiency]
derived_from: concepts/efficient-attention
origin: base-concepts
---
# Efficient Attention

## Definition

Ways to lower the cost of attention, which grows with the square of the text length.

## Context

In [[omn/self-attention|self-attention]] every position looks at every other, so doubling a text makes the work four times larger. Some methods look at fewer positions. Others compute the same result with better use of the hardware.

## Canonical paper

[[sources/longformer|Longformer: The Long-Document Transformer]] (Beltagy et al., 2020). Longformer mixes a local window with a few global positions, so that the cost grows in step with length.

## Open questions

- Do models really use all of a very long text?

## Connections

- [[omn/self-attention]]
- [[omn/transformer]]
- [[omn/state-space-models]]
- [[sources/longformer]]
- [[sources/flashattention]]
- [[sources/mamba]]
- [[List of NLP research areas]]
