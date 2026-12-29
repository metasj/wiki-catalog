---
title: "Gradient Descent"
type: concept
group: "Training and Optimization"
origin: catalog-expansion
tags: [training, optimization]
aliases: ["SGD", "Stochastic gradient descent", "Mini-batch gradient descent"]
catalog_sources: [google-ml-glossary, ml-glossary]
---

# Gradient Descent

## Definition

An iterative first-order optimization algorithm that updates model parameters in the opposite direction of the loss function's gradient.

## Context

From full-batch updates to mini-batch stochastic gradient descent (SGD), gradient descent paired with [[omn/backpropagation|backpropagation]] is the universal training workhorse of deep learning. Practical LLM training builds on SGD with momentum, adaptive per-parameter scaling ([[omn/optimizers|AdamW]]), learning-rate warmup, and cosine decay.

## Key ideas

- Step size (learning rate) and batch size jointly govern convergence speed, stability, and generalization.
- Mini-batch stochastic gradients reduce per-step compute while injecting noise that helps escape sharp minima.
- Gradient clipping prevents exploding updates in deep sequence models.

## Reference wiki sources

- **[[d:source/omn-google-ml-glossary|Google Machine Learning & Generative AI Glossary]]**: [gradient descent](https://developers.google.com/machine-learning/glossary#gradient-descent)
- **[[d:source/omn-ml-glossary|ML Glossary (ml-cheatsheet)]]**: [Gradient Descent](https://ml-cheatsheet.readthedocs.io/en/latest/gradient_descent.html) — Provides step-by-step derivative intuition and pseudocode comparing batch, stochastic, and mini-batch gradient descent.

## Open questions

- Will second-order or matrix-orthogonalized optimizers (such as Muon/Shampoo) displace AdamW across frontier LLM pretraining?

## Connections

- [[omn/backpropagation]]
- [[omn/optimizers]]
- [[omn/loss-functions]]
- [[omn/regularization]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
