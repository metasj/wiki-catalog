---
id: nqcnj5jk6bdgc
type: concept
created: 2026-12-25
updated: 2026-12-25
sources: ["sources/wav2vec-2", "sources/whisper"]
tags: [task]
---

# Speech Recognition

![The architecture of Whisper, a speech recognition model.](https://commons.wikimedia.org/wiki/Special:FilePath/OpenAI_Whisper_architecture.png?width=500)

*The architecture of Whisper, a speech recognition model. [[whisper-architecture.png|About this image]].*

## Definition

Turning spoken language into text.

## Context

Good systems needed many hours of transcribed speech. Learning first from audio alone, much like [[concepts/pretraining|pretraining]] on text, cut that need sharply. Another route uses very large amounts of roughly matching audio and text from the web.

## Canonical paper

[[sources/wav2vec-2|wav2vec 2.0: A Framework for Self-Supervised Learning of Speech Representations]] (Baevski et al., 2020). With one hour of labeled speech it beat earlier systems that used a hundred times more.

## Open questions

- How well do these systems serve accents and languages that are rare in their data?

## Connections

- [[concepts/pretraining]]
- [[concepts/language-modeling]]
- [[concepts/multimodal-models]]
- [[sources/wav2vec-2]]
- [[sources/whisper]]
- [[List of NLP research areas]]
