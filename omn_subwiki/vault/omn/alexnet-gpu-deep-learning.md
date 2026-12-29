---
title: "GPU-Accelerated Deep Learning (AlexNet)"
type: concept
group: "Foundations and Theory"
origin: literature-2000-2026
year: 2012
tags: [deep-learning, systems, history]
primary_source: "https://papers.nips.cc/paper/2012/hash/c399862d3b9d6b76c8436e924a68c45b-Abstract.html"
---

# GPU-Accelerated Deep Learning (AlexNet)

*Added from the 2012 literature gap brainstorm ([[omn/literature-2000-2026]]).*

## Definition

Training an 8-layer deep convolutional network with ReLU activations, dropout, and data augmentation across CUDA GPUs to win ImageNet by a massive margin.

## Historical significance

Widely regarded as the watershed moment of modern AI: proved that scaling deep neural networks with GPU compute and large datasets decisively beats hand-engineered pipelines.

## Primary literature

- [Krizhevsky, Sutskever, & Hinton (2012), ImageNet Classification with Deep Convolutional Neural Networks, NeurIPS 2012](https://papers.nips.cc/paper/2012/hash/c399862d3b9d6b76c8436e924a68c45b-Abstract.html)

## Open questions

- How tightly coupled are modern AI architectural winners to GPU/accelerator hardware design ('the hardware lottery')?

## Connections

- [[omn/deep-learning]]
- [[omn/convolutional-neural-networks]]
- [[omn/activation-functions]]
- [[omn/dropout]]
- [[omn/literature-2000-2026|Literature Brainstorm (2000–2026)]]
- [[omn/union-index|Union Index]]
- [[omn/Contents]]
