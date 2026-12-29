---
id: nwappk6083wxj
type: concept
created: 2026-12-25
updated: 2026-12-25
sources: ["sources/lora"]
tags: [training, efficiency]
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

## Connections

- [[concepts/transfer-learning]]
- [[concepts/pretraining]]
- [[concepts/knowledge-distillation]]
- [[sources/lora]]
- [[List of NLP research areas]]
