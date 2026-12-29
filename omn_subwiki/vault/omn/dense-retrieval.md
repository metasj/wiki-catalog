---
id: nz69mzaxbms3b
type: concept
created: 2026-12-25
updated: 2026-12-25
sources: ["sources/dpr", "sources/rag"]
tags: [task, representation]
derived_from: concepts/dense-retrieval
origin: base-concepts
---
# Dense Retrieval

## Definition

Finding relevant passages by comparing learned vectors instead of matching words.

## Context

Search long relied on shared words, so a question about a *bad guy* missed a passage about a *villain*. Learned vectors match by meaning, and can be searched quickly in large collections.

## Canonical paper

[[sources/dpr|Dense Passage Retrieval for Open-Domain Question Answering]] (Karpukhin et al., 2020). It beat a strong keyword system on most open question sets, after training on fairly few questions.

## Open questions

- When is plain word matching still better?

## Connections

- [[omn/sentence-embeddings]]
- [[omn/question-answering]]
- [[omn/retrieval-augmented-generation]]
- [[sources/dpr]]
- [[sources/rag]]
- [[List of NLP research areas]]
