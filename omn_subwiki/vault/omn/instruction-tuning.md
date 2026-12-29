---
id: neh38ngjd12p9
type: concept
created: 2026-12-25
updated: 2026-12-25
sources: ["sources/instructgpt"]
tags: [training, generation]
derived_from: concepts/instruction-tuning
origin: base-concepts
catalog_sources: [aisafety-info, google-ml-glossary]
---
# Instruction Tuning and Human Feedback

![Overview of reinforcement learning from human feedback.](https://commons.wikimedia.org/wiki/Special:FilePath/RLHF_diagram.svg?width=500)

*Overview of reinforcement learning from human feedback. [[rlhf-diagram.png|About this image]].*

## Definition

Training a language model to do what a person asks, using example answers and people's preferences.

## Context

A [[omn/language-modeling|language model]] continues text; it does not by itself follow instructions. [[omn/in-context-learning|Prompts with examples]] helped only in part. Training on demonstrations and rankings made models much easier to use.

## Canonical paper

[[sources/instructgpt|Training language models to follow instructions with human feedback]] (Ouyang et al., 2022). People preferred its answers to those of the far larger GPT-3.

## Open questions

- Whose preferences should a model learn, when people disagree?

## Perspectives from cataloged wikis

- **[[d:source/omn-google-ml-glossary|Google Machine Learning & Generative AI Glossary]]** — [Reinforcement Learning from Human Feedback (RLHF)](https://developers.google.com/machine-learning/glossary#reinforcement-learning-from-human-feedback-rlhf): Defines RLHF cleanly as a post-training paradigm combining a preference-trained reward model with policy optimization to align LLM outputs with human judgments.
- **[[d:source/omn-aisafety-info|AISafety.info (Stampy AI Safety Wiki)]]** — [What is reinforcement learning from human feedback RLHF](https://aisafety.info/questions/88FN/What-is-reinforcement-learning-from-human-feedback-RLHF): Analyzes RLHF from an AI safety perspective, noting its effectiveness for helpfulness/harmlessness alongside limitations like sycophancy, reward hacking, and evaluator blind spots.

## Connections

- [[omn/in-context-learning]]
- [[omn/transfer-learning]]
- [[omn/chain-of-thought]]
- [[omn/factuality]]
- [[omn/language-agents]]
- [[sources/instructgpt]]
- [[List of NLP research areas]]
