---
id: nhh669a7qpa1w
type: concept
created: 2026-12-25
updated: 2026-12-25
sources: ["sources/xlm-r", "sources/whisper"]
tags: [task, training]
derived_from: concepts/multilingual-models
origin: base-concepts
---
# Multilingual Models

## Definition

Single models that work in many languages.

## Context

Most of the languages of the planet have little text online. One shared model lets languages with much text help those with less, and avoids building a separate system for each. The gains are uneven.

## Canonical paper

[[sources/xlm-r|Unsupervised Cross-lingual Representation Learning at Scale]] (Conneau et al., 2019). It trained one model on a hundred languages, with strong gains for languages with little text.

## Open questions

- How can evaluation itself cover languages with few test sets?

## Connections

- [[omn/machine-translation]]
- [[omn/pretraining]]
- [[omn/tokenization]]
- [[omn/transfer-learning]]
- [[omn/training-data]]
- [[sources/xlm-r]]
- [[sources/whisper]]
- [[List of NLP research areas]]
