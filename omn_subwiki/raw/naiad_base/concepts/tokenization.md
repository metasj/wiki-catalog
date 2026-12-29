---
id: n8zkt48v25dp0
type: concept
created: 2026-12-25
updated: 2026-12-25
sources: ["sources/subword-units", "sources/gnmt"]
tags: [representation]
---

# Tokenization

![How BERT reads its input: a sum of token, segment and position embeddings.](https://commons.wikimedia.org/wiki/Special:FilePath/BERT_embedding_sequences.svg?width=500)

*How BERT reads its input: a sum of token, segment and position embeddings. [[bert-input-embeddings.png|About this image]].*

## Definition

Splitting text into the units that a model reads, today usually pieces of words.

## Context

A fixed list of whole words cannot cover names, compounds and new words. Characters cover everything but make sequences long. Pieces of words are the usual compromise, and their number sets much of the cost of a [[concepts/transformer|Transformer]].

## Canonical paper

[[sources/subword-units|Neural Machine Translation of Rare Words with Subword Units]] (Sennrich et al., 2015). It adapted byte pair encoding, a compression method, so that a [[concepts/machine-translation|translation]] model could handle rare words.

## Open questions

- Can models read characters or bytes directly without losing speed?

## Connections

- [[concepts/machine-translation]]
- [[concepts/word-embeddings]]
- [[concepts/language-modeling]]
- [[concepts/multilingual-models]]
- [[sources/subword-units]]
- [[sources/gnmt]]
- [[List of NLP research areas]]
