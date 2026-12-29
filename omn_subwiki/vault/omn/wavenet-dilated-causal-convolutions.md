---
title: "Dilated Causal Convolutions (WaveNet)"
type: concept
group: "Architectures"
origin: literature-2000-2026
year: 2016
tags: [architecture, speech, generation]
primary_source: "https://arxiv.org/abs/1609.03499"
---

# Dilated Causal Convolutions (WaveNet)

*Added from the 2016 literature gap brainstorm ([[omn/literature-2000-2026]]).*

## Definition

An autoregressive generative model over raw audio samples using stacked exponentially dilated causal convolutions to achieve wide receptive fields with parallelizable training.

## Historical significance

Revolutionized neural text-to-speech naturalness and proved autoregressive generative modeling could operate directly on high-rate continuous/quantized waveforms.

## Primary literature

- [van den Oord et al. (2016), WaveNet: A Generative Model for Raw Audio, arXiv:1609.03499](https://arxiv.org/abs/1609.03499)

## Open questions

- How do modern neural audio codec Transformers compare to continuous flow-matching vocoders in speech synthesis?

## Connections

- [[omn/text-to-speech]]
- [[omn/convolutional-neural-networks]]
- [[omn/causal-language-modeling]]
- [[omn/literature-2000-2026|Literature Brainstorm (2000–2026)]]
- [[omn/union-index|Union Index]]
- [[omn/Contents]]
