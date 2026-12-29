---
title: "Bag of Words and TF-IDF"
type: concept
group: "Representations"
origin: catalog-expansion
tags: [representation, retrieval, nlp]
aliases: ["Bag of words", "BoW", "TF-IDF", "BM25"]
catalog_sources: [pathmind-ai-wiki]
---

# Bag of Words and TF-IDF

## Definition

Sparse document representations that count word occurrences while ignoring word order, typically weighted by term frequency and inverse document frequency (TF-IDF).

## Context

Bag-of-words and TF-IDF (plus the probabilistic BM25 ranking family) anchored information retrieval and text classification for half a century. Even alongside neural [[omn/dense-retrieval|dense retrieval]], sparse lexical matching (BM25 / SPLADE) remains indispensable in hybrid [[omn/retrieval-augmented-generation|RAG]] for exact rare terms, codes, and names.

## Key ideas

- TF-IDF downweights ubiquitous stopwords while highlighting terms distinctive to a specific document.
- Discards word order and synonymy unless augmented with n-grams or dense [[omn/word-embeddings|embeddings]].
- Hybrid lexical (BM25) + dense retrieval consistently outperforms either paradigm alone.

## Reference wiki sources

- **[[d:source/omn-pathmind-ai-wiki|Pathmind Artificial Intelligence Wiki]]**: [Bagofwords TF IDF](https://wiki.pathmind.com/bagofwords-tf-idf)

## Open questions

- Can learned sparse lexical models (like SPLADE) fully replace classical BM25 in production search engines?

## Connections

- [[omn/word-embeddings]]
- [[omn/dense-retrieval]]
- [[omn/retrieval-augmented-generation]]
- [[omn/naive-bayes]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
