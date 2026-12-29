---
title: "Byte-Pair Encoding"
type: concept
group: "Representations"
origin: catalog-expansion
tags: [representation, tokenization]
aliases: ["BPE", "Byte-level BPE"]
catalog_sources: [hf-llm-course]
---

# Byte-Pair Encoding

## Definition

A deterministic subword tokenization algorithm that iteratively merges the most frequent adjacent pairs of symbols or bytes in a training corpus up to a fixed vocabulary size.

## Context

Adapted from data compression to neural machine translation by Sennrich et al. (2015) and extended to byte-level BPE in GPT-2, BPE is the dominant tokenizer in modern [[omn/large-language-models|LLMs]] because it eliminates out-of-vocabulary words while compressing frequent morphemes and words into single tokens.

## Key ideas

- Byte-level BPE guarantees zero unknown (`<unk>`) tokens for any valid UTF-8 string.
- Vocabulary size trades off sequence compression length against embedding-table parameter cost.
- Tokenization boundaries can create quirks in arithmetic, spelling, and non-English fertility.

## Reference wiki sources

- **[[d:source/omn-hf-llm-course|Hugging Face LLM & NLP Course]]**: [Byte-Pair Encoding tokenization](https://huggingface.co/learn/llm-course/chapter6/5)

## Open questions

- Will byte-level or dynamic patch-based architectures eventually replace static BPE vocabularies?

## Connections

- [[omn/tokenization]]
- [[omn/wordpiece-tokenization]]
- [[omn/large-language-models]]
- [[omn/multilingual-models]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
