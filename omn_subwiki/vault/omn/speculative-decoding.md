---
title: "Speculative Decoding"
type: concept
group: "Generation and Control"
origin: literature-2000-2026
year: 2022
tags: [inference, efficiency, decoding]
primary_source: "https://arxiv.org/abs/2211.17192"
---

# Speculative Decoding

*Added from the 2022 literature gap brainstorm ([[omn/literature-2000-2026]]).*

## Definition

An exact, lossless LLM acceleration technique in which a small fast draft model proposes multiple candidate tokens that the large target model verifies in parallel in a single forward pass.

## Historical significance

Exploits memory-bandwidth slack during autoregressive decoding to deliver 2–3x latency speedups while mathematically preserving the exact output distribution of the target model.

## Primary literature

- [Leviathan, Kalman, & Matias (2022/2023), Fast Inference from Transformers via Speculative Decoding, ICML 2023 (arXiv:2211.17192)](https://arxiv.org/abs/2211.17192)

## Open questions

- Can self-speculative multi-token prediction heads (like Medusa/EAGLE/MTP) supersede separate draft models across all serving regimes?

## Connections

- [[omn/llm-inference]]
- [[omn/text-generation]]
- [[omn/knowledge-distillation]]
- [[omn/literature-2000-2026|Literature Brainstorm (2000–2026)]]
- [[omn/union-index|Union Index]]
- [[omn/Contents]]
