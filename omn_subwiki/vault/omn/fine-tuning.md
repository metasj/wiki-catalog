---
title: "Fine-Tuning"
type: concept
group: "Training and Optimization"
origin: catalog-expansion
tags: [training, adaptation]
aliases: ["Supervised fine-tuning", "SFT", "Full fine-tuning"]
catalog_sources: [google-ml-glossary]
---

# Fine-Tuning

## Definition

Continuing to train a pretrained model's weights on a smaller, targeted dataset to adapt it to a specific domain, style, or task.

## Context

Fine-tuning operationalizes [[omn/transfer-learning|transfer learning]] for modern foundation models. It ranges from updating all parameters (full fine-tuning) to [[omn/parameter-efficient-tuning|parameter-efficient methods]] like LoRA, and serves as the supervised stage (SFT) inside [[omn/post-training|LLM post-training]].

## Key ideas

- Uses much lower learning rates and fewer steps than [[omn/pretraining|pretraining]] to retain broad knowledge.
- Supervised fine-tuning teaches formatting, instruction following, and domain conventions.
- Excessive fine-tuning on narrow distributions can cause catastrophic forgetting or calibration drift.

## Reference wiki sources

- **[[d:source/omn-google-ml-glossary|Google Machine Learning & Generative AI Glossary]]**: [fine-tuning](https://developers.google.com/machine-learning/glossary#fine-tuning)

## Open questions

- When is fine-tuning strictly superior to [[omn/retrieval-augmented-generation|RAG]] or [[omn/context-engineering|context engineering]] for injecting domain knowledge?

## Connections

- [[omn/pretraining]]
- [[omn/post-training]]
- [[omn/parameter-efficient-tuning]]
- [[omn/transfer-learning]]
- [[omn/instruction-tuning]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
