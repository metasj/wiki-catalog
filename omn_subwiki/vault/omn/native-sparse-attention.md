---
title: "Native Sparse Attention (NSA)"
type: concept
group: "Architectures"
origin: literature-2000-2026
year: 2025
tags: [architecture, efficiency, long-context]
primary_source: "https://arxiv.org/abs/2502.11089"
---

# Native Sparse Attention (NSA)

*Added from the 2025 literature gap brainstorm ([[omn/literature-2000-2026]]).*

## Definition

An end-to-end trainable, GPU-kernel-aligned hierarchical sparse attention architecture combining coarse token compression, fine-grained block selection, and local sliding-window branches.

## Historical significance

Overcame the inference-only fragility of post-hoc sparse attention by training sparsity natively from scratch, matching or exceeding full attention quality while delivering major wall-clock speedups at 64k+ contexts.

## Primary literature

- [Yuan et al. (2025), Native Sparse Attention: Hardware-Aligned and Natively Trainable Sparse Attention, arXiv:2502.11089](https://arxiv.org/abs/2502.11089)

## Open questions

- How does natively trained sparse attention compare to hybrid attention + linear-recurrence (SSM) architectures at million-token scale?

## Connections

- [[omn/efficient-attention]]
- [[omn/multi-head-latent-attention]]
- [[omn/state-space-models]]
- [[omn/literature-2000-2026|Literature Brainstorm (2000–2026)]]
- [[omn/union-index|Union Index]]
- [[omn/Contents]]
