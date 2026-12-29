---
title: "Logistic Regression"
type: concept
group: "Foundations and Theory"
origin: catalog-expansion
tags: [foundations, classification]
aliases: ["MaxEnt classifier", "Multinomial logistic regression", "Softmax regression"]
catalog_sources: [ml-glossary]
---

# Logistic Regression

## Definition

A discriminative linear classification model that applies the logistic (sigmoid) or softmax function to linear feature scores to estimate class probabilities.

## Context

Known in statistical NLP as the Maximum Entropy (MaxEnt) classifier, logistic regression trained with [[omn/cross-entropy|cross-entropy loss]] was a mainstay for [[omn/sentiment-analysis|sentiment classification]] and text categorization. Every modern language model's unembedding head is effectively a massive multinomial logistic regression over the vocabulary.

## Key ideas

- Produces calibrated probability estimates via sigmoid (binary) or softmax (multiclass) links.
- Convex objective ensures a unique global optimum under L2 regularization.
- Generalizes to structured sequences as [[omn/conditional-random-fields|Conditional Random Fields]].

## Reference wiki sources

- **[[d:source/omn-ml-glossary|ML Glossary (ml-cheatsheet)]]**: [Logistic Regression](https://ml-cheatsheet.readthedocs.io/en/latest/classification_algos.html)

## Open questions

- How well calibrated are the final softmax probabilities of post-trained LLMs compared to classical logistic regression?

## Connections

- [[omn/linear-regression]]
- [[omn/classification-algorithms]]
- [[omn/cross-entropy]]
- [[omn/naive-bayes]]
- [[omn/conditional-random-fields]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
