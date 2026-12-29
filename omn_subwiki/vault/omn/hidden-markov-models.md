---
title: "Hidden Markov Models"
type: concept
group: "Architectures"
origin: catalog-expansion
tags: [foundations, probabilistic, sequence-modeling]
aliases: ["HMM"]
catalog_sources: [jurafsky-martin-slp3]
---

# Hidden Markov Models

## Definition

Generative probabilistic sequence models in which an unobserved discrete Markov chain of hidden states emits observable symbols at each time step.

## Context

HMMs were a cornerstone of statistical NLP and speech recognition throughout the 1980s–2000s, powering part-of-speech tagging, acoustic modeling, and bio-sequence analysis. Exact inference uses the Forward-Backward, Viterbi, and Baum-Welch (EM) algorithms; discriminative sequence tasks later shifted to [[omn/conditional-random-fields|CRFs]] and neural models.

## Key ideas

- Factorizes joint probability into state transition probabilities and state-to-observation emission probabilities.
- Viterbi decoding finds the globally most probable hidden state sequence in linear time.
- Independence assumptions restrict the use of rich overlapping input features compared to CRFs.

## Reference wiki sources

- **[[d:source/omn-jurafsky-martin-slp3|Speech and Language Processing, 3rd ed. (Jurafsky & Martin)]]**: [Hidden Markov Models](https://web.stanford.edu/~jurafsky/slp3/A.pdf)

## Open questions

- Do discrete latent-state HMM abstractions remain useful for interpreting or constraining neural language model generation?

## Connections

- [[omn/conditional-random-fields]]
- [[omn/n-gram-language-models]]
- [[omn/speech-recognition]]
- [[omn/naive-bayes]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
