---
id: nbkmvcnwtj3r5
type: concept
created: 2026-12-25
updated: 2026-12-25
sources: ["sources/squad", "sources/react", "sources/dpr", "sources/rag", "sources/truthfulqa"]
tags: [task]
derived_from: concepts/question-answering
origin: base-concepts
catalog_sources: [nlp-progress]
---
# Question Answering

## Definition

Answering questions in ordinary language, from a given text or from general knowledge.

## Context

Early systems relied on hand-written rules and search. Large sets of questions with marked answers made it possible to train and compare models, and reading a passage to find the answer became a standard test in [[omn/evaluation-benchmarks|benchmarks]]. With [[omn/retrieval-augmented-generation|retrieval]], systems can answer from a whole library instead of one passage.

## Canonical paper

[[sources/squad|SQuAD: 100,000+ Questions for Machine Comprehension of Text]] (Rajpurkar et al., 2016). SQuAD gave the field more than 100,000 questions whose answers are spans of Wikipedia text.

## Open questions

- How should a system say that it does not know?

## Perspectives from cataloged wikis

- **[[d:source/omn-nlp-progress|NLP-Progress (Sebastian Ruder)]]** — [Question answering](https://nlpprogress.com/english/question_answering.html): Catalogs extractive, open-domain, multi-hop (HotpotQA), and conversational QA leaderboards and exact-match / F1 metrics.

## Connections

- [[omn/evaluation-benchmarks]]
- [[omn/pretraining]]
- [[omn/transfer-learning]]
- [[omn/retrieval-augmented-generation]]
- [[omn/dense-retrieval]]
- [[omn/factuality]]
- [[sources/squad]]
- [[sources/react]]
- [[sources/dpr]]
- [[sources/rag]]
- [[sources/truthfulqa]]
- [[List of NLP research areas]]
