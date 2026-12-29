---
title: "N-gram Language Models"
type: concept
group: "Representations"
origin: catalog-expansion
tags: [foundations, language-modeling, nlp]
aliases: ["N-grams", "Statistical language model", "Kneser-Ney smoothing"]
catalog_sources: [jurafsky-martin-slp3]
---

# N-gram Language Models

## Definition

Probabilistic language models that estimate the probability of a word given only the previous `n-1` words using corpus frequency counts and smoothing.

## Context

N-gram models dominated [[omn/speech-recognition|speech recognition]] and statistical [[omn/machine-translation|machine translation]] for decades before neural embeddings and Transformers. They remain fast, interpretable baselines and are still used for corpus deduplication, memorization auditing (e.g., infini-gram), and draft speculation.

## Key ideas

- Relies on a finite Markov assumption (`P(w_t | w_{t-n+1:t-1})`).
- Smoothing methods (Laplace, backoff, interpolated Kneser-Ney) handle unseen n-grams cleanly.
- Suffers from data sparsity and inability to generalize across semantically similar words without distributed representations.

## Reference wiki sources

- **[[d:source/omn-jurafsky-martin-slp3|Speech and Language Processing, 3rd ed. (Jurafsky & Martin)]]**: [N-gram Language Models](https://web.stanford.edu/~jurafsky/slp3/3.pdf)

## Open questions

- How can trillion-token suffix-array n-gram indices (like infini-gram) best complement neural LLMs for attribution and rare-fact lookup?

## Connections

- [[omn/language-modeling]]
- [[omn/word-embeddings]]
- [[omn/hidden-markov-models]]
- [[omn/natural-language-processing]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
