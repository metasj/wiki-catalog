---
title: "Lexicalized Probabilistic Parsing"
type: concept
group: "Tasks and Modalities"
origin: literature-2000-2026
year: 2000
tags: [nlp, syntax, history]
primary_source: "https://aclanthology.org/A00-2018/"
---

# Lexicalized Probabilistic Parsing

*Added from the 2000 literature gap brainstorm ([[omn/literature-2000-2026]]).*

## Definition

Statistical constituency parsing conditioned on lexical head words and rich generative/MaxEnt context features rather than bare context-free nonterminals.

## Historical significance

Charniak's 2000 parser (alongside Collins's models) pushed Penn Treebank F1 near 90% and demonstrated the decisive importance of lexical conditioning in syntactic disambiguation.

## Primary literature

- [Charniak (2000), A Maximum-Entropy-Inspired Parser, NAACL 2000](https://aclanthology.org/A00-2018/)

## Open questions

- How do modern LLMs resolve PP-attachment and coordination ambiguities that originally motivated lexicalized statistical parsers?

## Connections

- [[omn/constituency-parsing]]
- [[omn/parsing]]
- [[omn/natural-language-processing]]
- [[omn/literature-2000-2026|Literature Brainstorm (2000–2026)]]
- [[omn/union-index|Union Index]]
- [[omn/Contents]]
