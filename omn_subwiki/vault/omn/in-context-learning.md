---
id: nrp6jma8ewd54
type: concept
created: 2026-12-25
updated: 2026-12-25
sources: ["sources/gpt-3", "sources/instructgpt", "sources/chain-of-thought", "sources/emergent-abilities"]
tags: [generation]
derived_from: concepts/in-context-learning
origin: base-concepts
catalog_sources: [google-ml-glossary]
---
# In-Context Learning

## Definition

Doing a new task from instructions or a few examples in the prompt, without changing the model.

## Context

Fine-tuning needs labeled examples for each task. Very large [[omn/language-modeling|language models]] turned out to pick up a task from the prompt alone, which became one of the main arguments for [[omn/scaling-laws|scaling]]. [[omn/instruction-tuning|Instruction tuning]] later made prompts work without examples.

## Canonical paper

[[sources/gpt-3|Language Models are Few-Shot Learners]] (Brown et al., 2020). GPT-3 showed that few-shot performance improves greatly with size, sometimes matching fine-tuned systems.

## Open questions

- What does a model do inside when it learns from examples in a prompt?

## Perspectives from cataloged wikis

- **[[d:source/omn-google-ml-glossary|Google Machine Learning & Generative AI Glossary]]** — [few-shot prompting](https://developers.google.com/machine-learning/glossary#few-shot-prompting): Contrasts zero-shot, one-shot, and few-shot prompting as practical interfaces to in-context learning without updating model parameters.

## Connections

- [[omn/language-modeling]]
- [[omn/scaling-laws]]
- [[omn/transfer-learning]]
- [[omn/instruction-tuning]]
- [[omn/chain-of-thought]]
- [[sources/gpt-3]]
- [[sources/instructgpt]]
- [[sources/chain-of-thought]]
- [[sources/emergent-abilities]]
- [[List of NLP research areas]]
