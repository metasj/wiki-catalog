---
id: n73gxgt5813rh
type: concept
created: 2026-12-25
updated: 2026-12-25
sources: ["sources/align-and-translate", "sources/gnmt", "sources/pointer-generator", "sources/biaffine-parser", "sources/attention-is-not-explanation", "sources/attention-is-not-not-explanation"]
tags: [mechanism]
derived_from: concepts/attention
origin: base-concepts
catalog_sources: [d2l]
---
# Attention

![A recurrent encoder and decoder with attention between them, during training.](https://commons.wikimedia.org/wiki/Special:FilePath/Seq2seq_RNN_encoder-decoder_with_attention_mechanism%2C_training.png?width=500)

*A recurrent encoder and decoder with attention between them, during training. [[seq2seq-with-attention.png|About this image]].*

## Definition

Letting a model weigh all parts of its input each time it produces an output.

## Context

The first [[omn/sequence-to-sequence|encoder and decoder]] models stored a whole sentence in one vector and did poorly on long sentences. Attention let the decoder look back at every input word. [[omn/self-attention|Self-attention]] later applied the same idea inside one sequence.

## Canonical paper

[[sources/align-and-translate|Neural Machine Translation by Jointly Learning to Align and Translate]] (Bahdanau et al., 2014). It introduced the soft search over the source sentence that later became known as attention.

## Open questions

- Do attention weights explain what a model does? See [[contradictions]].

## Perspectives from cataloged wikis

- **[[d:source/omn-d2l|Dive into Deep Learning (D2L.ai)]]** — [Attention Mechanisms and Transformers](https://d2l.ai/chapter_attention-mechanisms-and-transformers/index.html): Unifies attention as non-parametric Nadaraya-Watson kernel regression over queries, keys, and values, bridging additive, scaled dot-product, and multi-head attention.

## Connections

- [[omn/self-attention]]
- [[omn/sequence-to-sequence]]
- [[omn/machine-translation]]
- [[omn/transformer]]
- [[omn/interpretability]]
- [[omn/summarization]]
- [[omn/parsing]]
- [[sources/align-and-translate]]
- [[sources/gnmt]]
- [[sources/pointer-generator]]
- [[sources/biaffine-parser]]
- [[sources/attention-is-not-explanation]]
- [[sources/attention-is-not-not-explanation]]
- [[List of NLP research areas]]
