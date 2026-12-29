---
title: "GloVe (Global Vectors for Word Representation)"
type: concept
group: "Representations"
origin: literature-2000-2026
year: 2014
tags: [representation, nlp]
primary_source: "https://aclanthology.org/D14-1162/"
---

# GloVe (Global Vectors for Word Representation)

*Added from the 2014 literature gap brainstorm ([[omn/literature-2000-2026]]).*

## Definition

A log-bilinear regression model that learns dense word vectors directly from global corpus word-word co-occurrence count ratios.

## Historical significance

Bridged global matrix factorization methods (LSA) with local context-window prediction (Word2Vec), providing a widely used static embedding standard across 2010s NLP.

## Primary literature

- [Pennington, Socher, & Manning (2014), GloVe: Global Vectors for Word Representation, EMNLP 2014](https://aclanthology.org/D14-1162/)

## Open questions

- Where do ultra-fast static embeddings like GloVe or Model2Vec still offer practical value in lightweight retrieval and edge NLP?

## Connections

- [[omn/word-embeddings]]
- [[omn/dimensionality-reduction]]
- [[omn/natural-language-processing]]
- [[omn/literature-2000-2026|Literature Brainstorm (2000–2026)]]
- [[omn/union-index|Union Index]]
- [[omn/Contents]]
