---
title: "Self-Consistency Decoding"
type: concept
group: "Generation and Control"
origin: catalog-expansion
tags: [generation, reasoning, decoding]
aliases: ["Majority voting decoding", "CoT-SC"]
catalog_sources: [prompting-guide]
---

# Self-Consistency Decoding

## Definition

An inference-time ensembling method that samples multiple diverse chain-of-thought reasoning paths and selects the final answer with highest consensus (majority vote).

## Context

Introduced by Wang et al. (2022), self-consistency exploits the observation that complex reasoning problems often admit multiple valid derivation paths leading to the same unique answer, whereas errors tend to scatter across different wrong answers.

## Key ideas

- Replaces greedy decoding with diverse [[omn/temperature-sampling|temperature sampling]] over `N` rollouts.
- Consistently boosts arithmetic, commonsense, and symbolic reasoning accuracy without modifying weights.
- Generalizes to weighted voting with reward models or verifiers (best-of-N).

## Reference wiki sources

- **[[d:source/omn-prompting-guide|Prompt Engineering Guide (DAIR.AI)]]**: [Self-Consistency](https://www.promptingguide.ai/techniques/consistency)

## Open questions

- How can self-consistency be extended cleanly to open-ended, non-verifiable prose outputs where exact majority voting does not apply?

## Connections

- [[omn/chain-of-thought]]
- [[omn/temperature-sampling]]
- [[omn/tree-of-thoughts]]
- [[omn/text-generation]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
