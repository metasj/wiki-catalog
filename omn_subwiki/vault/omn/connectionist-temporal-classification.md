---
title: "Connectionist Temporal Classification (CTC)"
type: concept
group: "Tasks and Modalities"
origin: literature-2000-2026
year: 2006
tags: [speech, sequence-modeling, training]
primary_source: "https://doi.org/10.1145/1143844.1143891"
---

# Connectionist Temporal Classification (CTC)

*Added from the 2006 literature gap brainstorm ([[omn/literature-2000-2026]]).*

## Definition

A sequence alignment loss using a special blank token and dynamic programming to train neural networks directly on unsegmented input-output sequence pairs of differing lengths.

## Historical significance

Eliminated forced frame-level phonetic alignments in speech recognition and handwriting OCR, paving the way for end-to-end neural ASR.

## Primary literature

- [Graves, Fernández, Gomez, & Schmidhuber (2006), Connectionist Temporal Classification: Labelling Unsegmented Sequence Data with Recurrent Neural Networks, ICML 2006](https://doi.org/10.1145/1143844.1143891)

## Open questions

- When does non-autoregressive CTC decoding beat autoregressive encoder-decoder ASR on streaming latency?

## Connections

- [[omn/speech-recognition]]
- [[omn/recurrent-neural-networks]]
- [[omn/lstm]]
- [[omn/literature-2000-2026|Literature Brainstorm (2000–2026)]]
- [[omn/union-index|Union Index]]
- [[omn/Contents]]
