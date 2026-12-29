---
title: "Verifier-Free Test-Time Self-Play (TTSP)"
type: concept
group: "Generation and Control"
origin: literature-2000-2026
year: 2026
tags: [reasoning, rl, test-time, self-improvement]
primary_source: "https://arxiv.org/abs/2611.07367"
---

# Verifier-Free Test-Time Self-Play (TTSP)

*Added from the 2026 literature gap brainstorm ([[omn/literature-2000-2026]]).*

## Definition

An asymmetric test-time scaling framework that improves LLM problem solving without an external oracle verifier by pitting candidate solution generation against adversarial test/critique generation in self-play.

## Historical significance

Tackles the core boundary of RLVR—tasks lacking an external ground-truth verifier—achieving large gains on competitive coding and open-ended reasoning as verifier strength weakens.

## Primary literature

- [Test-Time Self-Play: Scaling without a Verifier, arXiv:2611.07367 (2026)](https://arxiv.org/abs/2611.07367)

## Open questions

- How closely does asymmetric verifier-free self-play converge to human-aligned truth versus persuasive mutual agreement (echo-chamber failure)?

## Connections

- [[omn/rlvr-reasoning-emergence]]
- [[omn/scalable-oversight]]
- [[omn/test-time-compute-scaling]]
- [[omn/reflexion]]
- [[omn/literature-2000-2026|Literature Brainstorm (2000–2026)]]
- [[omn/union-index|Union Index]]
- [[omn/Contents]]
