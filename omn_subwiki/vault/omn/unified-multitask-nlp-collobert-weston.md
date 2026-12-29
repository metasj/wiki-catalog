---
title: "Unified Multitask Neural NLP"
type: concept
group: "Training and Optimization"
origin: literature-2000-2026
year: 2008
tags: [nlp, transfer-learning, history]
primary_source: "https://doi.org/10.1145/1390156.1390177"
---

# Unified Multitask Neural NLP

*Added from the 2008 literature gap brainstorm ([[omn/literature-2000-2026]]).*

## Definition

A single shared neural network trained jointly with semi-supervised language-modeling embeddings across POS tagging, chunking, NER, and semantic role labeling without task-specific feature engineering.

## Historical significance

Winner of the ICML 2018 Test-of-Time Award; pioneered the paradigm of 'NLP almost from scratch' via unsupervised word embeddings plus shared neural backbones.

## Primary literature

- [Collobert & Weston (2008), A Unified Architecture for Natural Language Processing: Deep Neural Networks with Multitask Learning, ICML 2008](https://doi.org/10.1145/1390156.1390177)

## Open questions

- What causes negative interference versus positive transfer when jointly training a single model across dozens of heterogeneous tasks?

## Connections

- [[omn/transfer-learning]]
- [[omn/word-embeddings]]
- [[omn/pretraining]]
- [[omn/natural-language-processing]]
- [[omn/literature-2000-2026|Literature Brainstorm (2000–2026)]]
- [[omn/union-index|Union Index]]
- [[omn/Contents]]
