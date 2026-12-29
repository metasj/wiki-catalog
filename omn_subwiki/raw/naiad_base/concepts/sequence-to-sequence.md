---
id: n5kpy8cf5bkj8
type: concept
created: 2026-12-25
updated: 2026-12-25
sources: ["sources/seq2seq", "sources/align-and-translate", "sources/pointer-generator"]
tags: [architecture]
---

# Sequence-to-Sequence Learning

![A recurrent network reads its input one step at a time.](https://commons.wikimedia.org/wiki/Special:FilePath/RNN_architecture.png?width=500)

*A recurrent network reads its input one step at a time. [[rnn-architecture.png|About this image]].*

## Definition

Turning one sequence into another of a different length, with an encoder that reads and a decoder that writes.

## Context

Neural networks at first needed inputs and outputs of a fixed size. The encoder and decoder removed that limit for [[concepts/machine-translation|translation]] and [[concepts/summarization|summarization]]. Squeezing a whole sentence into one vector was the weak point that [[concepts/attention|attention]] fixed.

## Canonical paper

[[sources/seq2seq|Sequence to Sequence Learning with Neural Networks]] (Sutskever et al., 2014). It showed that two recurrent networks could translate directly, with few assumptions about language.

## Open questions

- When is a separate encoder worth having, now that many models use only a decoder?

## Connections

- [[concepts/attention]]
- [[concepts/machine-translation]]
- [[concepts/summarization]]
- [[concepts/transformer]]
- [[concepts/state-space-models]]
- [[sources/seq2seq]]
- [[sources/align-and-translate]]
- [[sources/pointer-generator]]
- [[List of NLP research areas]]
