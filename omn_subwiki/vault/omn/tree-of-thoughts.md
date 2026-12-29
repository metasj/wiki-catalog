---
title: "Tree of Thoughts"
type: concept
group: "Generation and Control"
origin: catalog-expansion
tags: [generation, reasoning, search]
aliases: ["ToT", "Deliberate problem solving with LLMs"]
catalog_sources: [prompting-guide]
---

# Tree of Thoughts

## Definition

A prompting and inference-time search framework that explores a branching tree of intermediate reasoning steps with self-evaluation and backtracking.

## Context

Proposed by Yao et al. (2023), Tree of Thoughts generalizes linear [[omn/chain-of-thought|chain-of-thought]] prompting by pairing an LLM thought generator with BFS/DFS search and heuristic state evaluators—foreshadowing broader test-time compute scaling.

## Key ideas

- Treats intermediate coherent 'thoughts' as nodes in a search space rather than sampling a single irreversible trajectory.
- Enables lookahead and backtracking on planning, puzzle, and creative writing tasks.
- Trades higher inference token budget for substantially higher solve rates on combinatorial problems.

## Reference wiki sources

- **[[d:source/omn-prompting-guide|Prompt Engineering Guide (DAIR.AI)]]**: [Tree of Thoughts (ToT)](https://www.promptingguide.ai/techniques/tot)

## Open questions

- Does explicit external tree search beat internalized RL-trained backtracking inside single long chain-of-thought models?

## Connections

- [[omn/chain-of-thought]]
- [[omn/self-consistency]]
- [[omn/beam-search]]
- [[omn/language-agents]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
