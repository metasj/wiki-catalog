---
title: "Causal Language Modeling"
type: concept
group: "Training and Optimization"
origin: catalog-expansion
tags: [training, pretraining, generation]
aliases: ["CLM", "Autoregressive language modeling", "Next-token prediction"]
catalog_sources: [hf-llm-course]
---

# Causal Language Modeling

## Definition

A self-supervised objective that factorizes sequence probability left-to-right and trains a decoder model to predict each token solely from preceding tokens.

## Context

Used by GPT, LLaMA, Claude, Gemini, and Qwen families, causal language modeling computes a loss at every single token position in parallel via a triangular attention mask. Its simplicity, 100% token utilization, and seamless support for open-ended generation made it the standard objective for frontier [[omn/large-language-models|LLMs]].

## Key ideas

- Applies a causal mask inside [[omn/self-attention|self-attention]] to prevent attending to future tokens.
- Trained with [[omn/cross-entropy|next-token cross-entropy]] and supports autoregressive generation at inference time.
- Enables [[omn/in-context-learning|in-context learning]] and multi-turn conversational conditioning natively.

## Reference wiki sources

- **[[d:source/omn-hf-llm-course|Hugging Face LLM & NLP Course]]**: [Training a causal language model from scratch](https://huggingface.co/learn/llm-course/chapter7/6)

## Open questions

- Does strictly left-to-right next-token prediction suffer from fundamental planning or reversal-curse limitations compared to multi-token or latent-space prediction?

## Connections

- [[omn/language-modeling]]
- [[omn/masked-language-modeling]]
- [[omn/pretraining]]
- [[omn/large-language-models]]
- [[omn/text-generation]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
