---
id: nhcj7282nchw0
type: concept
created: 2026-12-25
updated: 2026-12-25
sources: ["sources/t5", "sources/lora", "sources/glue", "sources/clip"]
tags: [training]
---

# Transfer Learning

## Definition

Reusing what a model learned on one task or body of text to do better on another.

## Context

Task by task training wasted effort, because each model relearned the language. Transfer learning shares that cost: [[concepts/pretraining|pretrain]] once, then fine-tune many times. Its price is a large model to adapt, which led to [[concepts/parameter-efficient-tuning|parameter-efficient tuning]].

## Canonical paper

[[sources/t5|Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer]] (Raffel et al., 2019). It compared many transfer methods under one format, in which every task turns text into text.

## Open questions

- How can we tell beforehand whether knowledge will transfer to a new task?

## Connections

- [[concepts/pretraining]]
- [[concepts/parameter-efficient-tuning]]
- [[concepts/evaluation-benchmarks]]
- [[concepts/in-context-learning]]
- [[concepts/knowledge-distillation]]
- [[concepts/question-answering]]
- [[concepts/instruction-tuning]]
- [[concepts/sentiment-analysis]]
- [[concepts/multilingual-models]]
- [[sources/t5]]
- [[sources/lora]]
- [[sources/glue]]
- [[sources/clip]]
- [[List of NLP research areas]]
