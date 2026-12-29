---
id: nbn9zt1q6r9j6
type: concept
created: 2026-07-04
updated: 2026-12-25
sources: ["sources/attention-is-all-you-need", "sources/roformer", "sources/longformer", "sources/flashattention", "sources/what-does-bert-look-at"]
tags: [mechanism]
---

# Self-Attention

![The multi-head attention module of a Transformer.](https://commons.wikimedia.org/wiki/Special:FilePath/Transformer_architecture_-_Multiheaded_Attention_module.png?width=500)

*The multi-head attention module of a Transformer. [[multi-head-attention.png|About this image]].*

## Definition

Attention mechanism where each position attends to all positions in the same sequence, enabling parallel computation.

## Context

Earlier [[concepts/attention|attention]] linked two sequences, such as a sentence and its translation. Self-attention links a sequence to itself. On its own it ignores word order, so models add a [[concepts/positional-encoding|positional encoding]].

## Canonical paper

[[sources/attention-is-all-you-need|Attention Is All You Need]] (Vaswani et al., 2017). It built a whole model from self-attention, using several attention heads side by side.

## Open questions

- What do separate attention heads learn, and how many of them does a model need?

## Connections

- [[concepts/transformer]]
- [[concepts/attention]]
- [[concepts/positional-encoding]]
- [[concepts/efficient-attention]]
- [[concepts/interpretability]]
- [[sources/attention-is-all-you-need]]
- [[sources/roformer]]
- [[sources/longformer]]
- [[sources/flashattention]]
- [[sources/what-does-bert-look-at]]
- [[List of NLP research areas]]
