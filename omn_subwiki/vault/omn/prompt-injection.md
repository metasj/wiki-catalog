---
title: "Prompt Injection and Adversarial Prompting"
type: concept
group: "Alignment and Safety"
origin: catalog-expansion
tags: [safety, security, prompting]
aliases: ["Indirect prompt injection", "Jailbreaking", "Adversarial prompting"]
catalog_sources: [prompting-guide]
---

# Prompt Injection and Adversarial Prompting

## Definition

Security attacks that craft untrusted text inputs to override a language model's system instructions, exfiltrate data, or trigger unauthorized tool actions.

## Context

Because Transformers process privileged developer instructions and untrusted user or retrieved text inside the same shared token stream, prompt injection—especially indirect injection embedded in web pages, emails, or [[omn/retrieval-augmented-generation|RAG]] documents—is a central vulnerability for [[omn/language-agents|language agents]].

## Key ideas

- Direct injection attacks system prompts via user chat; indirect injection embeds hostile instructions in external data read by an agent.
- Closely related to jailbreaking (bypassing safety refusal policies) and data exfiltration via [[omn/function-calling|tool calls]].
- Defenses combine instruction-hierarchy training, privilege separation, input/output classifiers, and capability sandboxing.

## Reference wiki sources

- **[[d:source/omn-prompting-guide|Prompt Engineering Guide (DAIR.AI)]]**: [Prompt Injection in LLMs](https://www.promptingguide.ai/prompts/adversarial-prompting/prompt-injection)

## Open questions

- Is a principled architectural separation between control plane (instructions) and data plane (untrusted content) possible inside attention-based LLMs?

## Connections

- [[omn/language-agents]]
- [[omn/function-calling]]
- [[omn/red-teaming]]
- [[omn/ai-alignment]]
- [[omn/context-engineering]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
