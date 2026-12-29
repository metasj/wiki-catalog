---
title: "Classification Algorithms"
type: concept
group: "Foundations and Theory"
origin: catalog-expansion
tags: [foundations, supervised]
aliases: ["Text classification", "Discriminative classification"]
catalog_sources: [ml-glossary]
---

# Classification Algorithms

## Definition

Supervised learning methods that assign input instances to one or more discrete categories.

## Context

Spanning [[omn/logistic-regression|logistic regression]], [[omn/naive-bayes|Naive Bayes]], [[omn/support-vector-machine|SVMs]], [[omn/decision-trees|decision trees]]/gradient boosting, and neural classifiers, classification underpins NLP tasks from spam filtering and [[omn/sentiment-analysis|sentiment analysis]] to toxicity detection and [[omn/natural-language-inference|NLI]].

## Key ideas

- Evaluated using precision, recall, F1, ROC-AUC, and calibration metrics ([[omn/evaluation-metrics|evaluation metrics]]).
- Distinguishes generative classifiers modeling `P(x, y)` from discriminative classifiers modeling `P(y|x)`.
- In the LLM era, many classification tasks are cast as zero-shot prompting or lightweight fine-tuned heads.

## Reference wiki sources

- **[[d:source/omn-ml-glossary|ML Glossary (ml-cheatsheet)]]**: [Classification Algorithms](https://ml-cheatsheet.readthedocs.io/en/latest/classification_algos.html)

## Open questions

- When do small task-specific classifiers beat frontier LLMs on cost, latency, calibration, and robustness?

## Connections

- [[omn/supervised-learning]]
- [[omn/logistic-regression]]
- [[omn/naive-bayes]]
- [[omn/support-vector-machine]]
- [[omn/decision-trees]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
