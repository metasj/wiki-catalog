---
title: "Function Calling and Tool Use"
type: concept
group: "Generation and Control"
origin: catalog-expansion
tags: [agents, generation, systems]
aliases: ["Tool calling", "Structured tool use", "MCP"]
catalog_sources: [prompting-guide]
---

# Function Calling and Tool Use

## Definition

The capability of a language model to emit structured invocations of external functions, APIs, calculators, or code interpreters and incorporate returned outputs into subsequent reasoning.

## Context

Tool use bridges the gap between static parametric weights and dynamic, verifiable external computation—extending models like Toolformer and [[omn/language-agents|ReAct]] into modern structured JSON schemas and open protocols such as the Model Context Protocol (MCP).

## Key ideas

- Offloads precise arithmetic, database queries, web search, and code execution to deterministic tools.
- Constrained decoding or fine-tuning ensures syntactically valid schemas and arguments.
- Expands security surface area, making [[omn/prompt-injection|prompt injection]] and least-privilege sandboxing critical.

## Reference wiki sources

- **[[d:source/omn-prompting-guide|Prompt Engineering Guide (DAIR.AI)]]**: [Function Calling in AI Agents](https://www.promptingguide.ai/agents/function-calling)

## Open questions

- How should agents dynamically discover, compose, and verify permissions across hundreds of external tools without bloating context windows?

## Connections

- [[omn/language-agents]]
- [[omn/context-engineering]]
- [[omn/prompt-injection]]
- [[omn/dialogue-systems]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
