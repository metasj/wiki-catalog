---
title: "PagedAttention and Virtualized KV-Cache Serving"
type: concept
group: "Generation and Control"
origin: literature-2000-2026
year: 2023
tags: [systems, inference, efficiency]
primary_source: "https://arxiv.org/abs/2309.06180"
---

# PagedAttention and Virtualized KV-Cache Serving

*Added from the 2023 literature gap brainstorm ([[omn/literature-2000-2026]]).*

## Definition

Applying operating-system virtual memory paging to LLM KV caches so non-contiguous GPU memory blocks can be allocated dynamically and shared across requests and beams with near-zero fragmentation.

## Historical significance

Created vLLM and lifted production LLM serving throughput by an order of magnitude alongside continuous batching and prefix caching.

## Primary literature

- [Kwon et al. (2023), Efficient Memory Management for Large Language Model Serving with PagedAttention, SOSP 2023 (arXiv:2309.06180)](https://arxiv.org/abs/2309.06180)

## Open questions

- How should disaggregated prefill/decode clusters coordinate paged KV caches across RDMA networks at million-token context lengths?

## Connections

- [[omn/llm-inference]]
- [[omn/efficient-attention]]
- [[omn/context-engineering]]
- [[omn/literature-2000-2026|Literature Brainstorm (2000–2026)]]
- [[omn/union-index|Union Index]]
- [[omn/Contents]]
