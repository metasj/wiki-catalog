---
title: "Multi-Query and Grouped-Query Attention (MQA / GQA)"
type: concept
group: "Architectures"
origin: literature-2000-2026
year: 2019
tags: [architecture, efficiency, inference]
primary_source: "https://arxiv.org/abs/1911.02150"
---

# Multi-Query and Grouped-Query Attention (MQA / GQA)

*Added from the 2019 literature gap brainstorm ([[omn/literature-2000-2026]]).*

## Definition

Attention variants that share key and value projection heads across all query heads (MQA) or groups of query heads (GQA) to dramatically shrink KV-cache memory bandwidth during autoregressive decoding.

## Historical significance

Became an architectural standard across modern open and frontier LLMs (PaLM, Llama 2/3, Mistral, Qwen) to unlock fast long-context serving.

## Primary literature

- [Shazeer (2019), Fast Transformer Decoding: One Write-Head is All You Need, arXiv:1911.02150](https://arxiv.org/abs/1911.02150)

## Open questions

- How does Grouped-Query Attention compare to low-rank Multi-Head Latent Attention (MLA) in quality-per-KV-byte?

## Connections

- [[omn/efficient-attention]]
- [[omn/llm-inference]]
- [[omn/self-attention]]
- [[omn/literature-2000-2026|Literature Brainstorm (2000–2026)]]
- [[omn/union-index|Union Index]]
- [[omn/Contents]]
