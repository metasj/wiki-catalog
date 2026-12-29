---
id: npwwzk3gc4w4f
type: concept
created: 2026-12-25
updated: 2026-12-25
sources: ["sources/pointer-generator"]
tags: [task, generation]
---

# Summarization

## Definition

Writing a short version of a text that keeps its main points.

## Context

Extractive systems copy whole sentences. Abstractive ones write new sentences, which became practical with [[concepts/sequence-to-sequence|sequence-to-sequence]] models, but they can get facts wrong and repeat themselves. Checking summaries against their sources is part of [[concepts/factuality|factuality]].

## Canonical paper

[[sources/pointer-generator|Get To The Point: Summarization with Pointer-Generator Networks]] (See et al., 2017). Its model can copy words from the source as well as write new ones, which reduces both faults.

## Open questions

- How can a summary be checked against its source without reading all of it?

## Connections

- [[concepts/sequence-to-sequence]]
- [[concepts/attention]]
- [[concepts/text-generation]]
- [[concepts/evaluation-metrics]]
- [[concepts/factuality]]
- [[sources/pointer-generator]]
- [[List of NLP research areas]]
