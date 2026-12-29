---
id: ns6v2eyh7qyjj
type: concept
created: 2026-12-25
updated: 2026-12-25
sources: ["sources/chain-of-thought", "sources/react"]
tags: [generation]
derived_from: concepts/chain-of-thought
origin: base-concepts
catalog_sources: [prompting-guide]
---
# Chain-of-Thought Prompting

## Definition

Having a model write out intermediate steps before its answer.

## Context

Larger models did better at most things, but arithmetic and multi-step reasoning improved slowly. A few worked examples in the prompt, an extension of [[omn/in-context-learning|in-context learning]], brought large gains without new training.

## Canonical paper

[[sources/chain-of-thought|Chain-of-Thought Prompting Elicits Reasoning in Large Language Models]] (Wei et al., 2022). It showed the effect in three large language models on arithmetic, commonsense and symbolic tasks.

## Open questions

- Are the written steps the ones the model really used?

## Perspectives from cataloged wikis

- **[[d:source/omn-prompting-guide|Prompt Engineering Guide (DAIR.AI)]]** — [Chain-of-Thought Prompting](https://www.promptingguide.ai/techniques/cot): Catalogs zero-shot CoT ('Let's think step by step'), few-shot CoT, auto-CoT, and failure modes on arithmetic and symbolic reasoning.

## Connections

- [[omn/in-context-learning]]
- [[omn/language-agents]]
- [[omn/scaling-laws]]
- [[omn/instruction-tuning]]
- [[sources/chain-of-thought]]
- [[sources/react]]
- [[List of NLP research areas]]
