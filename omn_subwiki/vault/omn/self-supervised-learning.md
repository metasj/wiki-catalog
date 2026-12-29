---
title: "Self-Supervised Learning"
type: concept
group: "Training and Optimization"
origin: catalog-expansion
tags: [training, pretraining]
aliases: ["SSL"]
catalog_sources: [wikipedia-ai]
---

# Self-Supervised Learning

## Definition

A training paradigm that constructs supervisory prediction targets directly from unlabeled data itself, such as predicting masked or future tokens.

## Context

Self-supervised learning is the engine of modern foundation models: [[omn/causal-language-modeling|causal language modeling]] predicts the next token, [[omn/masked-language-modeling|masked language modeling]] reconstructs hidden spans, and contrastive methods align positive pairs across text, audio, and images ([[omn/multimodal-models|CLIP]], [[omn/speech-recognition|wav2vec 2.0]]).

## Key ideas

- Converts massive unlabeled corpora into dense predictive training signals.
- Pretext tasks determine what invariances and semantics the learned representations encode.
- Enables strong zero-shot and [[omn/transfer-learning|transfer]] performance on downstream tasks.

## Reference wiki sources

- **[[d:source/omn-wikipedia-ai|Wikipedia: AI, ML & NLP Glossaries and Outlines]]**: [Self-supervised learning](https://en.wikipedia.org/wiki/Self-supervised_learning)

## Open questions

- Are joint-embedding predictive objectives fundamentally more sample-efficient than token-level generative reconstruction?

## Connections

- [[omn/pretraining]]
- [[omn/causal-language-modeling]]
- [[omn/masked-language-modeling]]
- [[omn/unsupervised-learning]]
- [[omn/transfer-learning]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
