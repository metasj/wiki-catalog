---
title: "Inner and Outer Alignment"
type: concept
group: "Alignment and Safety"
origin: catalog-expansion
tags: [alignment, safety, theory]
aliases: ["Outer alignment", "Inner alignment", "Mesa-optimization", "Goal misgeneralization"]
catalog_sources: [aisafety-info]
---

# Inner and Outer Alignment

## Definition

A decomposition of the alignment problem into outer alignment (specifying a training loss/reward that captures human intent) and inner alignment (ensuring the learned model robustly optimizes that objective off-distribution).

## Context

Introduced by Hubinger et al. (2019), the distinction clarifies two separate failure modes: [[omn/reward-hacking|reward hacking]] is an outer-alignment failure, whereas goal misgeneralization (where a learned policy pursues a proxy that correlated with reward during training but diverges at test time) is an inner-alignment failure.

## Key ideas

- Outer alignment asks: does optimizing the base loss actually give us what we want?
- Inner alignment asks: does the trained network (potentially a mesa-optimizer) pursue the base objective out of distribution?
- Goal misgeneralization has been demonstrated empirically in both RL agents and fine-tuned models.

## Reference wiki sources

- **[[d:source/omn-aisafety-info|AISafety.info (Stampy AI Safety Wiki)]]**: [What is the difference between inner and outer alignment](https://aisafety.info/questions/8428/What-is-the-difference-between-inner-and-outer-alignment)

## Open questions

- To what extent do real gradient-trained neural networks form coherent mesa-optimizers versus bags of context-dependent heuristics?

## Connections

- [[omn/ai-alignment]]
- [[omn/reward-hacking]]
- [[omn/deceptive-alignment]]
- [[omn/overfitting]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
