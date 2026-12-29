---
title: "Hierarchical Softmax for Large Vocabularies"
type: concept
group: "Training and Optimization"
origin: literature-2000-2026
year: 2005
tags: [language-modeling, efficiency, nlp]
primary_source: "https://proceedings.mlr.press/r5/morin05a.html"
---

# Hierarchical Softmax for Large Vocabularies

*Added from the 2005 literature gap brainstorm ([[omn/literature-2000-2026]]).*

## Definition

Factorizing the output softmax over a binary tree of vocabulary words so computing next-word probabilities scales as O(log V) rather than O(V).

## Historical significance

Removed a major computational bottleneck in early neural language models and Word2Vec before subword BPE vocabularies and GPU tensor cores made full softmax tractable.

## Primary literature

- [Morin & Bengio (2005), Hierarchical Probabilistic Neural Network Language Model, AISTATS 2005](https://proceedings.mlr.press/r5/morin05a.html)

## Open questions

- As multilingual and multimodal vocabularies expand beyond 250k tokens, will structured output factorizations return for efficiency?

## Connections

- [[omn/language-modeling]]
- [[omn/word-embeddings]]
- [[omn/cross-entropy]]
- [[omn/literature-2000-2026|Literature Brainstorm (2000–2026)]]
- [[omn/union-index|Union Index]]
- [[omn/Contents]]
