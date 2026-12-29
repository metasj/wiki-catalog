---
id: nzy9mf6vq9156
type: concept
created: 2026-12-25
updated: 2026-12-25
sources: ["sources/switch-transformers"]
tags: [architecture, efficiency]
derived_from: concepts/mixture-of-experts
origin: base-concepts
---
# Mixture of Experts

## Definition

Models with many specialized parts, of which only a few are used for each input.

## Context

An ordinary network uses all its weights for every word. Choosing among experts lets a model hold far more weights at about the same cost per word, which gives [[omn/scaling-laws|scaling]] another direction. Training such models was unstable at first.

## Canonical paper

[[sources/switch-transformers|Switch Transformers: Scaling to Trillion Parameter Models with Simple and Efficient Sparsity]] (Fedus et al., 2021). It simplified the choice to one expert at a time and trained models with up to a trillion parameters.

## Open questions

- What do the experts specialize in, if anything that people would recognize?

## Connections

- [[omn/transformer]]
- [[omn/scaling-laws]]
- [[sources/switch-transformers]]
- [[List of NLP research areas]]
