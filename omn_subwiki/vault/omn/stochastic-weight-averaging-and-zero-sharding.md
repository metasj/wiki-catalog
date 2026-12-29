---
title: "ZeRO Sharded Data Parallelism"
type: concept
group: "Training and Optimization"
origin: literature-2000-2026
year: 2020
tags: [systems, scaling, training]
primary_source: "https://arxiv.org/abs/1910.02054"
---

# ZeRO Sharded Data Parallelism

*Added from the 2020 literature gap brainstorm ([[omn/literature-2000-2026]]).*

## Definition

Eliminating memory redundancy in data-parallel distributed training by partitioning optimizer states, gradients, and parameters across GPUs rather than replicating them.

## Historical significance

Enabled training 100B+ parameter LLMs across commodity GPU clusters and inspired PyTorch FSDP (Fully Sharded Data Parallel).

## Primary literature

- [Rajbhandari, Rasley, Ruwase, & He (2020), ZeRO: Memory Optimizations Toward Training Trillion Parameter Models, SC20 (arXiv:1910.02054)](https://arxiv.org/abs/1910.02054)

## Open questions

- How do 3D/5D parallelism strategies evolve for sparse Mixture-of-Experts models with million-token context windows?

## Connections

- [[omn/pretraining]]
- [[omn/optimizers]]
- [[omn/scaling-laws]]
- [[omn/literature-2000-2026|Literature Brainstorm (2000–2026)]]
- [[omn/union-index|Union Index]]
- [[omn/Contents]]
