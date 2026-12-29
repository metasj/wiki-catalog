---
id: ntv214sy9csc3
type: concept
created: 2026-12-25
updated: 2026-12-25
sources: ["sources/sentence-bert"]
tags: [representation]
---

# Sentence Embeddings

## Definition

One vector for a whole sentence, so that sentences with similar meaning lie close together.

## Context

BERT can compare two sentences only by reading them together, which is far too slow for large collections. Giving each sentence its own vector makes search and grouping quick, and underlies [[concepts/dense-retrieval|dense retrieval]].

## Canonical paper

[[sources/sentence-bert|Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks]] (Reimers and Gurevych, 2019). It fine-tuned BERT to give vectors that can be compared directly.

## Open questions

- How much of a long passage can one vector hold?

## Connections

- [[concepts/word-embeddings]]
- [[concepts/contextual-embeddings]]
- [[concepts/dense-retrieval]]
- [[sources/sentence-bert]]
- [[List of NLP research areas]]
