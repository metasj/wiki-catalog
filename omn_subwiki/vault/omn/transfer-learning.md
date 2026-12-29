---
id: nhcj7282nchw0
type: concept
created: 2026-12-25
updated: 2026-12-25
sources: ["sources/t5", "sources/lora", "sources/glue", "sources/clip"]
tags: [training]
derived_from: concepts/transfer-learning
origin: base-concepts
---
# Transfer Learning

## Definition

Reusing what a model learned on one task or body of text to do better on another.

## Context

Task by task training wasted effort, because each model relearned the language. Transfer learning shares that cost: [[omn/pretraining|pretrain]] once, then fine-tune many times. Its price is a large model to adapt, which led to [[omn/parameter-efficient-tuning|parameter-efficient tuning]].

## Canonical paper

[[sources/t5|Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer]] (Raffel et al., 2019). It compared many transfer methods under one format, in which every task turns text into text.

## Open questions

- How can we tell beforehand whether knowledge will transfer to a new task?

## Connections

- [[omn/pretraining]]
- [[omn/parameter-efficient-tuning]]
- [[omn/evaluation-benchmarks]]
- [[omn/in-context-learning]]
- [[omn/knowledge-distillation]]
- [[omn/question-answering]]
- [[omn/instruction-tuning]]
- [[omn/sentiment-analysis]]
- [[omn/multilingual-models]]
- [[sources/t5]]
- [[sources/lora]]
- [[sources/glue]]
- [[sources/clip]]
- [[List of NLP research areas]]
