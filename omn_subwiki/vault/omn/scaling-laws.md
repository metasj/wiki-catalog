---
id: n9pj49e8t2x21
type: concept
created: 2026-12-25
updated: 2026-12-25
sources: ["sources/scaling-laws", "sources/chinchilla", "sources/switch-transformers", "sources/emergent-abilities", "sources/emergent-mirage"]
tags: [training, efficiency]
derived_from: concepts/scaling-laws
origin: base-concepts
---
# Scaling Laws

![Scores on two benchmarks, BIG-Bench Hard and MMLU, against computing scale, with fitted curves.](https://commons.wikimedia.org/wiki/Special:FilePath/MMLU_performance_vs_AI_scale.png?width=500)

*Scores on two benchmarks, BIG-Bench Hard and MMLU, against computing scale, with fitted curves. [[mmlu-and-scale.png|About this image]].*

## Definition

Regular relations between the size of a model, its data and computing time, and how well it predicts.

## Context

Large [[omn/pretraining|pretraining]] runs are too expensive to repeat, so people wanted to forecast them from small ones. The first laws favored ever larger models. A later study found that data should grow just as fast. See [[contradictions]]. Whether some abilities appear suddenly with size is disputed as well.

## Canonical paper

[[sources/scaling-laws|Scaling Laws for Neural Language Models]] (Kaplan et al., 2020). It found that the loss falls as a power law over many orders of magnitude.

## Open questions

- Do the laws still hold when good training text runs short?

## Connections

- [[omn/language-modeling]]
- [[omn/pretraining]]
- [[omn/in-context-learning]]
- [[omn/mixture-of-experts]]
- [[omn/training-data]]
- [[omn/chain-of-thought]]
- [[sources/scaling-laws]]
- [[sources/chinchilla]]
- [[sources/switch-transformers]]
- [[sources/emergent-abilities]]
- [[sources/emergent-mirage]]
- [[List of NLP research areas]]
