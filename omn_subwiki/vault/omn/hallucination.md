---
title: "Hallucination"
type: concept
group: "Evaluation and Interpretability"
origin: catalog-expansion
tags: [evaluation, factuality, safety]
aliases: ["Confabulation", "LLM hallucination", "Fabrication"]
catalog_sources: [google-ml-glossary]
---

# Hallucination

## Definition

The generation by a language model of fluent, plausible-sounding content that is factually false, fabricated, or ungrounded in its provided context.

## Context

Hallucinations arise naturally from autoregressive next-token prediction trained to produce fluent continuations even when a model lacks reliable knowledge or calibration. Research connects hallucination mitigation to [[omn/factuality|factuality evaluation]], [[omn/retrieval-augmented-generation|RAG]], abstention training, and uncertainty calibration.

## Key ideas

- Distinguished into intrinsic hallucinations (contradicting source context) and extrinsic hallucinations (unverifiable claims beyond context).
- Long-tail facts rarely seen in [[omn/training-data|pretraining data]] are especially prone to confident fabrication.
- Post-training that rewards helpfulness over calibrated abstention can amplify hallucination rates.

## Reference wiki sources

- **[[d:source/omn-google-ml-glossary|Google Machine Learning & Generative AI Glossary]]**: [hallucination](https://developers.google.com/machine-learning/glossary#hallucination)

## Open questions

- Can language models be trained to reliably know what they do not know and abstain without sacrificing recall on answerable queries?

## Connections

- [[omn/factuality]]
- [[omn/retrieval-augmented-generation]]
- [[omn/post-training]]
- [[omn/evaluation-benchmarks]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
