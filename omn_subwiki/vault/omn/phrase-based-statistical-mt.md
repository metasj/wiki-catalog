---
title: "Phrase-Based Statistical Machine Translation"
type: concept
group: "Tasks and Modalities"
origin: literature-2000-2026
year: 2003
tags: [nlp, translation, history]
primary_source: "https://aclanthology.org/N03-1017/"
---

# Phrase-Based Statistical Machine Translation

*Added from the 2003 literature gap brainstorm ([[omn/literature-2000-2026]]).*

## Definition

Statistical machine translation translating contiguous multi-word phrases via log-linear feature combinations of translation tables, reordering models, and n-gram language models.

## Historical significance

Replaced word-based IBM models and served as the dominant production machine translation paradigm (Moses, early Google Translate) until neural seq2seq MT arrived in 2014–2016.

## Primary literature

- [Koehn, Och, & Marcu (2003), Statistical Phrase-Based Translation, HLT-NAACL 2003](https://aclanthology.org/N03-1017/)

## Open questions

- Do phrase-table constraints or lexicon memories still help neural MT on extremely low-resource or technical terminology domains?

## Connections

- [[omn/machine-translation]]
- [[omn/n-gram-language-models]]
- [[omn/beam-search]]
- [[omn/literature-2000-2026|Literature Brainstorm (2000–2026)]]
- [[omn/union-index|Union Index]]
- [[omn/Contents]]
