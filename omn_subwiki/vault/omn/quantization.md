---
title: "Model Quantization"
type: concept
group: "Training and Optimization"
origin: catalog-expansion
tags: [efficiency, inference, deployment]
aliases: ["Weight quantization", "PTQ", "QAT", "INT4", "FP8"]
catalog_sources: [google-ml-glossary]
---

# Model Quantization

## Definition

Representing a neural network's weights and/or activations using lower-precision numerical formats (such as FP8, INT8, or INT4) to reduce memory footprint and accelerate inference.

## Context

Because autoregressive [[omn/llm-inference|LLM inference]] is typically memory-bandwidth bound, quantization enables billion-parameter models to fit on consumer GPUs or serve at much higher throughput. Techniques span post-training quantization (GPTQ, AWQ, SmoothQuant), quantization-aware training (QAT), and quantized adapter tuning (QLoRA).

## Key ideas

- Weight-only quantization (e.g., W4A16) shrinks model memory 4x with minimal perplexity degradation.
- Handling activation outliers in Transformer channels is critical for low-bit weight-and-activation quantization.
- FP8 and FP4 native tensor-core formats increasingly support both training and serving.

## Reference wiki sources

- **[[d:source/omn-google-ml-glossary|Google Machine Learning & Generative AI Glossary]]**: [quantization](https://developers.google.com/machine-learning/glossary#quantization)

## Open questions

- How low can bit precision go (e.g., 1.58-bit ternary weights) before frontier reasoning capabilities degrade disproportionately?

## Connections

- [[omn/llm-inference]]
- [[omn/knowledge-distillation]]
- [[omn/parameter-efficient-tuning]]
- [[omn/efficient-attention]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
