---
id: njq5c9sqt64vx
type: concept
created: 2026-12-25
updated: 2026-12-25
sources: ["sources/biaffine-parser", "sources/what-does-bert-look-at"]
tags: [task]
derived_from: concepts/parsing
origin: base-concepts
catalog_sources: [nlp-progress]
---
# Syntactic Parsing

![A dependency graph: each arrow links a word to a word that depends on it.](https://commons.wikimedia.org/wiki/Special:FilePath/Latex-dependency-parse-example-with-tikz-dependency.png?width=500)

*A dependency graph: each arrow links a word to a word that depends on it. [[dependency-parse.png|About this image]].*

## Definition

Working out the grammatical structure of a sentence.

## Context

Parsing was long seen as a necessary first step for understanding. Models trained end to end now often skip it, but it remains useful for studying language, and for [[omn/interpretability|checking]] what large models know of grammar.

## Canonical paper

[[sources/biaffine-parser|Deep Biaffine Attention for Neural Dependency Parsing]] (Dozat and Manning, 2016). It is a simple and accurate neural parser that uses [[omn/attention|attention]] to link each word to its head.

## Open questions

- Does explicit grammar still help, for example with little data?

## Perspectives from cataloged wikis

- **[[d:source/omn-nlp-progress|NLP-Progress (Sebastian Ruder)]]** — [Combinatory Categorical Grammar](https://nlpprogress.com/english/ccg.html): Tracks benchmark progress across Penn Treebank, Universal Dependencies, and CCG supertagging/parsing alongside neural parsers.

## Connections

- [[omn/attention]]
- [[omn/named-entity-recognition]]
- [[omn/interpretability]]
- [[sources/biaffine-parser]]
- [[sources/what-does-bert-look-at]]
- [[List of NLP research areas]]
