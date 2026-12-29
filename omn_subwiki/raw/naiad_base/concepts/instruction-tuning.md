---
id: neh38ngjd12p9
type: concept
created: 2026-12-25
updated: 2026-12-25
sources: ["sources/instructgpt"]
tags: [training, generation]
---

# Instruction Tuning and Human Feedback

![Overview of reinforcement learning from human feedback.](https://commons.wikimedia.org/wiki/Special:FilePath/RLHF_diagram.svg?width=500)

*Overview of reinforcement learning from human feedback. [[rlhf-diagram.png|About this image]].*

## Definition

Training a language model to do what a person asks, using example answers and people's preferences.

## Context

A [[concepts/language-modeling|language model]] continues text; it does not by itself follow instructions. [[concepts/in-context-learning|Prompts with examples]] helped only in part. Training on demonstrations and rankings made models much easier to use.

## Canonical paper

[[sources/instructgpt|Training language models to follow instructions with human feedback]] (Ouyang et al., 2022). People preferred its answers to those of the far larger GPT-3.

## Open questions

- Whose preferences should a model learn, when people disagree?

## Connections

- [[concepts/in-context-learning]]
- [[concepts/transfer-learning]]
- [[concepts/chain-of-thought]]
- [[concepts/factuality]]
- [[concepts/language-agents]]
- [[sources/instructgpt]]
- [[List of NLP research areas]]
