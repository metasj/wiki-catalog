---
title: "Zero-Shot Prompting"
type: concept
group: "Generation and Control"
origin: catalog-expansion
tags: [generation, prompting]
aliases: ["Zero-shot inference"]
catalog_sources: [prompting-guide]
---

# Zero-Shot Prompting

## Definition

Directing a pretrained or instruction-tuned language model to perform a task purely via natural-language instructions, without providing worked input-output examples.

## Context

Zero-shot prompting demonstrates the generality of [[omn/instruction-tuning|instruction-tuned]] [[omn/large-language-models|LLMs]] and contrasts with few-shot [[omn/in-context-learning|in-context learning]]. Combined with structured role, constraint, and output-format instructions, it is the default starting baseline for prompt engineering.

## Key ideas

- Relies on task specifications aligning with pretraining and post-training distributions.
- Sensitive to phrasing, ambiguity, and output-schema specification.
- Can be extended with zero-shot [[omn/chain-of-thought|chain-of-thought]] triggers for multi-step reasoning.

## Reference wiki sources

- **[[d:source/omn-prompting-guide|Prompt Engineering Guide (DAIR.AI)]]**: [Zero-Shot Prompting](https://www.promptingguide.ai/techniques/zeroshot)

## Open questions

- As reasoning models mature, when do few-shot examples still outperform clear zero-shot specifications?

## Connections

- [[omn/in-context-learning]]
- [[omn/instruction-tuning]]
- [[omn/chain-of-thought]]
- [[omn/context-engineering]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
