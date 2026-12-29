---
title: "Temperature Sampling"
type: concept
group: "Generation and Control"
origin: catalog-expansion
tags: [generation, decoding]
aliases: ["Softmax temperature", "Sampling temperature"]
catalog_sources: [google-ml-glossary]
---

# Temperature Sampling

## Definition

A decoding hyperparameter that rescales model logits prior to the softmax function, controlling the entropy and randomness of generated tokens.

## Context

Within [[omn/text-generation|text generation and decoding]], dividing logits by temperature `T < 1` sharpens the distribution toward high-probability tokens (approaching greedy decoding as `T -> 0`), whereas `T > 1` flattens probabilities to increase diversity at the risk of incoherence. Usually combined with top-k or nucleus (top-p) truncation.

## Key ideas

- Scales `softmax(z / T)` without altering the rank order of candidate tokens.
- Lower temperatures favor deterministic factual or coding tasks; moderate temperatures aid creative generation and [[omn/self-consistency|self-consistency]] sampling.
- Temperature scaling is also used post-hoc to calibrate classifier confidence probabilities.

## Reference wiki sources

- **[[d:source/omn-google-ml-glossary|Google Machine Learning & Generative AI Glossary]]**: [temperature](https://developers.google.com/machine-learning/glossary#temperature)

## Open questions

- Can adaptive token-wise temperature schedules (e.g., min-p or entropy-aware sampling) consistently outperform fixed temperature settings?

## Connections

- [[omn/text-generation]]
- [[omn/beam-search]]
- [[omn/self-consistency]]
- [[omn/llm-inference]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
