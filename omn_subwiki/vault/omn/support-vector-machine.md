---
title: "Support Vector Machines"
type: concept
group: "Foundations and Theory"
origin: catalog-expansion
tags: [foundations, classification]
aliases: ["SVM", "Support-vector network", "Max-margin classifier"]
catalog_sources: [wikipedia-ai]
---

# Support Vector Machines

## Definition

A supervised classification and regression algorithm that finds the maximum-margin hyperplane separating classes, optionally in a kernel-induced feature space.

## Context

Before deep neural representations dominated NLP in the mid-2010s, linear and kernel SVMs over [[omn/bag-of-words-tf-idf|TF-IDF]] and n-gram features were state of the art for text categorization, [[omn/sentiment-analysis|sentiment analysis]], and chunking.

## Key ideas

- Maximizing geometric margin yields strong generalization bounds tied to the support vectors near the decision boundary.
- The kernel trick implicitly computes inner products in high- or infinite-dimensional feature spaces.
- Convex quadratic programming guarantees a global optimum without local minima.

## Reference wiki sources

- **[[d:source/omn-wikipedia-ai|Wikipedia: AI, ML & NLP Glossaries and Outlines]]**: [Support vector machine](https://en.wikipedia.org/wiki/Support_vector_machine)

## Open questions

- How do implicit max-margin biases of gradient descent in overparameterized neural networks relate to classical SVM theory?

## Connections

- [[omn/supervised-learning]]
- [[omn/classification-algorithms]]
- [[omn/logistic-regression]]
- [[omn/bag-of-words-tf-idf]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
