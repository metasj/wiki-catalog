---
title: "Overfitting and Generalization"
type: concept
group: "Training and Optimization"
origin: catalog-expansion
tags: [training, foundations]
aliases: ["Generalization gap", "Memorization"]
catalog_sources: [google-ml-glossary]
---

# Overfitting and Generalization

## Definition

The phenomenon in which a model fits noise or idiosyncratic details of its training data so closely that its performance degrades on unseen data.

## Context

Classical statistical learning links overfitting to excess capacity relative to sample size (the U-shaped bias-variance curve). Modern deep networks exhibit 'double descent' and [[omn/grokking|grokking]], where models can interpolate training sets yet still generalize well with appropriate [[omn/regularization|regularization]] and data diversity.

## Key ideas

- Diagnosed by a widening gap between training loss and held-out validation loss.
- Mitigated through larger/cleaner [[omn/training-data|training data]], [[omn/regularization|weight decay]], [[omn/dropout|dropout]], early stopping, and data augmentation.
- In LLMs, verbatim memorization of training passages raises privacy, copyright, and benchmark contamination concerns.

## Reference wiki sources

- **[[d:source/omn-google-ml-glossary|Google Machine Learning & Generative AI Glossary]]**: [overfitting](https://developers.google.com/machine-learning/glossary#overfitting)

## Open questions

- How can we reliably separate genuine linguistic generalization from subtle benchmark contamination in web-scale LLMs?

## Connections

- [[omn/regularization]]
- [[omn/dropout]]
- [[omn/grokking]]
- [[omn/machine-learning]]
- [[omn/training-data]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
