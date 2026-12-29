---
id: nz9s0wm6nazwh
type: concept
created: 2026-12-25
updated: 2026-12-25
sources: ["sources/bertscore"]
tags: [evaluation, generation]
---

# Automatic Evaluation Metrics

## Definition

Formulas that score a generated text, usually by comparing it with one written by a person.

## Context

Asking people to judge every output is slow. Counting shared words is quick but penalizes good paraphrases. Comparing [[concepts/contextual-embeddings|contextual embeddings]] instead of exact words agrees better with people's judgment.

## Canonical paper

[[sources/bertscore|BERTScore: Evaluating Text Generation with BERT]] (Zhang et al., 2019). BERTScore matches the words of two texts by meaning, and was tested on the outputs of 363 systems.

## Open questions

- Can a model be trusted to judge the output of other models?

## Connections

- [[concepts/machine-translation]]
- [[concepts/summarization]]
- [[concepts/evaluation-benchmarks]]
- [[concepts/text-generation]]
- [[sources/bertscore]]
- [[List of NLP research areas]]
