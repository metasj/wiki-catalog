---
id: ny6f8rnhrhff0
type: concept
created: 2026-12-25
updated: 2026-12-25
sources: ["sources/elmo", "sources/sentence-bert", "sources/bertscore"]
tags: [representation, training]
---

# Contextual Embeddings

## Definition

Word vectors computed from the whole sentence, so the same word gets different vectors in different uses.

## Context

A single vector per word cannot separate a river *bank* from a savings *bank*. Taking the vectors from inside a [[concepts/language-modeling|language model]] solved this, and led directly to [[concepts/pretraining|pretraining]] whole models.

## Canonical paper

[[sources/elmo|Deep contextualized word representations]] (Peters et al., 2018). ELMo improved six different language tasks by adding vectors from a bidirectional language model.

## Open questions

- Which layer of a model gives the most useful vectors for a given task?

## Connections

- [[concepts/word-embeddings]]
- [[concepts/language-modeling]]
- [[concepts/pretraining]]
- [[concepts/sentence-embeddings]]
- [[concepts/named-entity-recognition]]
- [[sources/elmo]]
- [[sources/sentence-bert]]
- [[sources/bertscore]]
- [[List of NLP research areas]]
