---
title: "Cross-Entropy Loss"
type: concept
group: "Training and Optimization"
origin: catalog-expansion
tags: [training, foundations, information-theory]
aliases: ["Log loss", "Negative log-likelihood", "Perplexity"]
catalog_sources: [google-ml-glossary]
---

# Cross-Entropy Loss

## Definition

An information-theoretic loss function measuring the expected number of bits needed to encode samples from a true distribution using a predicted probability distribution.

## Context

Cross-entropy is the standard training objective for classification and [[omn/language-modeling|language modeling]]. Minimizing cross-entropy over next-token predictions is equivalent to maximum likelihood estimation and minimizing KL divergence from the empirical text distribution; exponentiating average cross-entropy yields perplexity.

## Key ideas

- Equals the entropy of the true distribution plus the Kullback-Leibler divergence `D_KL(P || Q)`.
- Provides well-behaved gradients when paired with a softmax output layer.
- Perplexity (`exp(cross-entropy)`) serves as the core intrinsic metric in [[omn/scaling-laws|scaling laws]].

## Reference wiki sources

- **[[d:source/omn-google-ml-glossary|Google Machine Learning & Generative AI Glossary]]**: [cross-entropy](https://developers.google.com/machine-learning/glossary#cross-entropy)

## Open questions

- Where does next-token cross-entropy diverge from downstream reasoning, factuality, and long-horizon planning quality?

## Connections

- [[omn/loss-functions]]
- [[omn/language-modeling]]
- [[omn/causal-language-modeling]]
- [[omn/scaling-laws]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
