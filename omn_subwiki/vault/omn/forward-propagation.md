---
title: "Forward Propagation"
type: concept
group: "Architectures"
origin: catalog-expansion
tags: [architecture, foundations]
aliases: ["Forward pass", "Neural inference pass"]
catalog_sources: [ml-glossary]
---

# Forward Propagation

## Definition

The sequential computation of layer activations from input features through hidden layers to output predictions in a neural network.

## Context

During training, forward propagation produces predictions evaluated by the [[omn/loss-functions|loss function]] and caches intermediate activations needed by [[omn/backpropagation|backpropagation]]. During [[omn/llm-inference|LLM inference]], only the forward pass runs—split into a parallel prefill pass over the prompt and sequential token-by-token decoding using a KV cache.

## Key ideas

- Maps inputs through alternating linear projections, normalizations, and nonlinear [[omn/activation-functions|activations]].
- Transformer forward passes maintain an additive residual stream read and written by attention and MLP blocks.
- Memory bandwidth and KV-cache size dominate forward-pass latency in autoregressive decoding.

## Reference wiki sources

- **[[d:source/omn-ml-glossary|ML Glossary (ml-cheatsheet)]]**: [Forwardpropagation](https://ml-cheatsheet.readthedocs.io/en/latest/forwardpropagation.html)

## Open questions

- How much adaptive per-token computation (early exiting, latent recurrence) can be integrated cleanly into Transformer forward passes?

## Connections

- [[omn/backpropagation]]
- [[omn/artificial-neural-network]]
- [[omn/llm-inference]]
- [[omn/transformer-circuits]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
