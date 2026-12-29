---
title: "Gradient Boosting Machines"
type: concept
group: "Foundations and Theory"
origin: literature-2000-2026
year: 2001
tags: [foundations, supervised, optimization]
primary_source: "https://doi.org/10.1214/aos/1013203451"
---

# Gradient Boosting Machines

*Added from the 2001 literature gap brainstorm ([[omn/literature-2000-2026]]).*

## Definition

An ensemble learning framework that builds additive models sequentially by fitting each new weak learner (typically a regression tree) to the negative gradient of a differentiable loss function.

## Historical significance

Friedman unified boosting as functional gradient descent, directly enabling XGBoost, LightGBM, and CatBoost—still the state of the art for structured tabular ML.

## Primary literature

- [Friedman (2001), Greedy Function Approximation: A Gradient Boosting Machine, Annals of Statistics 29(5):1189–1232](https://doi.org/10.1214/aos/1013203451)

## Open questions

- Can differentiable tree ensembles or hybrid neural-GBDT layers combine GBDT tabular accuracy with LLM text features?

## Connections

- [[omn/decision-trees]]
- [[omn/gradient-descent]]
- [[omn/supervised-learning]]
- [[omn/literature-2000-2026|Literature Brainstorm (2000–2026)]]
- [[omn/union-index|Union Index]]
- [[omn/Contents]]
