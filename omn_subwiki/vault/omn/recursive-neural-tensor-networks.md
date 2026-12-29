---
title: "Recursive Neural Networks for Compositional Semantics"
type: concept
group: "Architectures"
origin: literature-2000-2026
year: 2011
tags: [architecture, nlp, semantics]
primary_source: "https://icml.cc/2011/papers/125_icmlpaper.pdf"
---

# Recursive Neural Networks for Compositional Semantics

*Added from the 2011 literature gap brainstorm ([[omn/literature-2000-2026]]).*

## Definition

Tree-structured neural networks that recursively compose phrase vectors bottom-up along a syntactic parse tree using shared composition weights.

## Historical significance

Explored explicit syntactic compositionality in neural NLP (later yielding Tree-LSTMs and the Stanford Sentiment Treebank) before attention showed soft latent composition could scale without gold trees.

## Primary literature

- [Socher, Lin, Ng, & Manning (2011), Parsing Natural Scenes and Natural Language with Recursive Neural Networks, ICML 2011](https://icml.cc/2011/papers/125_icmlpaper.pdf)

## Open questions

- Do flat Transformers ever truly match tree-structured inductive biases on deep recursive out-of-distribution generalization?

## Connections

- [[omn/constituency-parsing]]
- [[omn/sentiment-analysis]]
- [[omn/recurrent-neural-networks]]
- [[omn/literature-2000-2026|Literature Brainstorm (2000–2026)]]
- [[omn/union-index|Union Index]]
- [[omn/Contents]]
