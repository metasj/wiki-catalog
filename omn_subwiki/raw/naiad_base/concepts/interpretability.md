---
id: n250crv1dr2jz
type: concept
created: 2026-12-25
updated: 2026-12-25
sources: ["sources/what-does-bert-look-at", "sources/attention-is-not-explanation", "sources/attention-is-not-not-explanation"]
tags: [evaluation]
---

# Interpretability

## Definition

Finding out what a model has learned and how it reaches its output.

## Context

Neural models gave better results than hand-written rules but no reasons. Researchers look at [[concepts/attention|attention]] weights, or test what can be read from a model's inner layers. Whether attention explains a decision is disputed. See [[contradictions]].

## Canonical paper

[[sources/what-does-bert-look-at|What Does BERT Look At? An Analysis of BERT's Attention]] (Clark et al., 2019). It found attention heads in BERT that follow particular grammatical relations.

## Open questions

- What would count as proof that an explanation is right?

## Connections

- [[concepts/attention]]
- [[concepts/self-attention]]
- [[concepts/parsing]]
- [[sources/what-does-bert-look-at]]
- [[sources/attention-is-not-explanation]]
- [[sources/attention-is-not-not-explanation]]
- [[List of NLP research areas]]
