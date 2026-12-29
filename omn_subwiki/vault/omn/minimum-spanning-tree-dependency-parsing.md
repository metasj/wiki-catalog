---
title: "Graph-Based MST Dependency Parsing"
type: concept
group: "Tasks and Modalities"
origin: literature-2000-2026
year: 2005
tags: [nlp, syntax]
primary_source: "https://aclanthology.org/H05-1066/"
---

# Graph-Based MST Dependency Parsing

*Added from the 2005 literature gap brainstorm ([[omn/literature-2000-2026]]).*

## Definition

Formulating dependency parsing as finding the maximum spanning tree (via Chu-Liu-Edmonds) over a complete directed graph of word-pair edge scores.

## Historical significance

Enabled exact, fast non-projective dependency parsing for free-word-order languages and established the graph-based paradigm later supercharged by neural biaffine scorers.

## Primary literature

- [McDonald, Pereira, Ribarov, & Hajič (2005), Non-projective Dependency Parsing using Spanning Tree Algorithms, HLT-EMNLP 2005](https://aclanthology.org/H05-1066/)

## Open questions

- How do non-projective cross-lingual dependencies challenge strictly sequential autoregressive models?

## Connections

- [[omn/dependency-parsing]]
- [[omn/parsing]]
- [[omn/multilingual-models]]
- [[omn/literature-2000-2026|Literature Brainstorm (2000–2026)]]
- [[omn/union-index|Union Index]]
- [[omn/Contents]]
