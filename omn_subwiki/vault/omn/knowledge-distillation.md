---
id: nz7akspg6nmv7
type: concept
created: 2026-12-25
updated: 2026-12-25
sources: ["sources/distilbert"]
tags: [training, efficiency]
derived_from: concepts/knowledge-distillation
origin: base-concepts
---
# Knowledge Distillation

## Definition

Training a small model to imitate a larger one.

## Context

The best models were too slow for phones and busy services. A small model that learns from a large one, instead of from the labels alone, keeps much of the quality at a lower cost.

## Canonical paper

[[sources/distilbert|DistilBERT, a distilled version of BERT: smaller, faster, cheaper and lighter]] (Sanh et al., 2019). DistilBERT applied distillation during [[omn/pretraining|pretraining]], which gave a smaller general-purpose BERT.

## Open questions

- Which abilities are lost first when a model is made smaller?

## Connections

- [[omn/pretraining]]
- [[omn/transfer-learning]]
- [[omn/parameter-efficient-tuning]]
- [[sources/distilbert]]
- [[List of NLP research areas]]
