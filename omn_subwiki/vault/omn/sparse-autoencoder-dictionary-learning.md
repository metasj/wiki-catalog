---
title: "Scaled Sparse Autoencoders for LLM Interpretability"
type: concept
group: "Evaluation and Interpretability"
origin: literature-2000-2026
year: 2024
tags: [interpretability, mechanistic, safety]
primary_source: "https://arxiv.org/abs/2406.04093"
---

# Scaled Sparse Autoencoders for LLM Interpretability

*Added from the 2024 literature gap brainstorm ([[omn/literature-2000-2026]]).*

## Definition

Training wide, overcomplete sparse autoencoders (SAEs) on frontier LLM residual streams to decompose polysemantic activations into millions of human-interpretable, causally steerable monosemantic features.

## Historical significance

Scaled dictionary learning from toy models to production frontier LLMs, uncovering abstract concepts (code vulnerabilities, deception, multilingual entities) and enabling activation steering.

## Primary literature

- [Templeton et al. (2024), Scaling Monosemanticity: Extracting Interpretable Features from Claude 3 Sonnet, Transformer Circuits Thread (2024); Gao et al. (2024), arXiv:2406.04093](https://arxiv.org/abs/2406.04093)

## Open questions

- Can SAE-based feature monitoring and steering outperform simpler linear probes on real-world safety and hallucination detection benchmarks?

## Connections

- [[omn/mechanistic-interpretability]]
- [[omn/superposition]]
- [[omn/polysemanticity]]
- [[omn/sparse-coding]]
- [[omn/autoencoders]]
- [[omn/literature-2000-2026|Literature Brainstorm (2000–2026)]]
- [[omn/union-index|Union Index]]
- [[omn/Contents]]
