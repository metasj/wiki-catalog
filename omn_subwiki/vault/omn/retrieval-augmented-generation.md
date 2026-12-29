---
id: nw3f4w74sq1t9
type: concept
created: 2026-12-25
updated: 2026-12-25
sources: ["sources/rag"]
tags: [task, generation]
derived_from: concepts/retrieval-augmented-generation
origin: base-concepts
catalog_sources: [jurafsky-martin-slp3, prompting-guide]
---
# Retrieval-Augmented Generation

![Retrieval-augmented generation puts found documents and the question into one prompt.](https://commons.wikimedia.org/wiki/Special:FilePath/RAG_diagram.svg?width=500)

*Retrieval-augmented generation puts found documents and the question into one prompt. [[rag-diagram.png|About this image]].*

## Definition

Finding relevant documents first, then writing an answer based on them.

## Context

What a model learned in [[omn/pretraining|pretraining]] is fixed, hard to update and hard to trace to a source. Looking documents up joins [[omn/dense-retrieval|retrieval]] with [[omn/text-generation|generation]], and lets the knowledge change without new training.

## Canonical paper

[[sources/rag|Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks]] (Lewis et al., 2020). It trained a retriever and a generator together and gave the method its name.

## Open questions

- How can readers tell whether an answer came from the documents or from the model?

## Perspectives from cataloged wikis

- **[[d:source/omn-jurafsky-martin-slp3|Speech and Language Processing, 3rd ed. (Jurafsky & Martin)]]** — [Information Retrieval and RAG](https://web.stanford.edu/~jurafsky/slp3/11.pdf): Connects classical BM25 lexical retrieval and inverted indices with bi-encoder dense retrieval and grounded RAG synthesis.
- **[[d:source/omn-prompting-guide|Prompt Engineering Guide (DAIR.AI)]]** — [Retrieval Augmented Generation (RAG)](https://www.promptingguide.ai/techniques/rag): Summarizes practical RAG pipeline stages (chunking, indexing, retrieval, reranking, grounded generation) and failure modes like stale or distracting context.

## Connections

- [[omn/dense-retrieval]]
- [[omn/question-answering]]
- [[omn/text-generation]]
- [[omn/factuality]]
- [[omn/language-agents]]
- [[sources/rag]]
- [[List of NLP research areas]]
