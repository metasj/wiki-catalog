---
title: "Conditional Random Fields"
type: concept
group: "Architectures"
origin: catalog-expansion
tags: [architecture, sequence-labeling, probabilistic]
aliases: ["CRF", "Linear-chain CRF"]
catalog_sources: [scholarpedia-ml]
---

# Conditional Random Fields

## Definition

Discriminative undirected probabilistic graphical models that model the conditional probability of an entire output label sequence given an input observation sequence.

## Context

Introduced by Lafferty, McCallum, and Pereira (2001), linear-chain CRFs overcame the label-bias and independence limitations of [[omn/hidden-markov-models|HMMs]]. They became standard for [[omn/named-entity-recognition|NER]] and POS tagging, and later served as structured decoding layers atop BiLSTM and Transformer encoders.

## Key ideas

- Models global sequence label compatibility via transition potentials and arbitrary overlapping input features.
- Exact inference and gradient computation use the forward-backward and Viterbi dynamic programming algorithms.
- Directly maximizes conditional log-likelihood `P(y|x)` rather than modeling `P(x)`.

## Reference wiki sources

- **[[d:source/omn-scholarpedia-ml|Scholarpedia: Computational Intelligence & Machine Learning]]**: [Conditional random fields](http://www.scholarpedia.org/article/Conditional_random_fields)

## Open questions

- When do explicit structured CRF decoding layers still outperform unconstrained autoregressive or token-wise classification in LLMs?

## Connections

- [[omn/hidden-markov-models]]
- [[omn/named-entity-recognition]]
- [[omn/natural-language-processing]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
