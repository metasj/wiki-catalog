---
title: "Decision Trees"
type: concept
group: "Foundations and Theory"
origin: catalog-expansion
tags: [foundations, supervised, interpretability]
aliases: ["CART", "Random forests", "Gradient boosted trees"]
catalog_sources: [pathmind-ai-wiki]
---

# Decision Trees

## Definition

Non-parametric supervised models that recursively partition feature space via axis-aligned conditional splits into leaf predictions.

## Context

Single decision trees (ID3, C4.5, CART) are transparent and interpretable but prone to [[omn/overfitting|overfitting]]. Ensembles of trees—Random Forests and Gradient Boosted Decision Trees (XGBoost, LightGBM, CatBoost)—remain dominant on structured tabular datasets where deep networks offer less advantage.

## Key ideas

- Greedy splitting maximizes information gain (entropy reduction) or Gini impurity reduction.
- Bagging (Random Forests) reduces variance; boosting sequentially corrects residual errors.
- Provides strong baselines and feature-importance diagnostics for tabular ML.

## Reference wiki sources

- **[[d:source/omn-pathmind-ai-wiki|Pathmind Artificial Intelligence Wiki]]**: [Decision Tree](https://wiki.pathmind.com/decision-tree)

## Open questions

- Will tabular foundation models (such as TabPFN) overtake gradient-boosted decision trees across broad real-world tabular tasks?

## Connections

- [[omn/supervised-learning]]
- [[omn/classification-algorithms]]
- [[omn/overfitting]]
- [[omn/interpretability]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
