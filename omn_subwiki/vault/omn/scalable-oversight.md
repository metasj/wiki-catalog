---
title: "Scalable Oversight"
type: concept
group: "Alignment and Safety"
origin: catalog-expansion
tags: [alignment, safety, evaluation]
aliases: ["Superalignment", "Weak-to-strong generalization", "AI debate"]
catalog_sources: [aisafety-info]
---

# Scalable Oversight

## Definition

Methods for enabling humans (potentially assisted by weaker or trusted AI systems) to accurately supervise, evaluate, and train AI systems on tasks too complex for unaided human verification.

## Context

Standard [[omn/instruction-tuning|RLHF]] assumes human raters can judge which model output is better. When models tackle long codebases, novel research, or subtle reasoning, human oversight breaks down—motivating approaches like AI Debate, Iterated Distillation and Amplification (IDA), Recursive Reward Modeling, and weak-to-strong generalization.

## Key ideas

- Exploits the asymmetry that verifying an argument or critique is often easier than generating the solution.
- Includes adversarial debate protocols, task decomposition, and automated prover-verifier games.
- Tested empirically via 'sandwiching' setups where non-experts supervise models more capable than themselves.

## Reference wiki sources

- **[[d:source/omn-aisafety-info|AISafety.info (Stampy AI Safety Wiki)]]**: [What is scalable oversight](https://aisafety.info/questions/8EL8/What-is-scalable-oversight)

## Open questions

- Can AI debate or prover-verifier protocols reliably prevent persuasive but flawed arguments from fooling human judges?

## Connections

- [[omn/ai-alignment]]
- [[omn/instruction-tuning]]
- [[omn/reward-hacking]]
- [[omn/red-teaming]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
