---
title: "Score Matching"
type: concept
group: "Training and Optimization"
origin: literature-2000-2026
year: 2005
tags: [generative, probabilistic, foundations]
primary_source: "https://www.jmlr.org/papers/v6/hyvarinen05a.html"
---

# Score Matching

*Added from the 2005 literature gap brainstorm ([[omn/literature-2000-2026]]).*

## Definition

A method for estimating unnormalized probability densities by matching the gradient of the log-density (the score function) without ever computing the intractable partition function.

## Historical significance

Originally a statistical estimation technique for energy models, denoising score matching became the mathematical engine behind modern score-based diffusion generative models.

## Primary literature

- [Hyvärinen (2005), Estimation of Non-Normalized Statistical Models by Score Matching, JMLR 6:695–709](https://www.jmlr.org/papers/v6/hyvarinen05a.html)

## Open questions

- How effectively can discrete score matching rival autoregressive next-token likelihood for discrete language modeling?

## Connections

- [[omn/boltzmann-machine]]
- [[omn/autoencoders]]
- [[omn/loss-functions]]
- [[omn/literature-2000-2026|Literature Brainstorm (2000–2026)]]
- [[omn/union-index|Union Index]]
- [[omn/Contents]]
