---
title: "ROUGE Evaluation Metrics"
type: concept
group: "Evaluation and Interpretability"
origin: literature-2000-2026
year: 2004
tags: [evaluation, summarization, nlp]
primary_source: "https://aclanthology.org/W04-1013/"
---

# ROUGE Evaluation Metrics

*Added from the 2004 literature gap brainstorm ([[omn/literature-2000-2026]]).*

## Definition

A family of recall-oriented n-gram and longest-common-subsequence overlap metrics (ROUGE-N, ROUGE-L) comparing machine-generated summaries against human reference summaries.

## Historical significance

ROUGE standardized automatic summarization evaluation for two decades before neural semantic metrics (BERTScore) and LLM-as-a-judge highlighted its blindness to paraphrasing and factual errors.

## Primary literature

- [Lin (2004), ROUGE: A Package for Automatic Evaluation of Summaries, ACL 2004 Workshop on Text Summarization](https://aclanthology.org/W04-1013/)

## Open questions

- What reference-free faithfulness and salience metrics best replace ROUGE for evaluating modern LLM summarization?

## Connections

- [[omn/summarization]]
- [[omn/evaluation-metrics]]
- [[omn/factuality]]
- [[omn/literature-2000-2026|Literature Brainstorm (2000–2026)]]
- [[omn/union-index|Union Index]]
- [[omn/Contents]]
