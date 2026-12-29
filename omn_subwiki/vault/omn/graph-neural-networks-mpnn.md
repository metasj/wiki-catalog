---
title: "Graph Neural Networks and Message Passing (MPNN / GCN)"
type: concept
group: "Architectures"
origin: literature-2000-2026
year: 2017
tags: [architecture, graphs, representation]
primary_source: "https://arxiv.org/abs/1609.02907"
---

# Graph Neural Networks and Message Passing (MPNN / GCN)

*Added from the 2017 literature gap brainstorm ([[omn/literature-2000-2026]]).*

## Definition

Neural architectures operating directly on arbitrary graph topologies by iteratively aggregating and transforming representations from neighboring nodes via learned message-passing functions.

## Historical significance

Unified geometric deep learning across molecules, knowledge graphs, and citation networks; Transformers themselves can be viewed as GNNs over fully connected graphs.

## Primary literature

- [Kipf & Welling (2017), Semi-Supervised Classification with Graph Convolutional Networks, ICLR 2017 (arXiv:1609.02907); Gilmer et al. (2017), ICML 2017](https://arxiv.org/abs/1609.02907)

## Open questions

- How can GraphRAG and GNN-augmented LLMs best combine relational graph traversal with natural-language reasoning?

## Connections

- [[omn/self-attention]]
- [[omn/entity-linking]]
- [[omn/deep-learning]]
- [[omn/literature-2000-2026|Literature Brainstorm (2000–2026)]]
- [[omn/union-index|Union Index]]
- [[omn/Contents]]
