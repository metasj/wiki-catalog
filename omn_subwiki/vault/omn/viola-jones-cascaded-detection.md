---
title: "Cascaded Real-Time Feature Classifiers"
type: concept
group: "Foundations and Theory"
origin: literature-2000-2026
year: 2001
tags: [efficiency, classification, systems]
primary_source: "https://doi.org/10.1109/CVPR.2001.990517"
---

# Cascaded Real-Time Feature Classifiers

*Added from the 2001 literature gap brainstorm ([[omn/literature-2000-2026]]).*

## Definition

An attentional cascade architecture that applies cheap early-exit classifiers to reject easy negatives quickly and reserves heavy computation for hard ambiguous inputs.

## Historical significance

While famous for real-time face detection, the cascaded early-exit principle now reappears across modern LLM routing, speculative decoding, and tiered safety guardrails.

## Primary literature

- [Viola & Jones (2001), Rapid Object Detection using a Boosted Cascade of Simple Features, CVPR 2001](https://doi.org/10.1109/CVPR.2001.990517)

## Open questions

- How well can learned confidence cascades route easy queries to small LLMs without losing frontier-model accuracy on subtle edge cases?

## Connections

- [[omn/classification-algorithms]]
- [[omn/llm-inference]]
- [[omn/efficient-attention]]
- [[omn/literature-2000-2026|Literature Brainstorm (2000–2026)]]
- [[omn/union-index|Union Index]]
- [[omn/Contents]]
