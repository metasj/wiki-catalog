---
id: nnf9mm6phqj4x
type: concept
created: 2026-12-25
updated: 2026-12-25
sources: ["sources/limits-of-language-modeling", "sources/elmo", "sources/gpt-3", "sources/scaling-laws", "sources/neural-text-degeneration", "sources/the-pile"]
tags: [training, generation]
derived_from: concepts/language-modeling
origin: base-concepts
catalog_sources: [nlp-progress]
---
# Language Modeling

![A basic three-stage workflow for training a large language model.](https://commons.wikimedia.org/wiki/Special:FilePath/Three-stage_large_language_model_training_workflow.svg?width=330)

*A basic three-stage workflow for training a large language model. [[llm-training-stages.png|About this image]].*

## Definition

Predicting the next word, or a missing word, from the words around it.

## Context

Language models began as helpers that ranked outputs for speech recognition and [[omn/machine-translation|translation]]. Because the text itself supplies the answers, prediction also turned out to be a way to learn from unlabeled text, and so the basis of [[omn/pretraining|pretraining]].

## Canonical paper

[[sources/limits-of-language-modeling|Exploring the Limits of Language Modeling]] (Jozefowicz et al., 2016). It is a careful study of large recurrent language models on a shared benchmark, just before the Transformer.

## Open questions

- Is a better prediction score always a sign of a more useful model?

## Perspectives from cataloged wikis

- **[[d:source/omn-nlp-progress|NLP-Progress (Sebastian Ruder)]]** — [Language modeling](https://nlpprogress.com/english/language_modeling.html): Tracks perplexity and bits-per-character benchmarks (Penn Treebank, WikiText-103, One Billion Word, enwik8) across RNN and Transformer eras.

## Connections

- [[omn/pretraining]]
- [[omn/contextual-embeddings]]
- [[omn/scaling-laws]]
- [[omn/in-context-learning]]
- [[omn/tokenization]]
- [[omn/text-generation]]
- [[omn/speech-recognition]]
- [[sources/limits-of-language-modeling]]
- [[sources/elmo]]
- [[sources/gpt-3]]
- [[sources/scaling-laws]]
- [[sources/neural-text-degeneration]]
- [[sources/the-pile]]
- [[List of NLP research areas]]
