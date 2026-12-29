---
title: "Natural Language Inference"
type: concept
group: "Tasks and Modalities"
origin: catalog-expansion
tags: [tasks, nlp, evaluation]
aliases: ["NLI", "Recognizing textual entailment", "RTE"]
catalog_sources: [nlp-progress]
---

# Natural Language Inference

## Definition

Determining whether a hypothesis sentence is logically entailed by, contradicted by, or neutral with respect to a given premise sentence.

## Context

Originating as Recognizing Textual Entailment (RTE) and scaled by SNLI and MultiNLI, NLI became a core diagnostic task in [[omn/evaluation-benchmarks|GLUE]] and a practical workhorse for zero-shot classification, [[omn/factuality|hallucination detection]], and faithfulness checking in [[omn/retrieval-augmented-generation|RAG]].

## Key ideas

- Casts general semantic understanding into a 3-way entailment/contradiction/neutral classification problem.
- Revealed spurious annotation artifacts (hypothesis-only biases) that spurred adversarial benchmarking.
- NLI models frequently serve as lightweight faithfulness judges verifying whether generated claims follow from retrieved passages.

## Reference wiki sources

- **[[d:source/omn-nlp-progress|NLP-Progress (Sebastian Ruder)]]**: [Natural language inference](https://nlpprogress.com/english/natural_language_inference.html)

## Open questions

- How can NLI models handle pragmatic implicature, multi-document evidence, and genuine human disagreement on ambiguous entailments?

## Connections

- [[omn/evaluation-benchmarks]]
- [[omn/factuality]]
- [[omn/retrieval-augmented-generation]]
- [[omn/sentence-embeddings]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
