---
title: "Context Engineering"
type: concept
group: "Generation and Control"
origin: catalog-expansion
tags: [agents, prompting, systems]
aliases: ["Context management", "Prompt architecture"]
catalog_sources: [prompting-guide]
---

# Context Engineering

## Definition

The systematic design and dynamic assembly of everything placed into a language model's context window—instructions, retrieved documents, tool definitions, memory, and state—to maximize reliability.

## Context

Evolving beyond single-turn prompt wording, context engineering addresses how multi-step [[omn/language-agents|language agents]] manage finite attention budgets, avoid 'lost in the middle' degradation, compact long tool trajectories, and combine [[omn/retrieval-augmented-generation|RAG]] with scratchpads and persistent memory.

## Key ideas

- Treats the context window as a scarce working memory whose signal-to-noise ratio governs accuracy.
- Techniques include dynamic retrieval, trajectory compaction/summarization, isolated subagent contexts, and prompt caching.
- Interacts closely with [[omn/llm-inference|KV-cache prefix reuse]] for latency and cost.

## Reference wiki sources

- **[[d:source/omn-prompting-guide|Prompt Engineering Guide (DAIR.AI)]]**: [Why Context Engineering?](https://www.promptingguide.ai/agents/context-engineering)

## Open questions

- As effective context lengths reach millions of tokens, what balance between long-context attention and explicit retrieval/compaction yields highest reliability?

## Connections

- [[omn/language-agents]]
- [[omn/retrieval-augmented-generation]]
- [[omn/function-calling]]
- [[omn/zero-shot-prompting]]
- [[omn/llm-inference]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
