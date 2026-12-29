---
title: "Beam Search"
type: concept
group: "Generation and Control"
origin: catalog-expansion
tags: [generation, decoding]
aliases: ["Beam decoding"]
catalog_sources: [d2l]
---

# Beam Search

## Definition

A heuristic breadth-first decoding algorithm that maintains the top `k` highest-scoring partial output sequences at each generation step.

## Context

Standard in [[omn/machine-translation|neural machine translation]] and [[omn/speech-recognition|speech recognition]], beam search improves over greedy decoding by avoiding locally optimal tokens that lead to dead ends. For open-ended creative text, however, maximizing sequence likelihood often produces dull or repetitive output, motivating [[omn/temperature-sampling|nucleus/temperature sampling]].

## Key ideas

- Beam width `k` trades off search quality against `k`-fold decoding compute.
- Length penalties prevent bias toward overly short sequences under summed log-probabilities.
- Recently re-emerged in test-time search over reasoning steps paired with process reward models.

## Reference wiki sources

- **[[d:source/omn-d2l|Dive into Deep Learning (D2L.ai)]]**: [Beam Search](https://d2l.ai/chapter_recurrent-modern/beam-search.html)

## Open questions

- How does step-level beam search guided by verifiers compare to parallel best-of-N sampling for LLM reasoning?

## Connections

- [[omn/text-generation]]
- [[omn/temperature-sampling]]
- [[omn/machine-translation]]
- [[omn/tree-of-thoughts]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
