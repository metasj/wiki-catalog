---
title: "Meta-Learning"
type: concept
group: "Training and Optimization"
origin: catalog-expansion
tags: [training, generalization]
aliases: ["Learning to learn", "Meta-learning"]
catalog_sources: [scholarpedia-ml]
---

# Meta-Learning

## Definition

Training models across a distribution of tasks so they acquire an inductive bias or learning procedure that adapts rapidly to new tasks with few examples.

## Context

Meta-learning approaches include optimization-based methods (MAML), metric-based methods (Prototypical Networks), and black-box sequence models. Large language models exhibit emergent [[omn/in-context-learning|in-context learning]], which many researchers interpret as implicit meta-learning induced by diverse pretraining corpora.

## Key ideas

- Separates an inner loop (fast task adaptation) from an outer loop (optimizing adaptability across tasks).
- Targets few-shot generalization and rapid adaptation under distribution shift.
- Provides a theoretical lens for understanding in-context learning in Transformers.

## Reference wiki sources

- **[[d:source/omn-scholarpedia-ml|Scholarpedia: Computational Intelligence & Machine Learning]]**: [Metalearning](http://www.scholarpedia.org/article/Metalearning)

## Open questions

- Does Transformer in-context learning implement explicit gradient-descent-like inner loops, Bayesian inference, or task-selection lookup?

## Connections

- [[omn/in-context-learning]]
- [[omn/transfer-learning]]
- [[omn/fine-tuning]]
- [[omn/induction-heads]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
