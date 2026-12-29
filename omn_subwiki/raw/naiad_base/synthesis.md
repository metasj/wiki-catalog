---
id: nk8p4z4egxeva
type: synthesis
updated: 2026-12-25
source_count: 46
---

# Synthesis

## Thesis

Modern NLP shifted from recurrent architectures to **Transformers** ([[concepts/transformer]]), with [[concepts/self-attention]] as the core mechanism. [[concepts/pretraining]] on large corpora (BERT) then fine-tuning dominated downstream task adaptation. Since GPT-3, prompting and [[concepts/instruction-tuning]] have taken over much of that role.

## How the areas connect

1. **Words became vectors.** [[concepts/word-embeddings]] gave each word one vector, [[concepts/contextual-embeddings]] gave it one for each use, and [[concepts/sentence-embeddings]] made whole sentences searchable.
2. **Translation drove the architecture.** [[concepts/sequence-to-sequence]] led to [[concepts/attention]], and then to the Transformer. All three were first shown on [[concepts/machine-translation]].
3. **Training was split in two.** A model first learns from plain text by [[concepts/language-modeling]], and is then adapted by [[concepts/transfer-learning]] or simply prompted ([[concepts/in-context-learning]]).
4. **Size became a method, and cost its limit.** [[concepts/scaling-laws]] made large runs predictable. [[concepts/efficient-attention]], [[concepts/mixture-of-experts]], [[concepts/state-space-models]], [[concepts/knowledge-distillation]] and [[concepts/parameter-efficient-tuning]] each lower the cost somewhere else.
5. **Separate tasks joined up.** [[concepts/named-entity-recognition]], [[concepts/parsing]] and [[concepts/sentiment-analysis]] once had systems of their own. One pretrained model can now do all three, and the same methods reach [[concepts/speech-recognition]] and [[concepts/multimodal-models]].
6. **Trust became the open problem.** [[concepts/factuality]], [[concepts/bias]], [[concepts/interpretability]] and [[concepts/training-data]] ask what a model says, why, and from which sources. [[concepts/retrieval-augmented-generation]] is one partial answer.

## Related

- [[List of NLP research areas]]
- [[List of NLP papers]]
- [[contradictions]]
- [[sources/attention-is-all-you-need]]
- [[sources/bert-pretraining]]
