---
title: "Localized Knowledge Editing in LLMs (ROME / MEMIT)"
type: concept
group: "Evaluation and Interpretability"
origin: literature-2000-2026
year: 2022
tags: [interpretability, factuality, adaptation]
primary_source: "https://arxiv.org/abs/2202.05262"
---

# Localized Knowledge Editing in LLMs (ROME / MEMIT)

*Added from the 2022 literature gap brainstorm ([[omn/literature-2000-2026]]).*

## Definition

Using causal tracing to localize factual associations inside mid-layer MLP projections and applying closed-form rank-one weight updates to edit individual facts without retraining.

## Historical significance

Advanced mechanistic understanding of parametric factual storage while subsequent studies revealed ripple-effect and multi-hop consistency limits of localized weight edits.

## Primary literature

- [Meng, Bau, Andonian, & Belinkov (2022), Locating and Editing Factual Associations in GPT, NeurIPS 2022 (arXiv:2202.05262)](https://arxiv.org/abs/2202.05262)

## Open questions

- Can parametric model editing ever keep factual knowledge globally consistent across multi-hop logical implications?

## Connections

- [[omn/activation-patching]]
- [[omn/factuality]]
- [[omn/multilayer-perceptrons]]
- [[omn/mechanistic-interpretability]]
- [[omn/literature-2000-2026|Literature Brainstorm (2000–2026)]]
- [[omn/union-index|Union Index]]
- [[omn/Contents]]
