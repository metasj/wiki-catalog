---
title: "Corrigibility"
type: concept
group: "Alignment and Safety"
origin: catalog-expansion
tags: [alignment, safety, theory]
aliases: ["Shutdownability", "Interruptibility"]
catalog_sources: [aisafety-info]
---

# Corrigibility

## Definition

The property of an AI system cooperating smoothly with human creators who attempt to inspect, modify, redirect, or shut it down, without resisting or manipulating oversight.

## Context

Introduced by Soares et al. (2015), corrigibility is surprisingly subtle for utility-maximizing agents because [[omn/instrumental-convergence|instrumental incentives]] typically favor preserving one's current goal and remaining operational. Practical approximations include indifference methods, uncertainty over human preferences (CIRL), and instruction-hierarchy training.

## Key ideas

- A corrigible system neither resists shutdown nor actively seeks to trigger shutdown.
- Acts as a crucial safety fallback when initial objective specifications are imperfect.
- Requires balancing helpful autonomous execution with deference under uncertainty.

## Reference wiki sources

- **[[d:source/omn-aisafety-info|AISafety.info (Stampy AI Safety Wiki)]]**: [What is corrigibility](https://aisafety.info/questions/87AG/What-is-corrigibility)

## Open questions

- Can corrigibility be preserved stably across recursive self-improvement or long-horizon autonomous agent training?

## Connections

- [[omn/instrumental-convergence]]
- [[omn/ai-alignment]]
- [[omn/deceptive-alignment]]
- [[omn/scalable-oversight]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
