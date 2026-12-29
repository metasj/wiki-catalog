---
title: "Recurrent Neural Network Language Models (RNNLM)"
type: concept
group: "Architectures"
origin: literature-2000-2026
year: 2010
tags: [language-modeling, architecture, history]
primary_source: "https://www.isca-archive.org/interspeech_2010/mikolov10_interspeech.html"
---

# Recurrent Neural Network Language Models (RNNLM)

*Added from the 2010 literature gap brainstorm ([[omn/literature-2000-2026]]).*

## Definition

Applying recurrent hidden states to word-level language modeling so predictions condition on arbitrarily long preceding contexts rather than a fixed n-gram window.

## Historical significance

Cut speech-recognition perplexity dramatically over interpolated Kneser-Ney n-grams and established neural sequence models as the successor to count-based language modeling.

## Primary literature

- [Mikolov, Karafiát, Burget, Černocký, & Khudanpur (2010), Recurrent Neural Network Based Language Model, INTERSPEECH 2010](https://www.isca-archive.org/interspeech_2010/mikolov10_interspeech.html)

## Open questions

- What lessons from RNNLM hidden-state compression inform modern linear-time recurrent LLMs?

## Connections

- [[omn/recurrent-neural-networks]]
- [[omn/language-modeling]]
- [[omn/n-gram-language-models]]
- [[omn/literature-2000-2026|Literature Brainstorm (2000–2026)]]
- [[omn/union-index|Union Index]]
- [[omn/Contents]]
