---
title: "AI Alignment"
type: concept
group: "Alignment and Safety"
origin: catalog-expansion
tags: [alignment, safety]
aliases: ["Alignment problem", "Value alignment"]
catalog_sources: [aisafety-info]
---

# AI Alignment

## Definition

The research field concerned with ensuring that AI systems pursue intended human goals, values, and safety constraints reliably—even as systems become more capable and autonomous.

## Context

AI alignment spans empirical [[omn/post-training|LLM post-training]] techniques ([[omn/instruction-tuning|RLHF]], Constitutional AI), [[omn/mechanistic-interpretability|interpretability]], [[omn/scalable-oversight|scalable oversight]], and theoretical analysis of [[omn/inner-and-outer-alignment|inner/outer alignment]], [[omn/reward-hacking|reward hacking]], and [[omn/deceptive-alignment|deceptive alignment]].

## Key ideas

- Separates specifying the right objective (outer alignment) from ensuring the learned model genuinely internalizes it (inner alignment).
- Includes both near-term reliability/safety (misuse, hallucination, prompt injection) and frontier autonomy risks.
- Interacts closely with [[omn/red-teaming|red teaming]], evaluations, and [[omn/ai-governance|AI governance]].

## Reference wiki sources

- **[[d:source/omn-aisafety-info|AISafety.info (Stampy AI Safety Wiki)]]**: [What is AI alignment](https://aisafety.info/questions/8EL9/What-is-AI-alignment)

## Open questions

- Which current alignment methods will remain effective if future AI systems surpass human experts at evaluating their own outputs?

## Connections

- [[omn/inner-and-outer-alignment]]
- [[omn/scalable-oversight]]
- [[omn/reward-hacking]]
- [[omn/deceptive-alignment]]
- [[omn/corrigibility]]
- [[omn/post-training]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
