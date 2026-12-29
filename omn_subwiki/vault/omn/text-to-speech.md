---
title: "Text-to-Speech Synthesis"
type: concept
group: "Tasks and Modalities"
origin: catalog-expansion
tags: [tasks, speech, multimodal]
aliases: ["TTS", "Speech synthesis"]
catalog_sources: [jurafsky-martin-slp3]
---

# Text-to-Speech Synthesis

## Definition

The task of converting written text into natural, intelligible spoken audio waveforms.

## Context

TTS progressed from concatenative and parametric HMM synthesizers to neural acoustic models and vocoders (Tacotron, WaveNet, FastSpeech), and now to neural audio-codec language models and flow-matching architectures capable of zero-shot voice cloning and expressive prosody.

## Key ideas

- Traditional two-stage pipelines map normalized text to mel-spectrograms, then synthesize waveforms with a neural vocoder.
- Modern audio-token LLMs unify speech understanding and synthesis in a single multimodal backbone.
- Raises voice-cloning consent, watermarking, and impersonation-safety challenges.

## Reference wiki sources

- **[[d:source/omn-jurafsky-martin-slp3|Speech and Language Processing, 3rd ed. (Jurafsky & Martin)]]**: [Text-to-Speech](https://web.stanford.edu/~jurafsky/slp3/17.pdf)

## Open questions

- How can end-to-end speech-to-speech models preserve ultra-low conversational latency while maintaining controllable prosody and safety?

## Connections

- [[omn/speech-recognition]]
- [[omn/multimodal-models]]
- [[omn/natural-language-processing]]
- [[omn/Contents]]
- [[omn/union-index|Union Index]]
