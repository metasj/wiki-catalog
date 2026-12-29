---
title: "Generative Adversarial Networks"
type: concept
group: "Architectures"
origin: catalog-expansion
tags: [architecture, generative]
aliases: ["GAN", "Adversarial training"]
catalog_sources: [pathmind-ai-wiki]
---

# Generative Adversarial Networks

## Definition

A generative modeling framework pitting a generator network that synthesizes samples against a discriminator network trained to distinguish generated samples from real data.

## Context

Introduced by Goodfellow et al. (2014), GANs revolutionized photorealistic image synthesis (DCGAN, StyleGAN) and domain translation before diffusion models overtook them in training stability and diversity. GANs remain influential in fast audio vocoders, distillation, and adversarial distribution matching.

## Key ideas

- Formulated as a two-player minimax game whose equilibrium matches the data distribution.
- Notorious for training instabilities such as mode collapse and non-convergence.
- Harder to apply directly to discrete text tokens due to non-differentiable sampling.

## Reference wiki sources

- **[[d:source/omn-pathmind-ai-wiki|Pathmind Artificial Intelligence Wiki]]**: [Generative Adversarial Network GAN](https://wiki.pathmind.com/generative-adversarial-network-gan)

## Open questions

- Where do adversarial discriminator objectives still improve sharpness and step-efficiency in distilled diffusion or speech models?

## Connections

- [[omn/autoencoders]]
- [[omn/deep-learning]]
- [[omn/unsupervised-learning]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
