---
id: nwc78fprfzx4f
type: concept
created: 2026-12-25
updated: 2026-12-25
sources: ["sources/debiasing-embeddings"]
tags: [data, evaluation]
---

# Bias and Fairness

## Definition

Unfair patterns that models learn from text, and ways to measure and reduce them.

## Context

Models learn from what people have written, including stereotypes. This was shown clearly for [[concepts/word-embeddings|word embeddings]], which are used inside many other systems and can pass a bias on or make it stronger.

## Canonical paper

[[sources/debiasing-embeddings|Man is to Computer Programmer as Woman is to Homemaker? Debiasing Word Embeddings]] (Bolukbasi et al., 2016). It located gender bias as a direction in the embedding space and proposed a way to reduce it.

## Open questions

- Does reducing a measured bias reduce the harm done in use?

## Connections

- [[concepts/word-embeddings]]
- [[concepts/training-data]]
- [[concepts/evaluation-benchmarks]]
- [[sources/debiasing-embeddings]]
- [[List of NLP research areas]]
