---
title: "Semantic Hashing"
type: concept
group: "Tasks and Modalities"
origin: literature-2000-2026
year: 2007
tags: [retrieval, representation, efficiency]
primary_source: "https://doi.org/10.1016/j.ijar.2008.11.006"
---

# Semantic Hashing

*Added from the 2007 literature gap brainstorm ([[omn/literature-2000-2026]]).*

## Definition

Using deep autoencoders to map documents into compact binary memory addresses so semantically similar texts can be retrieved in constant time via Hamming-ball lookup.

## Historical significance

Early neural precursor to modern dense retrieval and binary vector quantization used in billion-scale RAG vector databases.

## Primary literature

- [Salakhutdinov & Hinton (2007/2009), Semantic Hashing, SIGIR 2007 Workshop / Int. J. Approximate Reasoning 50(7):969–978](https://doi.org/10.1016/j.ijar.2008.11.006)

## Open questions

- How many bits per embedding dimension are strictly necessary for lossless billion-scale semantic retrieval?

## Connections

- [[omn/dense-retrieval]]
- [[omn/autoencoders]]
- [[omn/quantization]]
- [[omn/literature-2000-2026|Literature Brainstorm (2000–2026)]]
- [[omn/union-index|Union Index]]
- [[omn/Contents]]
