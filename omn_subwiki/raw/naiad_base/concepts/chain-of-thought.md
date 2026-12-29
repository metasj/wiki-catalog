---
id: ns6v2eyh7qyjj
type: concept
created: 2026-12-25
updated: 2026-12-25
sources: ["sources/chain-of-thought", "sources/react"]
tags: [generation]
---

# Chain-of-Thought Prompting

## Definition

Having a model write out intermediate steps before its answer.

## Context

Larger models did better at most things, but arithmetic and multi-step reasoning improved slowly. A few worked examples in the prompt, an extension of [[concepts/in-context-learning|in-context learning]], brought large gains without new training.

## Canonical paper

[[sources/chain-of-thought|Chain-of-Thought Prompting Elicits Reasoning in Large Language Models]] (Wei et al., 2022). It showed the effect in three large language models on arithmetic, commonsense and symbolic tasks.

## Open questions

- Are the written steps the ones the model really used?

## Connections

- [[concepts/in-context-learning]]
- [[concepts/language-agents]]
- [[concepts/scaling-laws]]
- [[concepts/instruction-tuning]]
- [[sources/chain-of-thought]]
- [[sources/react]]
- [[List of NLP research areas]]
