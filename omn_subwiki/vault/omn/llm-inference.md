---
title: "LLM Inference and Deployment"
type: concept
group: "Generation and Control"
origin: catalog-expansion
tags: [efficiency, inference, systems]
aliases: ["Inference optimization", "LLM serving", "KV cache"]
catalog_sources: [hf-llm-course]
---

# LLM Inference and Deployment

## Definition

The systems, algorithms, and hardware techniques used to execute trained large language models efficiently for low-latency and high-throughput text generation.

## Context

Serving frontier LLMs splits into compute-bound prompt prefill and memory-bandwidth-bound autoregressive decoding. Key breakthroughs include KV caching, PagedAttention (vLLM), continuous batching, [[omn/quantization|quantization]], [[omn/efficient-attention|FlashAttention]], grouped-query attention (GQA), and speculative decoding.

## Key ideas

- KV caching avoids recomputing past keys/values at each decode step at the cost of linear memory growth with context length.
- Continuous (iteration-level) batching and PagedAttention eliminate GPU memory fragmentation.
- Speculative decoding uses a small draft model verified in parallel by the target model for lossless speedups.

## Reference wiki sources

- **[[d:source/omn-hf-llm-course|Hugging Face LLM & NLP Course]]**: [Inference with LLMs](https://huggingface.co/learn/llm-course/chapter1/8)

## Open questions

- How will test-time scaling (long reasoning chains) shift the bottleneck balance between prefill, decode, and KV-cache capacity?

## Connections

- [[omn/quantization]]
- [[omn/efficient-attention]]
- [[omn/text-generation]]
- [[omn/large-language-models]]
- [[omn/forward-propagation]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
