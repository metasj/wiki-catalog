---
title: "t-Distributed Stochastic Neighbor Embedding (t-SNE)"
type: concept
group: "Representations"
origin: literature-2000-2026
year: 2008
tags: [representation, visualization, unsupervised]
primary_source: "https://www.jmlr.org/papers/v9/vandermaaten08a.html"
---

# t-Distributed Stochastic Neighbor Embedding (t-SNE)

*Added from the 2008 literature gap brainstorm ([[omn/literature-2000-2026]]).*

## Definition

A nonlinear dimensionality reduction technique that minimizes KL divergence between pairwise Gaussian neighborhood probabilities in high dimensions and heavy-tailed Student-t probabilities in 2D/3D.

## Historical significance

Became the standard visualization method for inspecting learned neural representations, word embeddings, and feature clusters.

## Primary literature

- [van der Maaten & Hinton (2008), Visualizing Data using t-SNE, JMLR 9:2579–2605](https://www.jmlr.org/papers/v9/vandermaaten08a.html)

## Open questions

- How can low-dimensional visualizations avoid misleading viewers about global distances and density in high-dimensional LLM embeddings?

## Connections

- [[omn/dimensionality-reduction]]
- [[omn/word-embeddings]]
- [[omn/unsupervised-learning]]
- [[omn/literature-2000-2026|Literature Brainstorm (2000–2026)]]
- [[omn/union-index|Union Index]]
- [[omn/Contents]]
