---
title: "Regularization"
type: concept
group: "Training and Optimization"
origin: catalog-expansion
tags: [training, optimization]
aliases: ["Weight decay", "L1 regularization", "L2 regularization"]
catalog_sources: [google-ml-glossary, ml-glossary]
---

# Regularization

## Definition

Techniques that constrain model complexity or training dynamics to prevent overfitting and improve out-of-sample generalization.

## Context

Explicit penalties like L1 (Lasso) and L2 (Ridge / weight decay) add norm terms to the [[omn/loss-functions|loss function]]. Deep learning adds stochastic regularizers such as [[omn/dropout|dropout]], label smoothing, data augmentation, and implicit regularization from [[omn/gradient-descent|SGD]] and [[omn/optimizers|AdamW]].

## Key ideas

- L1 penalties encourage sparse weights; L2 / decoupled weight decay shrinks parameter magnitudes smoothly.
- Implicit regularization from optimization noise and architecture often dominates explicit penalties in large models.
- Strong weight decay is a key driver of delayed generalization phenomena like [[omn/grokking|grokking]].

## Reference wiki sources

- **[[d:source/omn-google-ml-glossary|Google Machine Learning & Generative AI Glossary]]**: [regularization](https://developers.google.com/machine-learning/glossary#regularization)
- **[[d:source/omn-ml-glossary|ML Glossary (ml-cheatsheet)]]**: [Regularization](https://ml-cheatsheet.readthedocs.io/en/latest/regularization.html) — Contrasts L1 (Lasso) sparsity-inducing penalties and L2 (Ridge) weight decay with geometric intuition and code.

## Open questions

- In single-epoch web-scale LLM pretraining, what role does weight decay actually play beyond preventing overfitting?

## Connections

- [[omn/overfitting]]
- [[omn/dropout]]
- [[omn/optimizers]]
- [[omn/grokking]]
- [[omn/loss-functions]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
