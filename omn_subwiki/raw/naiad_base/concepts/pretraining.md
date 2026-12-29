---
id: nx4gprqcnwvgc
type: concept
created: 2026-07-04
updated: 2026-12-25
sources: ["sources/bert-pretraining", "sources/t5", "sources/chinchilla", "sources/distilbert", "sources/xlm-r", "sources/wav2vec-2"]
tags: [training]
---

# Pretraining

![BERT uses only the encoder, so each word can attend to words on both sides.](https://commons.wikimedia.org/wiki/Special:FilePath/BERT_encoder-only_attention.svg?width=500)

*BERT uses only the encoder, so each word can attend to words on both sides. [[bert-encoder-only.png|About this image]].*

## Definition

Unsupervised training on large text corpora before task-specific fine-tuning.

## Context

Labeled text is scarce and plain text is plentiful. Pretrained [[concepts/word-embeddings|word embeddings]] came first, then [[concepts/contextual-embeddings|contextual embeddings]], and then whole models whose weights are reused through [[concepts/transfer-learning|transfer learning]].

## Canonical paper

[[sources/bert-pretraining|BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding]] (Devlin et al., 2018). It pretrained a bidirectional [[concepts/transformer|Transformer]] by hiding words and predicting them, then fine-tuned it for each task.

## Open questions

- How much of what a model can do comes from its training text, and how much from its architecture?

## Connections

- [[concepts/transformer]]
- [[concepts/transfer-learning]]
- [[concepts/contextual-embeddings]]
- [[concepts/language-modeling]]
- [[concepts/scaling-laws]]
- [[concepts/training-data]]
- [[concepts/word-embeddings]]
- [[concepts/parameter-efficient-tuning]]
- [[concepts/knowledge-distillation]]
- [[concepts/question-answering]]
- [[concepts/evaluation-benchmarks]]
- [[concepts/multilingual-models]]
- [[concepts/speech-recognition]]
- [[concepts/multimodal-models]]
- [[sources/bert-pretraining]]
- [[sources/t5]]
- [[sources/chinchilla]]
- [[sources/distilbert]]
- [[sources/xlm-r]]
- [[sources/wav2vec-2]]
- [[List of NLP research areas]]
