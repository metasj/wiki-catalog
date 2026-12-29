---
title: "Structured Perceptron and Averaged Perceptron"
type: concept
group: "Training and Optimization"
origin: literature-2000-2026
year: 2002
tags: [nlp, sequence-labeling, optimization]
primary_source: "https://aclanthology.org/W02-1001/"
---

# Structured Perceptron and Averaged Perceptron

*Added from the 2002 literature gap brainstorm ([[omn/literature-2000-2026]]).*

## Definition

A fast online discriminative training algorithm for structured output models (taggers, parsers) that updates feature weights whenever Viterbi decoding disagrees with the gold structure.

## Historical significance

Collins's averaged structured perceptron provided a remarkably simple, partition-function-free alternative to CRFs that dominated NLP tagging and parsing for a decade.

## Primary literature

- [Collins (2002), Discriminative Training Methods for Hidden Markov Models: Theory and Experiments with Perceptron Algorithms, EMNLP 2002](https://aclanthology.org/W02-1001/)

## Open questions

- What online margin-based structured updates remain useful for sequence-level LLM reranking?

## Connections

- [[omn/conditional-random-fields]]
- [[omn/hidden-markov-models]]
- [[omn/parsing]]
- [[omn/literature-2000-2026|Literature Brainstorm (2000–2026)]]
- [[omn/union-index|Union Index]]
- [[omn/Contents]]
