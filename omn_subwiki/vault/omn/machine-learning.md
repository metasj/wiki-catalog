---
title: "Machine Learning"
type: concept
group: "Foundations and Theory"
origin: catalog-expansion
tags: [foundations, ml]
aliases: ["ML", "Statistical learning"]
catalog_sources: [wikipedia-ai]
---

# Machine Learning

## Definition

The study of algorithms that improve their performance on a task by extracting statistical patterns from data rather than following hand-coded rules.

## Context

Machine learning provides the mathematical and empirical foundation beneath modern [[omn/natural-language-processing|natural language processing]] and [[omn/large-language-models|large language models]]. Classical paradigms divide into [[omn/supervised-learning|supervised learning]], [[omn/unsupervised-learning|unsupervised learning]], and [[omn/reinforcement-learning|reinforcement learning]], with [[omn/self-supervised-learning|self-supervised learning]] driving modern foundation-model [[omn/pretraining|pretraining]].

## Key ideas

- Empirical risk minimization fits model parameters by minimizing a [[omn/loss-functions|loss function]] over training data.
- Generalization to unseen distributions requires controlling [[omn/overfitting|overfitting]] via [[omn/regularization|regularization]], data scale, and inductive bias.
- Optimization methods such as [[omn/gradient-descent|gradient descent]] and [[omn/optimizers|adaptive optimizers]] navigate high-dimensional parameter spaces.

## Reference wiki sources

- **[[d:source/omn-wikipedia-ai|Wikipedia: AI, ML & NLP Glossaries and Outlines]]**: [Machine learning](https://en.wikipedia.org/wiki/Machine_learning)

## Open questions

- Why do heavily overparameterized neural networks generalize well despite having enough capacity to memorize random labels?

## Connections

- [[omn/deep-learning]]
- [[omn/supervised-learning]]
- [[omn/unsupervised-learning]]
- [[omn/reinforcement-learning]]
- [[omn/overfitting]]
- [[omn/regularization]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
