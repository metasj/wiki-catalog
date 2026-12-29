---
id: nrp6jma8ewd54
type: concept
created: 2026-12-25
updated: 2026-12-25
sources: ["sources/gpt-3", "sources/instructgpt", "sources/chain-of-thought", "sources/emergent-abilities"]
tags: [generation]
---

# In-Context Learning

## Definition

Doing a new task from instructions or a few examples in the prompt, without changing the model.

## Context

Fine-tuning needs labeled examples for each task. Very large [[concepts/language-modeling|language models]] turned out to pick up a task from the prompt alone, which became one of the main arguments for [[concepts/scaling-laws|scaling]]. [[concepts/instruction-tuning|Instruction tuning]] later made prompts work without examples.

## Canonical paper

[[sources/gpt-3|Language Models are Few-Shot Learners]] (Brown et al., 2020). GPT-3 showed that few-shot performance improves greatly with size, sometimes matching fine-tuned systems.

## Open questions

- What does a model do inside when it learns from examples in a prompt?

## Connections

- [[concepts/language-modeling]]
- [[concepts/scaling-laws]]
- [[concepts/transfer-learning]]
- [[concepts/instruction-tuning]]
- [[concepts/chain-of-thought]]
- [[sources/gpt-3]]
- [[sources/instructgpt]]
- [[sources/chain-of-thought]]
- [[sources/emergent-abilities]]
- [[List of NLP research areas]]
