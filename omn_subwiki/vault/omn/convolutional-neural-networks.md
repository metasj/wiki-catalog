---
title: "Convolutional Neural Networks"
type: concept
group: "Architectures"
origin: catalog-expansion
tags: [architecture, vision, sequence-modeling]
aliases: ["CNN", "ConvNet"]
catalog_sources: [d2l]
---

# Convolutional Neural Networks

## Definition

Neural networks that apply shared, spatially localized convolution filters across grid-structured inputs such as images, audio spectrograms, or token sequences.

## Context

Pioneered by LeCun (LeNet) and propelled by AlexNet (2012) and [[omn/residual-networks|ResNet]] (2015), CNNs drove the modern deep learning revolution in computer vision and also powered early fast sequence models (ByteNet, ConvS2S, WaveNet) and hybrid [[omn/state-space-models|state-space]]/convolutional language architectures.

## Key ideas

- Weight sharing and local receptive fields encode translation equivariance with far fewer parameters than dense layers.
- Hierarchical pooling or strided convolutions build multi-scale spatial or temporal representations.
- 1D causal and dilated convolutions remain useful for audio and hybrid sub-quadratic sequence models.

## Reference wiki sources

- **[[d:source/omn-d2l|Dive into Deep Learning (D2L.ai)]]**: [Convolutional Neural Networks](https://d2l.ai/chapter_convolutional-neural-networks/index.html)

## Open questions

- Where do convolutional inductive biases continue to complement Vision Transformers and hybrid sequence models?

## Connections

- [[omn/deep-learning]]
- [[omn/residual-networks]]
- [[omn/batch-normalization]]
- [[omn/multimodal-models]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
