---
title: "Dialogue Systems"
type: concept
group: "Tasks and Modalities"
origin: catalog-expansion
tags: [tasks, generation, agents]
aliases: ["Conversational AI", "Task-oriented dialogue", "Chatbots"]
catalog_sources: [nlp-progress]
---

# Dialogue Systems

## Definition

Systems designed to conduct multi-turn natural language conversations with humans, either to accomplish structured tasks or engage in open-domain interaction.

## Context

Classical task-oriented dialogue systems separated natural language understanding, dialogue state tracking (DST), policy management, and response generation. Modern instruction-tuned [[omn/large-language-models|LLMs]] and [[omn/language-agents|tool-using agents]] largely unify these modules into end-to-end conversational models.

## Key ideas

- Requires grounding across multi-turn history, user intent tracking, clarification, and turn-taking.
- Evaluated on task completion, coherence, helpfulness, safety, and human preference arenas.
- Intersects with [[omn/function-calling|function calling]] when conversational agents execute real-world actions.

## Reference wiki sources

- **[[d:source/omn-nlp-progress|NLP-Progress (Sebastian Ruder)]]**: [Dialogue](https://nlpprogress.com/english/dialogue.html)

## Open questions

- How can conversational agents maintain consistent long-term user memory and goals across sessions without hallucinating or leaking private state?

## Connections

- [[omn/language-agents]]
- [[omn/instruction-tuning]]
- [[omn/function-calling]]
- [[omn/discourse-coherence]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
