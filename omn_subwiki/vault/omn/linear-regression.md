---
title: "Linear Regression"
type: concept
group: "Foundations and Theory"
origin: catalog-expansion
tags: [foundations, supervised]
aliases: ["Ordinary least squares", "OLS"]
catalog_sources: [ml-glossary]
---

# Linear Regression

## Definition

A statistical and machine learning model that predicts a continuous target as a weighted linear combination of input features plus a bias term.

## Context

Linear regression is the canonical starting point for [[omn/supervised-learning|supervised learning]], convex optimization, and [[omn/regularization|regularization]] (Ridge and Lasso). It also reappears inside deep learning interpretability as linear probes and in [[omn/direct-logit-attribution|linear attribution]] of Transformer residual streams.

## Key ideas

- Minimizes squared error, admitting both closed-form normal equations and iterative [[omn/gradient-descent|gradient descent]].
- Assumes additive linear effects, making coefficients directly interpretable.
- Serves as a fast baseline and theoretical testbed for generalization and double descent.

## Reference wiki sources

- **[[d:source/omn-ml-glossary|ML Glossary (ml-cheatsheet)]]**: [Linear Regression](https://ml-cheatsheet.readthedocs.io/en/latest/linear_regression.html)

## Open questions

- How accurately do linear probes capture nonlinearly encoded concepts inside deep language models?

## Connections

- [[omn/logistic-regression]]
- [[omn/supervised-learning]]
- [[omn/regularization]]
- [[omn/gradient-descent]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
