---
id: nx4gprqcnwvgc
type: concept
created: 2026-07-04
updated: 2026-12-25
sources: ["sources/bert-pretraining", "sources/t5", "sources/chinchilla", "sources/distilbert", "sources/xlm-r", "sources/wav2vec-2"]
tags: [training]
derived_from: concepts/pretraining
origin: base-concepts
catalog_sources: [d2l]
---
# Pretraining

![BERT uses only the encoder, so each word can attend to words on both sides.](https://commons.wikimedia.org/wiki/Special:FilePath/BERT_encoder-only_attention.svg?width=500)

*BERT uses only the encoder, so each word can attend to words on both sides. [[bert-encoder-only.png|About this image]].*

## Definition

Unsupervised training on large text corpora before task-specific fine-tuning.

## Context

Labeled text is scarce and plain text is plentiful. Pretrained [[omn/word-embeddings|word embeddings]] came first, then [[omn/contextual-embeddings|contextual embeddings]], and then whole models whose weights are reused through [[omn/transfer-learning|transfer learning]].

## Canonical paper

[[sources/bert-pretraining|BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding]] (Devlin et al., 2018). It pretrained a bidirectional [[omn/transformer|Transformer]] by hiding words and predicting them, then fine-tuned it for each task.

## Open questions

- How much of what a model can do comes from its training text, and how much from its architecture?

## Perspectives from cataloged wikis

- **[[d:source/omn-d2l|Dive into Deep Learning (D2L.ai)]]** — [Natural Language Processing: Pretraining](https://d2l.ai/chapter_natural-language-processing-pretraining/index.html): Connects static skip-gram/CBOW and GloVe pretraining directly to contextual BERT masked-LM and next-sentence pretraining pipelines.

## Connections

- [[omn/transformer]]
- [[omn/transfer-learning]]
- [[omn/contextual-embeddings]]
- [[omn/language-modeling]]
- [[omn/scaling-laws]]
- [[omn/training-data]]
- [[omn/word-embeddings]]
- [[omn/parameter-efficient-tuning]]
- [[omn/knowledge-distillation]]
- [[omn/question-answering]]
- [[omn/evaluation-benchmarks]]
- [[omn/multilingual-models]]
- [[omn/speech-recognition]]
- [[omn/multimodal-models]]
- [[sources/bert-pretraining]]
- [[sources/t5]]
- [[sources/chinchilla]]
- [[sources/distilbert]]
- [[sources/xlm-r]]
- [[sources/wav2vec-2]]
- [[List of NLP research areas]]
