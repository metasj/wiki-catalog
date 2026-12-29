---
title: "Autoencoders"
type: concept
group: "Architectures"
origin: catalog-expansion
tags: [architecture, representation, unsupervised]
aliases: ["AE", "Variational autoencoder", "VAE", "Denoising autoencoder"]
catalog_sources: [pathmind-ai-wiki]
---

# Autoencoders

## Definition

Neural networks trained to compress an input into a bottleneck latent representation (encoder) and reconstruct the original input from that code (decoder).

## Context

Autoencoders evolved from nonlinear [[omn/dimensionality-reduction|dimensionality reduction]] into denoising autoencoders, probabilistic Variational Autoencoders (VAEs, Kingma & Welling 2013), VQ-VAEs for discrete audio/image tokenization, and Sparse Autoencoders (SAEs) for [[omn/mechanistic-interpretability|mechanistic interpretability]].

## Key ideas

- Bottleneck constraints (low dimension, noise, KL prior, or sparsity) prevent trivial identity copying.
- VAEs enable smooth latent-space sampling and underpin modern latent diffusion models.
- Overcomplete [[omn/sparse-coding|sparse autoencoders]] disentangle superposed features inside LLMs.

## Reference wiki sources

- **[[d:source/omn-pathmind-ai-wiki|Pathmind Artificial Intelligence Wiki]]**: [Deep Autoencoder](https://wiki.pathmind.com/deep-autoencoder)

## Open questions

- How can discrete or continuous autoencoders best compress high-bandwidth video and audio into tokens for multimodal LLMs?

## Connections

- [[omn/unsupervised-learning]]
- [[omn/dimensionality-reduction]]
- [[omn/sparse-coding]]
- [[omn/generative-adversarial-networks]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
