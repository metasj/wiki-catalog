---
title: "Segment-Level Recurrence (Transformer-XL)"
type: concept
group: "Architectures"
origin: literature-2000-2026
year: 2019
tags: [architecture, long-context, attention]
primary_source: "https://aclanthology.org/P19-1285/"
---

# Segment-Level Recurrence (Transformer-XL)

*Added from the 2019 literature gap brainstorm ([[omn/literature-2000-2026]]).*

## Definition

Extending Transformer context windows beyond fixed segment boundaries by caching hidden states from prior segments and introducing relative positional encodings.

## Historical significance

Solved context fragmentation in early Transformers and introduced relative positional encoding ideas that led directly to ALiBi and RoPE.

## Primary literature

- [Dai, Yang, Yang, Carbonell, Le, & Salakhutdinov (2019), Transformer-XL: Attentive Language Models Beyond a Fixed-Length Context, ACL 2019](https://aclanthology.org/P19-1285/)

## Open questions

- Can segment-level recurrence and compressed memory caches eliminate quadratic attention costs over multi-million-token streams?

## Connections

- [[omn/positional-encoding]]
- [[omn/efficient-attention]]
- [[omn/transformer]]
- [[omn/literature-2000-2026|Literature Brainstorm (2000–2026)]]
- [[omn/union-index|Union Index]]
- [[omn/Contents]]
