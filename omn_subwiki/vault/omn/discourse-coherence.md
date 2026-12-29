---
title: "Discourse Coherence"
type: concept
group: "Tasks and Modalities"
origin: catalog-expansion
tags: [tasks, nlp, linguistics]
aliases: ["Discourse analysis", "Rhetorical structure", "Coherence relations"]
catalog_sources: [jurafsky-martin-slp3]
---

# Discourse Coherence

## Definition

The linguistic structure and semantic relations (such as cause, contrast, elaboration, and entity continuity) that make a multi-sentence text hang together as a unified whole.

## Context

Studied through frameworks like Rhetorical Structure Theory (RST), Penn Discourse Treebank (PDTB), and Centering Theory, discourse coherence interacts tightly with [[omn/coreference-resolution|coreference resolution]], [[omn/summarization|summarization]], and long-context generation.

## Key ideas

- Distinguishes local entity coherence from global rhetorical structure across paragraphs.
- Implicit discourse relations (without explicit connectives like 'because' or 'however') remain challenging to classify.
- Modern LLMs generate locally fluent prose but can still lose global narrative or argumentative coherence over long documents.

## Reference wiki sources

- **[[d:source/omn-jurafsky-martin-slp3|Speech and Language Processing, 3rd ed. (Jurafsky & Martin)]]**: [Discourse Coherence](https://web.stanford.edu/~jurafsky/slp3/25.pdf)

## Open questions

- How well do long-context Transformers track global discourse structure across book-length documents?

## Connections

- [[omn/coreference-resolution]]
- [[omn/summarization]]
- [[omn/dialogue-systems]]
- [[omn/natural-language-processing]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
