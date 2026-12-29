---
title: "Artificial Neural Networks"
type: concept
group: "Architectures"
origin: catalog-expansion
tags: [architecture, foundations]
aliases: ["ANN", "Neural network", "Connectionist network"]
catalog_sources: [wikipedia-ai]
---

# Artificial Neural Networks

## Definition

Parameterized computational graphs of interconnected linear transformations and nonlinear activations learned from data.

## Context

Inspired loosely by biological neurons, artificial neural networks range from [[omn/multilayer-perceptrons|multilayer perceptrons]] and [[omn/hopfield-network|Hopfield networks]] to [[omn/convolutional-neural-networks|CNNs]], [[omn/recurrent-neural-networks|RNNs]], and [[omn/transformer|Transformers]]. Universal approximation theorems establish their expressivity, while [[omn/backpropagation|backpropagation]] makes training deep compositions tractable.

## Key ideas

- Each layer maps inputs through learned weight matrices and biases followed by an [[omn/activation-functions|activation function]].
- Information flows during [[omn/forward-propagation|forward propagation]] and error signals propagate backward during [[omn/backpropagation|backpropagation]].
- Internal activations frequently pack more features than dimensions via [[omn/superposition|superposition]].

## Reference wiki sources

- **[[d:source/omn-wikipedia-ai|Wikipedia: AI, ML & NLP Glossaries and Outlines]]**: [Artificial neural network](https://en.wikipedia.org/wiki/Artificial_neural_network)

## Open questions

- What principles govern which internal algorithms gradient descent discovers inside an artificial neural network?

## Connections

- [[omn/deep-learning]]
- [[omn/multilayer-perceptrons]]
- [[omn/backpropagation]]
- [[omn/activation-functions]]
- [[omn/superposition]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
