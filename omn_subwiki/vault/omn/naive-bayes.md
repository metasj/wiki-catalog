---
title: "Naive Bayes Classification"
type: concept
group: "Foundations and Theory"
origin: catalog-expansion
tags: [foundations, classification, probabilistic]
aliases: ["Naive Bayes", "Multinomial Naive Bayes"]
catalog_sources: [jurafsky-martin-slp3]
---

# Naive Bayes Classification

## Definition

A family of generative probabilistic classifiers applying Bayes' theorem under the simplifying assumption that input features are conditionally independent given the class label.

## Context

Despite its strong independence assumption, Multinomial Naive Bayes over [[omn/bag-of-words-tf-idf|bag-of-words]] counts proved remarkably effective and fast for spam detection, document categorization, and [[omn/sentiment-analysis|sentiment analysis]], serving as a canonical baseline against [[omn/logistic-regression|logistic regression]].

## Key ideas

- Estimates class priors and per-feature likelihoods in a single linear pass over training data.
- Additive (Laplace) smoothing prevents zero probabilities for unseen words.
- Excels in very low-data or ultra-low-latency settings, though predicted probabilities are often poorly calibrated.

## Reference wiki sources

- **[[d:source/omn-jurafsky-martin-slp3|Speech and Language Processing, 3rd ed. (Jurafsky & Martin)]]**: [Naive Bayes Classification](https://web.stanford.edu/~jurafsky/slp3/B.pdf)

## Open questions

- In what high-throughput filtering workloads do classical Naive Bayes or linear n-gram models still offer the best accuracy-per-watt?

## Connections

- [[omn/logistic-regression]]
- [[omn/classification-algorithms]]
- [[omn/bag-of-words-tf-idf]]
- [[omn/sentiment-analysis]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
