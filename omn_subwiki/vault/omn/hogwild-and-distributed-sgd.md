---
title: "Distributed Large-Scale Neural Training (DistBelief / Downpour SGD)"
type: concept
group: "Training and Optimization"
origin: literature-2000-2026
year: 2012
tags: [systems, optimization, scaling]
primary_source: "https://papers.nips.cc/paper/2012/hash/6aca97005c68f1206823815f66102863-Abstract.html"
---

# Distributed Large-Scale Neural Training (DistBelief / Downpour SGD)

*Added from the 2012 literature gap brainstorm ([[omn/literature-2000-2026]]).*

## Definition

Scaling neural network training across clusters of machines using parameter servers, model parallelism, and asynchronous or synchronous distributed SGD.

## Historical significance

Laid the distributed systems foundation for multi-thousand-accelerator pretraining frameworks (Megatron-LM, FSDP, ZeRO) used to train frontier LLMs.

## Primary literature

- [Dean et al. (2012), Large Scale Distributed Deep Networks, NeurIPS 2012](https://papers.nips.cc/paper/2012/hash/6aca97005c68f1206823815f66102863-Abstract.html)

## Open questions

- Can low-communication decentralized or asynchronous training (like DiLoCo) match tightly coupled datacenter clusters at frontier scale?

## Connections

- [[omn/gradient-descent]]
- [[omn/pretraining]]
- [[omn/scaling-laws]]
- [[omn/literature-2000-2026|Literature Brainstorm (2000–2026)]]
- [[omn/union-index|Union Index]]
- [[omn/Contents]]
