---
title: "Variational Autoencoders (VAE) & Reparameterization Trick"
type: concept
group: "Architectures"
origin: literature-2000-2026
year: 2013
tags: [architecture, generative, probabilistic]
primary_source: "https://arxiv.org/abs/1312.6114"
---

# Variational Autoencoders (VAE) & Reparameterization Trick

*Added from the 2013 literature gap brainstorm ([[omn/literature-2000-2026]]).*

## Definition

A deep latent-variable generative model trained by maximizing the Evidence Lower Bound (ELBO) using amortized variational inference and the reparameterization trick for low-variance gradients.

## Historical significance

Unified deep neural networks with Bayesian variational inference; VAE latent spaces remain central to latent diffusion models and continuous-latent generative modeling.

## Primary literature

- [Kingma & Welling (2013/2014), Auto-Encoding Variational Bayes, ICLR 2014 (arXiv:1312.6114)](https://arxiv.org/abs/1312.6114)

## Open questions

- Can continuous VAE or VQ-VAE bottlenecks unlock faster, higher-level semantic planning in language models?

## Connections

- [[omn/autoencoders]]
- [[omn/unsupervised-learning]]
- [[omn/loss-functions]]
- [[omn/literature-2000-2026|Literature Brainstorm (2000–2026)]]
- [[omn/union-index|Union Index]]
- [[omn/Contents]]
