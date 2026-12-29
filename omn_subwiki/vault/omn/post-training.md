---
title: "Post-Training of Language Models"
type: concept
group: "Training and Optimization"
origin: catalog-expansion
tags: [training, post-training, alignment]
aliases: ["LLM post-training", "Alignment tuning"]
catalog_sources: [jurafsky-martin-slp3]
---

# Post-Training of Language Models

## Definition

The set of training stages applied after base pretraining—including supervised fine-tuning, preference optimization, and reinforcement learning—to turn a raw next-token predictor into a helpful, reliable, and safe assistant or reasoning system.

## Context

While [[omn/pretraining|pretraining]] builds broad world knowledge and linguistic fluency, post-training shapes conversational behavior, refusal boundaries, tool use, and extended chain-of-thought reasoning. Modern pipelines combine SFT, [[omn/instruction-tuning|RLHF]], Direct Preference Optimization (DPO), and verifiable-reward RL such as [[omn/grpo|GRPO]].

## Key ideas

- Consumes a small fraction of pretraining compute yet dramatically determines usability and safety.
- Includes preference learning from human or AI feedback (RLHF/RLAIF/DPO) and RL with verifiable rewards (RLVR).
- Can inadvertently introduce sycophancy, mode collapse, or reduced calibration if reward signals are narrow.

## Reference wiki sources

- **[[d:source/omn-jurafsky-martin-slp3|Speech and Language Processing, 3rd ed. (Jurafsky & Martin)]]**: [Post-training](https://web.stanford.edu/~jurafsky/slp3/8.pdf)

## Open questions

- Does post-training primarily elicit latent capabilities already acquired in pretraining, or can RL post-training synthesize genuinely novel reasoning strategies?

## Connections

- [[omn/pretraining]]
- [[omn/fine-tuning]]
- [[omn/instruction-tuning]]
- [[omn/grpo]]
- [[omn/ai-alignment]]
- [[omn/reward-hacking]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
