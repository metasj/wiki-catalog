---
title: "Contrastive Self-Supervised Learning (SimCLR / InfoNCE)"
type: concept
group: "Training and Optimization"
origin: literature-2000-2026
year: 2020
tags: [representation, self-supervised, training]
primary_source: "https://arxiv.org/abs/2002.05709"
---

# Contrastive Self-Supervised Learning (SimCLR / InfoNCE)

*Added from the 2020 literature gap brainstorm ([[omn/literature-2000-2026]]).*

## Definition

Learning invariant embeddings by pulling augmented views (or positive text pairs) together in representation space while pushing unrelated negative samples apart via the InfoNCE loss.

## Historical significance

Transformed unsupervised representation learning across vision, audio, and text—powering CLIP, SimCSE sentence embeddings, and modern dense retrievers.

## Primary literature

- [Chen, Kornblith, Norouzi, & Hinton (2020), A Simple Framework for Contrastive Learning of Visual Representations, ICML 2020 (arXiv:2002.05709)](https://arxiv.org/abs/2002.05709)

## Open questions

- Can non-contrastive joint-embedding predictive architectures (JEPA) avoid the large batch-size and hard-negative bottlenecks of InfoNCE?

## Connections

- [[omn/self-supervised-learning]]
- [[omn/sentence-embeddings]]
- [[omn/dense-retrieval]]
- [[omn/multimodal-models]]
- [[omn/literature-2000-2026|Literature Brainstorm (2000–2026)]]
- [[omn/union-index|Union Index]]
- [[omn/Contents]]
