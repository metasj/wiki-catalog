---
id: n06vw82wjxxtg
type: concept
created: 2026-12-25
updated: 2026-12-25
sources: ["sources/glue", "sources/squad", "sources/emergent-mirage"]
tags: [evaluation]
derived_from: concepts/evaluation-benchmarks
origin: base-concepts
---
# Evaluation and Benchmarks

## Definition

Shared tasks and scores that make it possible to compare models.

## Context

When each paper used its own test, progress was hard to judge. Shared benchmarks fixed that, and also became targets: models can score well on a test without having the ability it was meant to measure. Free text needs other tools, such as [[omn/evaluation-metrics|automatic metrics]].

## Canonical paper

[[sources/glue|GLUE: A Multi-Task Benchmark and Analysis Platform for Natural Language Understanding]] (Wang et al., 2018). GLUE gathered existing language understanding tasks under one score, with a set of diagnostic examples.

## Open questions

- What should replace a benchmark once models reach its ceiling?

## Connections

- [[omn/question-answering]]
- [[omn/transfer-learning]]
- [[omn/pretraining]]
- [[omn/evaluation-metrics]]
- [[omn/sentiment-analysis]]
- [[omn/factuality]]
- [[omn/bias]]
- [[sources/glue]]
- [[sources/squad]]
- [[sources/emergent-mirage]]
- [[List of NLP research areas]]
