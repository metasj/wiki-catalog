---
title: "Dependency Parsing"
type: concept
group: "Tasks and Modalities"
origin: catalog-expansion
tags: [tasks, nlp, syntax]
aliases: ["Universal Dependencies parsing"]
catalog_sources: [nlp-progress]
---

# Dependency Parsing

## Definition

Analyzing a sentence's grammatical structure as a directed tree of binary asymmetric head-dependent relations between words.

## Context

Popularized cross-lingually by the Universal Dependencies project, dependency parsing maps cleanly onto languages with flexible word order. Neural transition-based and graph-based (deep biaffine) parsers achieved >95% unlabeled attachment accuracy on standard English treebanks.

## Key ideas

- Graph-based parsers score candidate arcs globally (e.g., via Chu-Liu-Edmonds maximum spanning tree); transition-based parsers build trees incrementally.
- Directly exposes predicate-argument and modifier links useful for information extraction.
- Structural probing studies show pretrained Transformers implicitly encode dependency trees in linear subspaces.

## Reference wiki sources

- **[[d:source/omn-nlp-progress|NLP-Progress (Sebastian Ruder)]]**: [Dependency parsing](https://nlpprogress.com/english/dependency_parsing.html)

## Open questions

- Can explicit dependency structure still improve parsing and semantic transfer for morphologically rich low-resource languages?

## Connections

- [[omn/parsing]]
- [[omn/constituency-parsing]]
- [[omn/semantic-role-labeling]]
- [[omn/natural-language-processing]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
