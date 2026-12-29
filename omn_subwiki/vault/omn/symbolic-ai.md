---
title: "Symbolic AI and Reasoning"
type: concept
group: "Foundations and Theory"
origin: catalog-expansion
tags: [foundations, history, reasoning]
aliases: ["GOFAI", "Symbolic reasoning", "Expert systems", "Neuro-symbolic AI"]
catalog_sources: [pathmind-ai-wiki]
---

# Symbolic AI and Reasoning

## Definition

Artificial intelligence approaches that represent knowledge explicitly using human-readable symbols, logic, ontologies, and formal inference rules.

## Context

Dominating AI from the 1956 Dartmouth workshop through the 1980s expert-systems era ('Good Old-Fashioned AI'), symbolic systems excelled at exact deduction, search, and formal verification but struggled with noisy perception and brittle manual knowledge engineering. Modern neuro-symbolic systems pair [[omn/large-language-models|LLMs]] with theorem provers (Lean), SAT/SMT solvers, and compilers.

## Key ideas

- Provides exact compositional generalization, sound deduction, and transparent proof traces.
- Knowledge acquisition bottleneck and brittleness triggered the [[omn/ai-winter|AI winters]].
- Neuro-symbolic hybrids combine neural intuition with symbolic verifiers for math and code.

## Reference wiki sources

- **[[d:source/omn-pathmind-ai-wiki|Pathmind Artificial Intelligence Wiki]]**: [Symbolic Reasoning](https://wiki.pathmind.com/symbolic-reasoning)

## Open questions

- What is the cleanest interface between neural language models and formal symbolic verifiers like Lean 4?

## Connections

- [[omn/ai-winter]]
- [[omn/natural-language-processing]]
- [[omn/function-calling]]
- [[omn/tree-of-thoughts]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
