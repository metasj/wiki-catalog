---
title: "Minimum Error Rate Training (MERT)"
type: concept
group: "Training and Optimization"
origin: literature-2000-2026
year: 2003
tags: [optimization, nlp, evaluation]
primary_source: "https://aclanthology.org/P03-1021/"
---

# Minimum Error Rate Training (MERT)

*Added from the 2003 literature gap brainstorm ([[omn/literature-2000-2026]]).*

## Definition

A coordinate-ascent optimization method that directly tunes model weights to maximize non-differentiable sequence evaluation metrics such as BLEU over k-best translation lists.

## Historical significance

Demonstrated the value of optimizing directly for task-level sequence metrics rather than surrogate likelihood—an idea echoed today in sequence-level RL and GRPO.

## Primary literature

- [Och (2003), Minimum Error Rate Training in Statistical Machine Translation, ACL 2003](https://aclanthology.org/P03-1021/)

## Open questions

- How closely do modern direct-metric RL objectives avoid overfitting to automatic metrics compared to MERT's BLEU overfitting?

## Connections

- [[omn/machine-translation]]
- [[omn/evaluation-metrics]]
- [[omn/policy-gradient-methods]]
- [[omn/literature-2000-2026|Literature Brainstorm (2000–2026)]]
- [[omn/union-index|Union Index]]
- [[omn/Contents]]
