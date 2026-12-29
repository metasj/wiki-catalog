---
title: "Soft Prompt Tuning and Prefix Tuning"
type: concept
group: "Training and Optimization"
origin: literature-2000-2026
year: 2021
tags: [training, adaptation, prompting]
primary_source: "https://aclanthology.org/2021.acl-long.353/"
---

# Soft Prompt Tuning and Prefix Tuning

*Added from the 2021 literature gap brainstorm ([[omn/literature-2000-2026]]).*

## Definition

Adapting a frozen pretrained language model by optimizing a small sequence of continuous virtual prompt vectors prepended to inputs or attention keys/values.

## Historical significance

Showed that conditioning frozen LLMs via continuous prompt vectors approaches full fine-tuning performance as model scale grows, complementing LoRA in the PEFT ecosystem.

## Primary literature

- [Li & Liang (2021), Prefix-Tuning: Optimizing Continuous Prompts for Generation, ACL 2021; Lester et al. (2021), EMNLP 2021](https://aclanthology.org/2021.acl-long.353/)

## Open questions

- Why did weight-space low-rank adapters (LoRA) win out practically over input-space soft prompts for most fine-tuning workflows?

## Connections

- [[omn/parameter-efficient-tuning]]
- [[omn/in-context-learning]]
- [[omn/fine-tuning]]
- [[omn/literature-2000-2026|Literature Brainstorm (2000–2026)]]
- [[omn/union-index|Union Index]]
- [[omn/Contents]]
