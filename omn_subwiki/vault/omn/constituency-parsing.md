---
title: "Constituency Parsing"
type: concept
group: "Tasks and Modalities"
origin: catalog-expansion
tags: [tasks, nlp, syntax]
aliases: ["Phrase-structure parsing", "CFG parsing"]
catalog_sources: [nlp-progress]
---

# Constituency Parsing

## Definition

Decomposing a sentence into nested hierarchical syntactic phrases (such as noun phrases and verb phrases) governed by a context-free grammar.

## Context

Rooted in generative linguistics and the Penn Treebank, constituency parsing evolved from probabilistic CFGs (CKY algorithm) to chart-based neural span parsers and sequence-to-sequence linearized tree parsers.

## Key ideas

- Represents hierarchical phrasal boundaries rather than direct word-to-word head links.
- Evaluated using labeled bracket precision, recall, and F1 (EVALB).
- Closely paired with [[omn/dependency-parsing|dependency parsing]] and Combinatory Categorial Grammar (CCG).

## Reference wiki sources

- **[[d:source/omn-nlp-progress|NLP-Progress (Sebastian Ruder)]]**: [Constituency parsing](https://nlpprogress.com/english/constituency_parsing.html)

## Open questions

- To what extent do Transformer attention heads rediscover hierarchical constituency structure without explicit syntactic supervision?

## Connections

- [[omn/parsing]]
- [[omn/dependency-parsing]]
- [[omn/natural-language-processing]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
