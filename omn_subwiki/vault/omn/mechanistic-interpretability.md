---
title: "Mechanistic Interpretability"
type: concept
group: "Evaluation and Interpretability"
origin: catalog-expansion
tags: [interpretability, safety, mechanistic]
aliases: ["Mech interp", "MI", "Reverse-engineering neural networks"]
catalog_sources: [neel-mech-interp]
---

# Mechanistic Interpretability

## Definition

A subfield of interpretability aiming to reverse-engineer trained neural networks from their weights and activations into explicit, human-understandable features and causal algorithms (circuits).

## Context

Inspired by Chris Olah's Circuits work in vision and extended to language models by Anthropic, Neel Nanda, and collaborators, mechanistic interpretability studies [[omn/transformer-circuits|Transformer circuits]], [[omn/induction-heads|induction heads]], [[omn/superposition|superposition]], and sparse dictionary learning—both as basic science and as a tool for [[omn/ai-alignment|AI safety]].

## Key ideas

- Treats internal activations as linear combinations of interpretable features and subnetworks as causal circuits.
- Relies on causal intervention tools like [[omn/activation-patching|activation patching]] and [[omn/direct-logit-attribution|direct logit attribution]].
- Major challenge is scaling reverse-engineering from toy tasks to frontier billion-parameter LLMs.

## Reference wiki sources

- **[[d:source/omn-neel-mech-interp|Mechanistic Interpretability Explainer & Glossary (Neel Nanda)]]**: [Mechanistic Interpretability](https://www.neelnanda.io/mechanistic-interpretability/glossary)

## Open questions

- Can mechanistic interpretability uncover deceptive or unsafe internal goals in frontier models reliably enough to serve as a safety guarantee?

## Connections

- [[omn/interpretability]]
- [[omn/superposition]]
- [[omn/polysemanticity]]
- [[omn/induction-heads]]
- [[omn/transformer-circuits]]
- [[omn/activation-patching]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
