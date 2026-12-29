---
id: nm8yb041qjt63
type: concept
created: 2026-12-25
updated: 2026-12-25
sources: ["sources/react"]
tags: [generation]
---

# Language Agents and Tools

## Definition

Language models that act in steps, for example by searching, and use what they find to go on.

## Context

A model alone cannot look things up or check its work. Research on reasoning, such as [[concepts/chain-of-thought|chain-of-thought prompting]], and research on acting were separate until they were combined in one loop.

## Canonical paper

[[sources/react|ReAct: Synergizing Reasoning and Acting in Language Models]] (Yao et al., 2022). ReAct lets a model alternate between written thoughts and actions, so that each informs the other.

## Open questions

- How should an agent notice and undo its own mistakes?

## Connections

- [[concepts/chain-of-thought]]
- [[concepts/retrieval-augmented-generation]]
- [[concepts/instruction-tuning]]
- [[sources/react]]
- [[List of NLP research areas]]
