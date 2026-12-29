---
title: "Dimensionality Reduction"
type: concept
group: "Representations"
origin: catalog-expansion
tags: [representation, foundations]
aliases: ["Manifold learning", "PCA", "t-SNE", "UMAP"]
catalog_sources: [scholarpedia-ml]
---

# Dimensionality Reduction

## Definition

Transforming high-dimensional data into a lower-dimensional representation while preserving salient geometric, statistical, or semantic structure.

## Context

Linear methods such as Principal Component Analysis (PCA) and SVD, alongside nonlinear manifold methods (t-SNE, UMAP) and neural [[omn/autoencoders|autoencoders]], are widely used to compress features, mitigate the curse of dimensionality, and visualize [[omn/word-embeddings|embedding spaces]].

## Key ideas

- Linear projections preserve global variance or pairwise distances; nonlinear methods emphasize local neighborhood topology.
- Underlying manifold hypotheses motivate compact latent representations in deep learning.
- Low-rank structure also underpins [[omn/parameter-efficient-tuning|LoRA]] and KV-cache compression.

## Reference wiki sources

- **[[d:source/omn-scholarpedia-ml|Scholarpedia: Computational Intelligence & Machine Learning]]**: [Dimensionality reduction](http://www.scholarpedia.org/article/Dimensionality_reduction)

## Open questions

- What intrinsic dimensionality do frontier language model activations occupy across layers and tasks?

## Connections

- [[omn/unsupervised-learning]]
- [[omn/autoencoders]]
- [[omn/word-embeddings]]
- [[omn/sparse-coding]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
