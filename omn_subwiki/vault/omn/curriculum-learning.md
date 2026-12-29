---
title: "Curriculum Learning"
type: concept
group: "Training and Optimization"
origin: literature-2000-2026
year: 2009
tags: [training, optimization, data]
primary_source: "https://doi.org/10.1145/1553374.1553380"
---

# Curriculum Learning

*Added from the 2009 literature gap brainstorm ([[omn/literature-2000-2026]]).*

## Definition

Training models by ordering examples from simpler to more complex—mirroring human pedagogy—to accelerate convergence and guide non-convex optimization toward better minima.

## Historical significance

Modernized in frontier LLM pretraining as data-mixing schedules, mid-training annealing on high-quality math/code, and progressive context-length extension.

## Primary literature

- [Bengio, Louradour, Collobert, & Weston (2009), Curriculum Learning, ICML 2009](https://doi.org/10.1145/1553374.1553380)

## Open questions

- How can automated online data curricula dynamically select the highest-value next batch during multi-trillion-token pretraining?

## Connections

- [[omn/pretraining]]
- [[omn/training-data]]
- [[omn/optimizers]]
- [[omn/literature-2000-2026|Literature Brainstorm (2000–2026)]]
- [[omn/union-index|Union Index]]
- [[omn/Contents]]
