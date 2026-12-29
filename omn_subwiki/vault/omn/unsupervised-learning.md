---
title: "Unsupervised Learning"
type: concept
group: "Training and Optimization"
origin: catalog-expansion
tags: [training, foundations]
aliases: ["Unsupervised ML"]
catalog_sources: [wikipedia-ai]
---

# Unsupervised Learning

## Definition

Discovering latent structure, probability distributions, clusters, or low-dimensional representations from unlabeled data.

## Context

Classical unsupervised methods include clustering, [[omn/dimensionality-reduction|dimensionality reduction]] (PCA, t-SNE), density estimation, [[omn/boltzmann-machine|Boltzmann machines]], and [[omn/autoencoders|autoencoders]]. Modern language models largely reframe unsupervised learning on raw text as [[omn/self-supervised-learning|self-supervised]] next-token or masked-token prediction.

## Key ideas

- Eliminates the bottleneck of human annotation, unlocking web-scale [[omn/training-data|training corpora]].
- Includes latent-variable generative models, clustering, and manifold learning.
- Evaluation is harder than in supervised settings because ground-truth labels are absent.

## Reference wiki sources

- **[[d:source/omn-wikipedia-ai|Wikipedia: AI, ML & NLP Glossaries and Outlines]]**: [Unsupervised learning](https://en.wikipedia.org/wiki/Unsupervised_learning)

## Open questions

- What unsupervised objectives best induce causally disentangled, reusable world representations?

## Connections

- [[omn/machine-learning]]
- [[omn/self-supervised-learning]]
- [[omn/autoencoders]]
- [[omn/dimensionality-reduction]]
- [[omn/sparse-coding]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
