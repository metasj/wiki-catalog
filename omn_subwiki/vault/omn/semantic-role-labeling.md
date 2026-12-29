---
title: "Semantic Role Labeling"
type: concept
group: "Tasks and Modalities"
origin: catalog-expansion
tags: [tasks, nlp, semantics]
aliases: ["SRL", "Shallow semantic parsing"]
catalog_sources: [nlp-progress]
---

# Semantic Role Labeling

## Definition

Identifying predicates in a sentence and labeling their semantic arguments—answering who did what to whom, when, where, and how.

## Context

Built around lexical resources like PropBank and FrameNet, SRL abstracts away syntactic alternations (such as active vs. passive voice) into canonical predicate-argument frames. Neural span and sequence-labeling models with [[omn/contextual-embeddings|contextual embeddings]] largely eliminated earlier dependence on gold syntactic parse trees.

## Key ideas

- Assigns core roles (e.g., Agent/ARG0, Patient/ARG1) and adjunct roles (temporal, locative, manner).
- Bridges surface [[omn/parsing|syntax]] and deeper event/knowledge extraction.
- Useful for checking factual consistency and claim decomposition in [[omn/factuality|factuality]] verification.

## Reference wiki sources

- **[[d:source/omn-nlp-progress|NLP-Progress (Sebastian Ruder)]]**: [Semantic role labeling](https://nlpprogress.com/english/semantic_role_labeling.html)

## Open questions

- Can frame-semantic representations improve structured claim verification and hallucination detection in LLM outputs?

## Connections

- [[omn/dependency-parsing]]
- [[omn/named-entity-recognition]]
- [[omn/natural-language-processing]]
- [[omn/factuality]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
