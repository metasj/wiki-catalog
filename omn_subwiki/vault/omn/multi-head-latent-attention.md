---
title: "Multi-Head Latent Attention (MLA)"
type: concept
group: "Architectures"
origin: literature-2000-2026
year: 2024
tags: [architecture, efficiency, attention]
primary_source: "https://arxiv.org/abs/2405.04434"
---

# Multi-Head Latent Attention (MLA)

*Added from the 2024 literature gap brainstorm ([[omn/literature-2000-2026]]).*

## Definition

A low-rank key-value joint compression attention mechanism that caches only a compact latent vector per token and absorbs up-projection matrices into query/output weights during inference.

## Historical significance

Cut KV-cache memory by over 90% relative to standard MHA while outperforming GQA—powering DeepSeek-V2/V3 and reshaping open-weight frontier attention design.

## Primary literature

- [DeepSeek-AI (2024), DeepSeek-V2: A Strong, Economical, and Efficient Mixture-of-Experts Language Model, arXiv:2405.04434](https://arxiv.org/abs/2405.04434)

## Open questions

- How well does MLA compose with hardware-aligned sparse attention mechanisms at 1M+ token contexts?

## Connections

- [[omn/efficient-attention]]
- [[omn/llm-inference]]
- [[omn/mixture-of-experts]]
- [[omn/multi-query-attention]]
- [[omn/literature-2000-2026|Literature Brainstorm (2000–2026)]]
- [[omn/union-index|Union Index]]
- [[omn/Contents]]
