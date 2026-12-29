---
id: ncybtvsp29cx5
type: concept
created: 2026-12-25
updated: 2026-12-25
sources: ["sources/truthfulqa"]
tags: [evaluation, generation]
derived_from: concepts/factuality
origin: base-concepts
---
# Factuality

## Definition

Whether the statements in a generated text are true, and supported by a source.

## Context

Fluent text is easily mistaken for correct text. [[omn/language-modeling|Language models]] learn what people write, including their errors, and sometimes make things up. [[omn/retrieval-augmented-generation|Retrieval]] and [[omn/instruction-tuning|feedback]] help, but do not settle it.

## Canonical paper

[[sources/truthfulqa|TruthfulQA: Measuring How Models Mimic Human Falsehoods]] (Lin et al., 2021). On its 817 questions the best model was truthful 58% of the time, against 94% for people.

## Open questions

- How can each statement in a long text be checked cheaply?

## Connections

- [[omn/retrieval-augmented-generation]]
- [[omn/summarization]]
- [[omn/question-answering]]
- [[omn/evaluation-benchmarks]]
- [[omn/instruction-tuning]]
- [[sources/truthfulqa]]
- [[List of NLP research areas]]
