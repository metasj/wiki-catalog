---
id: nqq7zn7hqvj92
type: concept
created: 2026-12-25
updated: 2026-12-25
sources: ["sources/neural-ner"]
tags: [task]
derived_from: concepts/named-entity-recognition
origin: base-concepts
---
# Named Entity Recognition

![An example pipeline that finds names in a text and links them to a knowledge base.](https://commons.wikimedia.org/wiki/Special:FilePath/Entity_Linking_-_Example_of_pipeline.png?width=500)

*An example pipeline that finds names in a text and links them to a knowledge base. [[entity-linking.png|About this image]].*

## Definition

Finding the names in a text and sorting them into kinds, such as people, places and organizations.

## Context

Good systems once needed hand-made features and name lists for every language. [[omn/word-embeddings|Word embeddings]] and recurrent networks made most of that unnecessary. Names found this way can then be linked to records, as in a knowledge base.

## Canonical paper

[[sources/neural-ner|Neural Architectures for Named Entity Recognition]] (Lample et al., 2016). Its models reached top results in four languages without hand-made features or name lists.

## Open questions

- How can systems keep up with new names?

## Connections

- [[omn/word-embeddings]]
- [[omn/parsing]]
- [[omn/contextual-embeddings]]
- [[sources/neural-ner]]
- [[List of NLP research areas]]
