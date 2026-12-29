---
title: "Supervised Learning"
type: concept
group: "Training and Optimization"
origin: catalog-expansion
tags: [training, foundations]
aliases: ["Supervised ML"]
catalog_sources: [wikipedia-ai]
---

# Supervised Learning

## Definition

Learning a mapping from inputs to target outputs using paired labeled training examples.

## Context

Supervised learning encompasses regression ([[omn/linear-regression|linear regression]]) and classification ([[omn/logistic-regression|logistic regression]], [[omn/support-vector-machine|SVMs]], [[omn/decision-trees|decision trees]], neural classifiers). In modern LLM workflows, supervised fine-tuning (SFT) remains a core stage of [[omn/post-training|post-training]] after unsupervised [[omn/pretraining|pretraining]].

## Key ideas

- Requires labeled input-output pairs `(x, y)` and a task-appropriate [[omn/loss-functions|loss function]].
- Performance is governed by the bias-variance trade-off, label quality, and distribution shift.
- Often paired with [[omn/transfer-learning|transfer learning]] to reduce labeled data requirements.

## Reference wiki sources

- **[[d:source/omn-wikipedia-ai|Wikipedia: AI, ML & NLP Glossaries and Outlines]]**: [Supervised learning](https://en.wikipedia.org/wiki/Supervised_learning)

## Open questions

- How can supervised fine-tuning preserve broad pretrained capabilities without causing catastrophic forgetting or over-refusal?

## Connections

- [[omn/machine-learning]]
- [[omn/unsupervised-learning]]
- [[omn/self-supervised-learning]]
- [[omn/fine-tuning]]
- [[omn/post-training]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
