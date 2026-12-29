---
title: "Reflexion"
type: concept
group: "Generation and Control"
origin: catalog-expansion
tags: [agents, reasoning, self-improvement]
aliases: ["Verbal reinforcement learning", "Self-reflection agents"]
catalog_sources: [prompting-guide]
---

# Reflexion

## Definition

An agent framework that improves trial-and-error performance by storing natural-language self-critiques of past failures in episodic memory rather than updating model weights.

## Context

Introduced by Shinn et al. (2023), Reflexion showed that verbal feedback conditioned on test failures or environment signals can substantially boost coding (HumanEval) and sequential decision-making benchmarks across retries—a lightweight form of test-time adaptation.

## Key ideas

- Combines an Actor, an Evaluator (tests/verifier), and a Self-Reflection module writing concise episodic lessons.
- Requires reliable external feedback signals; self-critique without grounded verification often degrades or loops.
- Connects test-time agent memory with RL-based self-correction research.

## Reference wiki sources

- **[[d:source/omn-prompting-guide|Prompt Engineering Guide (DAIR.AI)]]**: [Reflexion](https://www.promptingguide.ai/techniques/reflexion)

## Open questions

- When can LLMs reliably self-correct without external ground-truth verifiers like unit tests or compilers?

## Connections

- [[omn/language-agents]]
- [[omn/chain-of-thought]]
- [[omn/tree-of-thoughts]]
- [[omn/context-engineering]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
