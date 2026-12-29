---
title: "Monte Carlo Tree Search (UCT)"
type: concept
group: "Generation and Control"
origin: literature-2000-2026
year: 2006
tags: [search, rl, reasoning]
primary_source: "https://doi.org/10.1007/11871842_29"
---

# Monte Carlo Tree Search (UCT)

*Added from the 2006 literature gap brainstorm ([[omn/literature-2000-2026]]).*

## Definition

A best-first asymmetric tree search algorithm that balances exploration and exploitation via Upper Confidence Bounds applied to Trees (UCT) combined with random or learned rollouts.

## Historical significance

Transformed computer Go, powered AlphaGo and AlphaZero, and now underpins verifier-guided test-time search in math and coding LLMs.

## Primary literature

- [Kocsis & Szepesvári (2006), Bandit Based Monte-Carlo Planning, ECML 2006](https://doi.org/10.1007/11871842_29)

## Open questions

- When does MCTS over LLM reasoning steps outperform simpler parallel best-of-N sampling at fixed inference compute?

## Connections

- [[omn/tree-of-thoughts]]
- [[omn/reinforcement-learning]]
- [[omn/beam-search]]
- [[omn/literature-2000-2026|Literature Brainstorm (2000–2026)]]
- [[omn/union-index|Union Index]]
- [[omn/Contents]]
