---
title: "Code Language Models and Functional Execution Evaluation"
type: concept
group: "Tasks and Modalities"
origin: literature-2000-2026
year: 2021
tags: [tasks, code, evaluation]
primary_source: "https://arxiv.org/abs/2107.03374"
---

# Code Language Models and Functional Execution Evaluation

*Added from the 2021 literature gap brainstorm ([[omn/literature-2000-2026]]).*

## Definition

Pretraining language models on massive open-source code repositories and evaluating generated programs by unit-test execution (`pass@k`) rather than text overlap.

## Historical significance

Introduced Codex, HumanEval, and the unbiased `pass@k` estimator—demonstrating executable verification as a gold-standard objective that later fueled RLVR and autonomous coding agents.

## Primary literature

- [Chen et al. (2021), Evaluating Large Language Models Trained on Code, arXiv:2107.03374](https://arxiv.org/abs/2107.03374)

## Open questions

- What repository-level and long-horizon software engineering benchmarks remain resistant to memorization and test-suite gaming?

## Connections

- [[omn/evaluation-benchmarks]]
- [[omn/large-language-models]]
- [[omn/language-agents]]
- [[omn/literature-2000-2026|Literature Brainstorm (2000–2026)]]
- [[omn/union-index|Union Index]]
- [[omn/Contents]]
