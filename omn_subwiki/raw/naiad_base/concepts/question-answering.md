---
id: nbkmvcnwtj3r5
type: concept
created: 2026-12-25
updated: 2026-12-25
sources: ["sources/squad", "sources/react", "sources/dpr", "sources/rag", "sources/truthfulqa"]
tags: [task]
---

# Question Answering

## Definition

Answering questions in ordinary language, from a given text or from general knowledge.

## Context

Early systems relied on hand-written rules and search. Large sets of questions with marked answers made it possible to train and compare models, and reading a passage to find the answer became a standard test in [[concepts/evaluation-benchmarks|benchmarks]]. With [[concepts/retrieval-augmented-generation|retrieval]], systems can answer from a whole library instead of one passage.

## Canonical paper

[[sources/squad|SQuAD: 100,000+ Questions for Machine Comprehension of Text]] (Rajpurkar et al., 2016). SQuAD gave the field more than 100,000 questions whose answers are spans of Wikipedia text.

## Open questions

- How should a system say that it does not know?

## Connections

- [[concepts/evaluation-benchmarks]]
- [[concepts/pretraining]]
- [[concepts/transfer-learning]]
- [[concepts/retrieval-augmented-generation]]
- [[concepts/dense-retrieval]]
- [[concepts/factuality]]
- [[sources/squad]]
- [[sources/react]]
- [[sources/dpr]]
- [[sources/rag]]
- [[sources/truthfulqa]]
- [[List of NLP research areas]]
