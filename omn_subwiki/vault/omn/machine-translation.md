---
id: n9mx1n8fr22kp
type: concept
created: 2026-12-25
updated: 2026-12-25
sources: ["sources/gnmt", "sources/subword-units", "sources/seq2seq", "sources/align-and-translate"]
tags: [task, generation]
derived_from: concepts/machine-translation
origin: base-concepts
catalog_sources: [jurafsky-martin-slp3]
---
# Machine Translation

## Definition

Translating text from one language into another automatically.

## Context

Translation has driven much of the field. Phrase-based statistical systems led until neural models took over around 2016. [[omn/attention|Attention]], [[omn/tokenization|subword tokens]] and the [[omn/transformer|Transformer]] were all first shown on translation. [[omn/multilingual-models|Multilingual models]] now cover many languages at once.

## Canonical paper

[[sources/gnmt|Google's Neural Machine Translation System: Bridging the Gap between Human and Machine Translation]] (Wu et al., 2016). It described a complete neural translation system built for production use.

## Open questions

- How well can translation work for languages with little written text?

## Perspectives from cataloged wikis

- **[[d:source/omn-jurafsky-martin-slp3|Speech and Language Processing, 3rd ed. (Jurafsky & Martin)]]** — [Machine Translation](https://web.stanford.edu/~jurafsky/slp3/13.pdf): Surveys linguistic divergence (typology, word order, morphology), encoder-decoder neural MT, multilingual translation, and modern LLM prompting for translation.

## Connections

- [[omn/attention]]
- [[omn/sequence-to-sequence]]
- [[omn/tokenization]]
- [[omn/transformer]]
- [[omn/multilingual-models]]
- [[omn/evaluation-metrics]]
- [[sources/gnmt]]
- [[sources/subword-units]]
- [[sources/seq2seq]]
- [[sources/align-and-translate]]
- [[List of NLP research areas]]
