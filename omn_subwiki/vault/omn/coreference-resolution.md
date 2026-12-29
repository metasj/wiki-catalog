---
title: "Coreference Resolution"
type: concept
group: "Tasks and Modalities"
origin: catalog-expansion
tags: [tasks, nlp]
aliases: ["Anaphora resolution", "Mention clustering"]
catalog_sources: [nlp-progress]
---

# Coreference Resolution

## Definition

The task of identifying all textual expressions (mentions) in a document that refer to the same underlying real-world entity.

## Context

Coreference resolution bridges syntax, semantics, and world knowledge—resolving pronouns, definite descriptions, and aliases across sentences. Benchmarks like OntoNotes and Winograd Schema Challenge drove progress from mention-pair classifiers to end-to-end span-based neural models and LLM prompting.

## Key ideas

- Combines mention detection with clustering mentions into entity equivalence classes.
- Hard cases (like Winograd schemas) require commonsense causal reasoning rather than surface agreement.
- Essential for accurate [[omn/entity-linking|entity linking]], document-level QA, and information extraction.

## Reference wiki sources

- **[[d:source/omn-nlp-progress|NLP-Progress (Sebastian Ruder)]]**: [Coreference resolution](https://nlpprogress.com/english/coreference_resolution.html)

## Open questions

- Do frontier LLMs resolve long-document coreference robustly when entities shift roles or share similar names?

## Connections

- [[omn/entity-linking]]
- [[omn/named-entity-recognition]]
- [[omn/discourse-coherence]]
- [[omn/question-answering]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
