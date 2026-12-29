---
title: "WordPiece Tokenization"
type: concept
group: "Representations"
origin: catalog-expansion
tags: [representation, tokenization]
aliases: ["WordPiece"]
catalog_sources: [hf-llm-course]
---

# WordPiece Tokenization

## Definition

A subword tokenization algorithm that greedily merges symbol pairs maximizing language-model likelihood on the training corpus rather than raw pair frequency.

## Context

Developed at Google for Japanese/Korean voice search and adopted by BERT, DistilBERT, and Electra, WordPiece marks continuation subwords (e.g., `##ing`) and encodes unseen words via greedy longest-match-first segmentation.

## Key ideas

- Scores candidate merges by `freq(ab) / (freq(a) * freq(b))` rather than raw co-occurrence count.
- Closely related to [[omn/byte-pair-encoding|BPE]] and Unigram LM tokenization (SentencePiece).
- Inference only stores the final vocabulary list, not the ordered merge rules.

## Reference wiki sources

- **[[d:source/omn-hf-llm-course|Hugging Face LLM & NLP Course]]**: [WordPiece tokenization](https://huggingface.co/learn/llm-course/chapter6/6)

## Open questions

- How much do subword objective differences (BPE vs. WordPiece vs. Unigram) matter once vocabularies exceed 100k tokens?

## Connections

- [[omn/tokenization]]
- [[omn/byte-pair-encoding]]
- [[omn/masked-language-modeling]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
