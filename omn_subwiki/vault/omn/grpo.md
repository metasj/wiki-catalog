---
title: "Group Relative Policy Optimization"
type: concept
group: "Training and Optimization"
origin: catalog-expansion
tags: [training, rl, post-training, reasoning]
aliases: ["GRPO"]
catalog_sources: [hf-llm-course]
---

# Group Relative Policy Optimization

## Definition

A critic-free policy-gradient reinforcement learning algorithm that estimates token advantages by normalizing rewards across a group of sampled completions for the same prompt.

## Context

Introduced in DeepSeekMath (Shao et al., 2024) and scaled to reasoning models in DeepSeek-R1 (2025), GRPO removes the separate value-network critic required by PPO, cutting RL memory roughly in half while working cleanly with verifiable rule-based rewards in mathematics and code.

## Key ideas

- Samples a group of `G` responses per prompt and normalizes each response's reward against the group mean and standard deviation.
- Retains clipped surrogate updates and KL regularization against a reference policy.
- Enabled widespread open-source replication of reinforcement-learned chain-of-thought reasoning.

## Reference wiki sources

- **[[d:source/omn-hf-llm-course|Hugging Face LLM & NLP Course]]**: [Advanced Understanding of GRPO in DeepSeekMath](https://huggingface.co/learn/llm-course/chapter12/3b)

## Open questions

- How do length-bias and entropy-collapse pathologies in GRPO affect open-ended tasks without deterministic verifiers?

## Connections

- [[omn/policy-gradient-methods]]
- [[omn/post-training]]
- [[omn/reinforcement-learning]]
- [[omn/chain-of-thought]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
