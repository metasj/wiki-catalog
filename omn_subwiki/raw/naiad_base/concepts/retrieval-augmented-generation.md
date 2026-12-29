---
id: nw3f4w74sq1t9
type: concept
created: 2026-12-25
updated: 2026-12-25
sources: ["sources/rag"]
tags: [task, generation]
---

# Retrieval-Augmented Generation

![Retrieval-augmented generation puts found documents and the question into one prompt.](https://commons.wikimedia.org/wiki/Special:FilePath/RAG_diagram.svg?width=500)

*Retrieval-augmented generation puts found documents and the question into one prompt. [[rag-diagram.png|About this image]].*

## Definition

Finding relevant documents first, then writing an answer based on them.

## Context

What a model learned in [[concepts/pretraining|pretraining]] is fixed, hard to update and hard to trace to a source. Looking documents up joins [[concepts/dense-retrieval|retrieval]] with [[concepts/text-generation|generation]], and lets the knowledge change without new training.

## Canonical paper

[[sources/rag|Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks]] (Lewis et al., 2020). It trained a retriever and a generator together and gave the method its name.

## Open questions

- How can readers tell whether an answer came from the documents or from the model?

## Connections

- [[concepts/dense-retrieval]]
- [[concepts/question-answering]]
- [[concepts/text-generation]]
- [[concepts/factuality]]
- [[concepts/language-agents]]
- [[sources/rag]]
- [[List of NLP research areas]]
