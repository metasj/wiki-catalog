---
title: "Large Language Diffusion Models (LLaDA)"
type: concept
group: "Architectures"
origin: literature-2000-2026
year: 2025
tags: [architecture, generative, language-modeling]
primary_source: "https://arxiv.org/abs/2502.09992"
---

# Large Language Diffusion Models (LLaDA)

*Added from the 2025 literature gap brainstorm ([[omn/literature-2000-2026]]).*

## Definition

Non-autoregressive discrete masked diffusion language models trained from scratch at billion-to-100B parameter scale using a bidirectional Transformer that iteratively unmasks tokens in parallel.

## Historical significance

Challenged the dogma that scalable LLM intelligence requires strictly left-to-right autoregressive modeling, showing competitive 8B–100B performance while avoiding the reversal curse and enabling parallel block decoding.

## Primary literature

- [Nie et al. (2025), Large Language Diffusion Models, arXiv:2502.09992](https://arxiv.org/abs/2502.09992)

## Open questions

- Can discrete diffusion LLMs match autoregressive KV-cache efficiency while offering faster parallel multi-token generation?

## Connections

- [[omn/masked-language-modeling]]
- [[omn/causal-language-modeling]]
- [[omn/diffusion-probabilistic-models]]
- [[omn/large-language-models]]
- [[omn/literature-2000-2026|Literature Brainstorm (2000–2026)]]
- [[omn/union-index|Union Index]]
- [[omn/Contents]]
