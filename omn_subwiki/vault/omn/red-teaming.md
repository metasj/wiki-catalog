---
title: "AI Red Teaming"
type: concept
group: "Alignment and Safety"
origin: catalog-expansion
tags: [safety, evaluation, security]
aliases: ["Adversarial evaluation", "Automated red teaming"]
catalog_sources: [aisafety-info]
---

# AI Red Teaming

## Definition

Structured adversarial testing in which human experts or automated attacker models probe an AI system to uncover safety failures, security exploits, biases, or dangerous capabilities prior to deployment.

## Context

Adapted from cybersecurity and aviation safety, AI red teaming systematically probes LLMs for jailbreaks, [[omn/prompt-injection|prompt injections]], [[omn/hallucination|hallucinations]], [[omn/bias|demographic harms]], and dual-use capabilities. Automated red teaming uses attacker LLMs to explore failure surfaces at scale.

## Key ideas

- Complements static [[omn/evaluation-benchmarks|benchmarks]] by actively searching for worst-case edge failures.
- Feeds discovered failure modes back into adversarial training, guardrails, and safety specs.
- Cannot prove the absence of vulnerabilities—only lower-bound risk and expose known failure classes.

## Reference wiki sources

- **[[d:source/omn-aisafety-info|AISafety.info (Stampy AI Safety Wiki)]]**: [How is red teaming used in AI alignment](https://aisafety.info/questions/8FJZ/How-is-red-teaming-used-in-AI-alignment)

## Open questions

- How can red-teaming protocols be standardized so results are reproducible and comparable across different frontier model labs?

## Connections

- [[omn/prompt-injection]]
- [[omn/ai-alignment]]
- [[omn/ai-governance]]
- [[omn/evaluation-benchmarks]]
- [[omn/bias]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
