---
title: "Vision Transformer (ViT)"
type: concept
group: "Tasks and Modalities"
origin: literature-2000-2026
year: 2020
tags: [architecture, vision, multimodal]
primary_source: "https://arxiv.org/abs/2010.11929"
---

# Vision Transformer (ViT)

*Added from the 2020 literature gap brainstorm ([[omn/literature-2000-2026]]).*

## Definition

Applying a standard Transformer encoder directly to sequences of flattened image patches with minimal vision-specific inductive bias.

## Historical significance

Unified vision and language under one shared Transformer architecture, making modern native multimodal LLMs straightforward to train.

## Primary literature

- [Dosovitskiy et al. (2020/2021), An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale, ICLR 2021 (arXiv:2010.11929)](https://arxiv.org/abs/2010.11929)

## Open questions

- Will native dynamic-resolution patch tokenization completely replace fixed-grid ViT image encoders in multimodal models?

## Connections

- [[omn/transformer]]
- [[omn/multimodal-models]]
- [[omn/convolutional-neural-networks]]
- [[omn/literature-2000-2026|Literature Brainstorm (2000–2026)]]
- [[omn/union-index|Union Index]]
- [[omn/Contents]]
