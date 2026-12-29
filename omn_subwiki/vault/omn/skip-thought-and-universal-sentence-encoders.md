---
title: "Skip-Thought Vectors"
type: concept
group: "Representations"
origin: literature-2000-2026
year: 2015
tags: [representation, pretraining, nlp]
primary_source: "https://arxiv.org/abs/1506.06726"
---

# Skip-Thought Vectors

*Added from the 2015 literature gap brainstorm ([[omn/literature-2000-2026]]).*

## Definition

An unsupervised encoder-decoder framework that learns generic sentence embeddings by training an encoder to predict the immediately preceding and following sentences in a book corpus.

## Historical significance

Extended the distributional hypothesis from words to whole sentences and pioneered large-scale BookCorpus unsupervised pretraining for downstream transfer.

## Primary literature

- [Kiros et al. (2015), Skip-Thought Vectors, NeurIPS 2015](https://arxiv.org/abs/1506.06726)

## Open questions

- How does discourse-level next-sentence prediction compare to contrastive objectives for long-document embeddings?

## Connections

- [[omn/sentence-embeddings]]
- [[omn/pretraining]]
- [[omn/sequence-to-sequence]]
- [[omn/literature-2000-2026|Literature Brainstorm (2000–2026)]]
- [[omn/union-index|Union Index]]
- [[omn/Contents]]
