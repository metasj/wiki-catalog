---
id: n8pcwsqqjdq9n
type: concept
created: 2026-12-25
updated: 2026-12-25
sources: ["sources/clip"]
tags: [task, representation]
derived_from: concepts/multimodal-models
origin: base-concepts
---
# Multimodal Models

## Definition

Models that connect language with images, sound or other media.

## Context

Image systems used to learn a fixed list of labels. Captions from the web describe far more than any list, and let a model match images with free text, using the same [[omn/transformer|Transformer]] parts as language models.

## Canonical paper

[[sources/clip|Learning Transferable Visual Models From Natural Language Supervision]] (Radford et al., 2021). CLIP learned from 400 million pairs of images and texts, and could then label images it was never trained to label.

## Open questions

- Does seeing images improve how a model uses language?

## Connections

- [[omn/transformer]]
- [[omn/pretraining]]
- [[omn/speech-recognition]]
- [[sources/clip]]
- [[List of NLP research areas]]
