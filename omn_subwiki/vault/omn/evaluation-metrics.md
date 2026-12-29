---
id: nz9s0wm6nazwh
type: concept
created: 2026-12-25
updated: 2026-12-25
sources: ["sources/bertscore"]
tags: [evaluation, generation]
derived_from: concepts/evaluation-metrics
origin: base-concepts
catalog_sources: [pathmind-ai-wiki]
---
# Automatic Evaluation Metrics

## Definition

Formulas that score a generated text, usually by comparing it with one written by a person.

## Context

Asking people to judge every output is slow. Counting shared words is quick but penalizes good paraphrases. Comparing [[omn/contextual-embeddings|contextual embeddings]] instead of exact words agrees better with people's judgment.

## Canonical paper

[[sources/bertscore|BERTScore: Evaluating Text Generation with BERT]] (Zhang et al., 2019). BERTScore matches the words of two texts by meaning, and was tested on the outputs of 363 systems.

## Open questions

- Can a model be trusted to judge the output of other models?

## Perspectives from cataloged wikis

- **[[d:source/omn-pathmind-ai-wiki|Pathmind Artificial Intelligence Wiki]]** — [Accuracy Precision Recall F1](https://wiki.pathmind.com/accuracy-precision-recall-f1): Connects confusion-matrix classification metrics (accuracy, precision, recall, F1) and class-imbalance caveats to broader NLP evaluation.

## Connections

- [[omn/machine-translation]]
- [[omn/summarization]]
- [[omn/evaluation-benchmarks]]
- [[omn/text-generation]]
- [[sources/bertscore]]
- [[List of NLP research areas]]
