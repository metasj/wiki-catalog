---
id: n01aw9vgy3j7b
type: concept
created: 2026-12-25
updated: 2026-12-25
sources: ["sources/word2vec", "sources/neural-ner", "sources/debiasing-embeddings"]
tags: [representation]
derived_from: concepts/word-embeddings
origin: base-concepts
catalog_sources: [jurafsky-martin-slp3]
---
# Word Embeddings

![Made-up word vectors for man, woman, king and queen. The step from one word to another can carry meaning.](https://commons.wikimedia.org/wiki/Special:FilePath/Word_vector_illustration.jpg?width=500)

*Made-up word vectors for man, woman, king and queen. The step from one word to another can carry meaning. [[word-vectors.jpg|About this image]].*

## Definition

Vectors that stand for words, learned so that words used in similar ways lie close together.

## Context

Older systems treated each word as a separate symbol, so *cat* and *dog* had nothing in common. Embeddings gave models a sense of similarity. Each word has a single vector, whatever the sentence, which is the limit that [[omn/contextual-embeddings|contextual embeddings]] removed.

## Canonical paper

[[sources/word2vec|Efficient Estimation of Word Representations in Vector Space]] (Mikolov et al., 2013). It made good word vectors cheap to learn from more than a billion words.

## Open questions

- What do the directions in an embedding space mean, and are they stable from one training run to the next?

## Perspectives from cataloged wikis

- **[[d:source/omn-jurafsky-martin-slp3|Speech and Language Processing, 3rd ed. (Jurafsky & Martin)]]** — [Embeddings](https://web.stanford.edu/~jurafsky/slp3/5.pdf): Grounds distributional semantics in the distributional hypothesis, contrasting sparse TF-IDF/PPMI co-occurrence matrices with dense skip-gram negative sampling.

## Connections

- [[omn/contextual-embeddings]]
- [[omn/tokenization]]
- [[omn/pretraining]]
- [[omn/sentence-embeddings]]
- [[omn/bias]]
- [[omn/named-entity-recognition]]
- [[sources/word2vec]]
- [[sources/neural-ner]]
- [[sources/debiasing-embeddings]]
- [[List of NLP research areas]]
