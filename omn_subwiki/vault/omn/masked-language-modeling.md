---
title: "Masked Language Modeling"
type: concept
group: "Training and Optimization"
origin: catalog-expansion
tags: [training, pretraining]
aliases: ["MLM", "Bidirectional pretraining", "Cloze pretraining"]
catalog_sources: [hf-llm-course]
---

# Masked Language Modeling

## Definition

A self-supervised pretraining objective in which a fraction of input tokens are masked or corrupted and a bidirectional encoder learns to predict the missing tokens from both left and right context.

## Context

Popularized by BERT (Devlin et al., 2018) and refined in RoBERTa, DeBERTa, and ModernBERT, MLM produces rich bidirectional [[omn/contextual-embeddings|contextual embeddings]] ideal for classification, [[omn/named-entity-recognition|NER]], and [[omn/dense-retrieval|dense retrieval]], though it is less natural for free-form generation than [[omn/causal-language-modeling|causal LM]].

## Key ideas

- Uses bidirectional [[omn/self-attention|self-attention]], allowing every token to attend to the entire input.
- Only computes loss on masked positions (typically 15–30%), trading training signal density for bidirectional context.
- Remains dominant in compact encoder models for embeddings, rerankers, and fast classifiers.

## Reference wiki sources

- **[[d:source/omn-hf-llm-course|Hugging Face LLM & NLP Course]]**: [Fine-tuning a masked language model](https://huggingface.co/learn/llm-course/chapter7/3)

## Open questions

- Can masked diffusion language models bridge bidirectional MLM representations with competitive open-ended text generation?

## Connections

- [[omn/causal-language-modeling]]
- [[omn/pretraining]]
- [[omn/contextual-embeddings]]
- [[omn/dense-retrieval]]
- [[omn/self-supervised-learning]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
