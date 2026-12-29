---
title: "Neural Probabilistic Language Models"
type: concept
group: "Representations"
origin: literature-2000-2026
year: 2000
tags: [language-modeling, representation, history]
primary_source: "https://www.jmlr.org/papers/v3/bengio03a.html"
---

# Neural Probabilistic Language Models

*Added from the 2000 literature gap brainstorm ([[omn/literature-2000-2026]]).*

## Definition

The foundational architecture that jointly learns continuous distributed word feature vectors and a neural probability function over word sequences to overcome the curse of dimensionality in n-gram models.

## Historical significance

First presented at NeurIPS 2000 and expanded in JMLR 2003, Bengio et al.'s model introduced learned token embedding lookup tables feeding a neural next-word predictor—establishing the template behind Word2Vec, RNN LMs, and modern Transformers.

## Primary literature

- [Bengio, Ducharme, Vincent, & Jauvin (2000/2003), A Neural Probabilistic Language Model, NeurIPS 2000 / JMLR 3:1137–1155](https://www.jmlr.org/papers/v3/bengio03a.html)

## Open questions

- How closely do modern Transformer input/output embedding geometries preserve the smoothness properties Bengio et al. originally sought?

## Connections

- [[omn/language-modeling]]
- [[omn/word-embeddings]]
- [[omn/n-gram-language-models]]
- [[omn/causal-language-modeling]]
- [[omn/literature-2000-2026|Literature Brainstorm (2000–2026)]]
- [[omn/union-index|Union Index]]
- [[omn/Contents]]
