---
id: nwappk6083wxj
type: concept
created: 2026-12-25
updated: 2026-12-25
sources: ["sources/lora"]
tags: [training, efficiency]
derived_from: concepts/parameter-efficient-tuning
origin: base-concepts
catalog_sources: [hf-llm-course]
---
# Parameter-Efficient Tuning

## Definition

Adapting a large model by training only a small number of added or chosen weights.

## Context

Full fine-tuning makes a complete copy of the model for every task. With billions of weights that is too much to store and serve. Small add-ons keep one shared model and swap a light part for each task.

## Canonical paper

[[sources/lora|LoRA: Low-Rank Adaptation of Large Language Models]] (Hu et al., 2021). LoRA freezes the model and trains small matrices beside its layers, with quality on a par with full fine-tuning in its tests.

## Open questions

- What can a small add-on not teach a model?

## Perspectives from cataloged wikis

- **[[d:source/omn-hf-llm-course|Hugging Face LLM & NLP Course]]** — [LoRA (Low-Rank Adaptation)](https://huggingface.co/learn/llm-course/chapter11/4): Details practical rank selection (`r`), target projection matrices, scaling (`alpha`), and memory savings when adapting billion-parameter LLMs with LoRA and QLoRA.

## Connections

- [[omn/transfer-learning]]
- [[omn/pretraining]]
- [[omn/knowledge-distillation]]
- [[sources/lora]]
- [[List of NLP research areas]]
