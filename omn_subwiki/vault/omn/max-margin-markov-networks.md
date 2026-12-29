---
title: "Max-Margin Structured Prediction (M3N)"
type: concept
group: "Foundations and Theory"
origin: literature-2000-2026
year: 2004
tags: [foundations, sequence-labeling, optimization]
primary_source: "https://papers.nips.cc/paper/2003/hash/878d5691c824ee2bbf77aebdc7e67c98-Abstract.html"
---

# Max-Margin Structured Prediction (M3N)

*Added from the 2004 literature gap brainstorm ([[omn/literature-2000-2026]]).*

## Definition

Structured prediction models that generalize support vector machine margin maximization to exponentially large structured output spaces such as sequences and parse trees.

## Historical significance

Bridged graphical models and large-margin learning (alongside Structural SVMs), shaping structured NLP before end-to-end neural decoders.

## Primary literature

- [Taskar, Guestrin, & Koller (2004), Max-Margin Markov Networks, NeurIPS 2003 / 2004](https://papers.nips.cc/paper/2003/hash/878d5691c824ee2bbf77aebdc7e67c98-Abstract.html)

## Open questions

- Are margin-based structured losses useful when fine-tuning LLMs for structured JSON or graph generation?

## Connections

- [[omn/support-vector-machine]]
- [[omn/conditional-random-fields]]
- [[omn/parsing]]
- [[omn/literature-2000-2026|Literature Brainstorm (2000–2026)]]
- [[omn/union-index|Union Index]]
- [[omn/Contents]]
