---
id: nfnr4v9ppkvwr
type: concept
created: 2026-12-25
updated: 2026-12-25
sources: ["sources/neural-text-degeneration"]
tags: [generation]
derived_from: concepts/text-generation
origin: base-concepts
---
# Text Generation and Decoding

## Definition

Choosing words one after another from a model's predictions to make a text.

## Context

A [[omn/language-modeling|language model]] gives probabilities, not a text. Always taking the likeliest words works for [[omn/machine-translation|translation]] but gives dull, repetitive stories. Choosing at random from all words gives nonsense.

## Canonical paper

[[sources/neural-text-degeneration|The Curious Case of Neural Text Degeneration]] (Holtzman et al., 2019). It described the problem and proposed nucleus sampling, which draws only from the most probable words.

## Open questions

- How can a system be varied and still correct?

## Connections

- [[omn/language-modeling]]
- [[omn/summarization]]
- [[omn/evaluation-metrics]]
- [[omn/retrieval-augmented-generation]]
- [[sources/neural-text-degeneration]]
- [[List of NLP research areas]]
