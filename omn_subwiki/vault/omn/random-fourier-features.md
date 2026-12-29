---
title: "Random Fourier Features for Kernel Approximation"
type: concept
group: "Foundations and Theory"
origin: literature-2000-2026
year: 2007
tags: [foundations, efficiency, theory]
primary_source: "https://papers.nips.cc/paper/2007/hash/013a006f03dbc5392effeb8f18fda755-Abstract.html"
---

# Random Fourier Features for Kernel Approximation

*Added from the 2007 literature gap brainstorm ([[omn/literature-2000-2026]]).*

## Definition

Mapping data into a randomized low-dimensional trigonometric feature space whose inner products approximate shift-invariant kernels in linear time.

## Historical significance

Winner of the NeurIPS 2017 Test-of-Time Award; later directly inspired FAVOR+ random-feature approximations of linear-time Transformer attention (Performer).

## Primary literature

- [Rahimi & Recht (2007), Random Features for Large-Scale Kernel Machines, NeurIPS 2007](https://papers.nips.cc/paper/2007/hash/013a006f03dbc5392effeb8f18fda755-Abstract.html)

## Open questions

- Why do random-feature linear attention approximations still trail exact softmax attention on sharp associative recall?

## Connections

- [[omn/efficient-attention]]
- [[omn/support-vector-machine]]
- [[omn/dimensionality-reduction]]
- [[omn/literature-2000-2026|Literature Brainstorm (2000–2026)]]
- [[omn/union-index|Union Index]]
- [[omn/Contents]]
