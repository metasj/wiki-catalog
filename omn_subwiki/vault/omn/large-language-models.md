---
title: "Large Language Models"
type: concept
group: "Foundations and Theory"
origin: catalog-expansion
tags: [architecture, pretraining, llm]
aliases: ["LLM", "Foundation language model"]
catalog_sources: [hf-llm-course]
---

# Large Language Models

## Definition

Billion-to-trillion-parameter neural language models—predominantly Transformer-based—pretrained on vast text and code corpora and adapted via post-training for general-purpose language understanding, generation, and reasoning.

## Context

Descending from GPT, BERT, and T5, LLMs unify dozens of previously separate NLP tasks under a single general interface via [[omn/in-context-learning|in-context learning]], [[omn/instruction-tuning|instruction tuning]], and [[omn/post-training|RL post-training]]. They form the core substrate for [[omn/language-agents|language agents]], coding assistants, and [[omn/multimodal-models|multimodal systems]].

## Key ideas

- Follow a multi-stage lifecycle: web-scale [[omn/pretraining|pretraining]], supervised [[omn/fine-tuning|fine-tuning]], and preference/reasoning RL.
- Capabilities scale predictably with compute, parameters, and data ([[omn/scaling-laws|scaling laws]]) as well as test-time compute.
- Key challenges include [[omn/hallucination|hallucination]], [[omn/ai-alignment|alignment]], context-window reliability, and inference cost.

## Reference wiki sources

- **[[d:source/omn-hf-llm-course|Hugging Face LLM & NLP Course]]**: [Natural Language Processing and Large Language Models](https://huggingface.co/learn/llm-course/chapter1/2)

## Open questions

- Are next-token autoregressive LLMs sufficient to reach robust causal reasoning and planning, or are fundamentally new world-model architectures needed?

## Connections

- [[omn/transformer]]
- [[omn/pretraining]]
- [[omn/post-training]]
- [[omn/scaling-laws]]
- [[omn/in-context-learning]]
- [[omn/llm-inference]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
