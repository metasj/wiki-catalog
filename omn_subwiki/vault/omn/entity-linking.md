---
title: "Entity Linking"
type: concept
group: "Tasks and Modalities"
origin: catalog-expansion
tags: [tasks, nlp, knowledge]
aliases: ["Named entity disambiguation", "NED", "Wikification"]
catalog_sources: [nlp-progress]
---

# Entity Linking

## Definition

Linking entity mentions in unstructured text to their canonical unique identifiers in a target knowledge base such as Wikipedia or Wikidata.

## Context

Following [[omn/named-entity-recognition|named entity recognition]], entity linking resolves ambiguity (e.g., 'Apple' the company vs. fruit) and surface variation ('NYC' vs. 'New York City'). Modern systems use bi-encoder [[omn/dense-retrieval|dense retrieval]] or autoregressive constrained generation (GENRE) over entity titles.

## Key ideas

- Combines mention detection, candidate generation, and contextual disambiguation.
- Anchors unstructured text to structured graphs (Wikidata Q-IDs) and provenance citations.
- Essential for knowledge-graph construction and grounded multi-document synthesis.

## Reference wiki sources

- **[[d:source/omn-nlp-progress|NLP-Progress (Sebastian Ruder)]]**: [Entity Linking](https://nlpprogress.com/english/entity_linking.html)

## Open questions

- How can entity linkers gracefully handle emerging out-of-KB entities and rapidly evolving names?

## Connections

- [[omn/named-entity-recognition]]
- [[omn/coreference-resolution]]
- [[omn/dense-retrieval]]
- [[omn/retrieval-augmented-generation]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
