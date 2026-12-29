---
id: nnf9mm6phqj4x
type: concept
created: 2026-12-25
updated: 2026-12-25
sources: ["sources/limits-of-language-modeling", "sources/elmo", "sources/gpt-3", "sources/scaling-laws", "sources/neural-text-degeneration", "sources/the-pile"]
tags: [training, generation]
---

# Language Modeling

![A basic three-stage workflow for training a large language model.](https://commons.wikimedia.org/wiki/Special:FilePath/Three-stage_large_language_model_training_workflow.svg?width=330)

*A basic three-stage workflow for training a large language model. [[llm-training-stages.png|About this image]].*

## Definition

Predicting the next word, or a missing word, from the words around it.

## Context

Language models began as helpers that ranked outputs for speech recognition and [[concepts/machine-translation|translation]]. Because the text itself supplies the answers, prediction also turned out to be a way to learn from unlabeled text, and so the basis of [[concepts/pretraining|pretraining]].

## Canonical paper

[[sources/limits-of-language-modeling|Exploring the Limits of Language Modeling]] (Jozefowicz et al., 2016). It is a careful study of large recurrent language models on a shared benchmark, just before the Transformer.

## Open questions

- Is a better prediction score always a sign of a more useful model?

## Connections

- [[concepts/pretraining]]
- [[concepts/contextual-embeddings]]
- [[concepts/scaling-laws]]
- [[concepts/in-context-learning]]
- [[concepts/tokenization]]
- [[concepts/text-generation]]
- [[concepts/speech-recognition]]
- [[sources/limits-of-language-modeling]]
- [[sources/elmo]]
- [[sources/gpt-3]]
- [[sources/scaling-laws]]
- [[sources/neural-text-degeneration]]
- [[sources/the-pile]]
- [[List of NLP research areas]]
