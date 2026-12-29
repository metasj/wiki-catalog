---
title: "omn — Language Models, NLP, Machine Learning & AI Research Subwiki"
kind: view
language: en
tags: [omn, ai, ml, nlp, llm, subwiki]
---

# omn/ — Language Models & AI/ML/NLP Research Subwiki

> [!infobox] omn/ Subwiki Proposal
> Base wiki: `naiad.newpedia.net`
> Superset of: `concepts/` (all 40 base NLP articles preserved under `omn/`)
> Concept articles: 217 (40 base + 96 catalog + 81 literature 2000–2026)
> Surveyed wikis: 12 reference works ([[d:omn-wiki-catalog]])
> Union Index size: 3,523 unique terms (164 overlap clusters, 339 aliases)

**`omn/`** is a proposed research subwiki for `naiad.newpedia.net` providing a comprehensive, cross-linked conceptual backbone for **language models, natural language processing, machine learning, mechanistic interpretability, and AI alignment**. It is a strict superset of the base wiki's 40 `concepts/` pages, built through a reproducible six-step iterative pipeline.

## Entry points

- **[[omn/Contents|Complete Contents (217 concept articles)]]** — Browse every article grouped across 9 topical domains.
- **[[omn/wiki-catalog|Catalog of 12 AI, ML & NLP Wikis]]** (backed by [[d:omn-wiki-catalog]]) — Encyclopedias, glossaries, open textbooks, task trackers, and specialist safety/interpretability wikis surveyed to seed `omn/`.
- **[[omn/catalog-selections|Step 2 Curated Selections (120 articles)]]** — 10 high-level articles chosen per cataloged wiki (80.0% brand-new pages; 20 base `concepts/` pages enriched).
- **[[omn/union-index|Union Index (3,523 terms)]]** & **[[omn/alias-clusters|Alias Clusters (164 clusters)]]** — Every article and section title across all 12 wikis plus the 2000–2026 literature additions, with direct source URLs and canonical alias resolution.
- **[[omn/literature-2000-2026|Literature Expansion (2000–2026)]]** — 81 landmark topics missing from surveyed wikis across every year from 2000 to 2026, each with a primary citation and dedicated short summary page.

## Core domains

- **Foundations & Theory:** [[omn/machine-learning|Machine Learning]] · [[omn/deep-learning|Deep Learning]] · [[omn/natural-language-processing|NLP]] · [[omn/large-language-models|Large Language Models]] · [[omn/double-descent|Double Descent]]
- **Representations:** [[omn/word-embeddings|Word Embeddings]] · [[omn/contextual-embeddings|Contextual Embeddings]] · [[omn/tokenization|Tokenization]] · [[omn/byte-pair-encoding|BPE]] · [[omn/neural-probabilistic-language-models|Neural Probabilistic LMs]]
- **Architectures:** [[omn/transformer|Transformer]] · [[omn/self-attention|Self-Attention]] · [[omn/mixture-of-experts|Mixture of Experts]] · [[omn/state-space-models|State Space Models]] · [[omn/multi-head-latent-attention|MLA]] · [[omn/large-language-diffusion-models|LLaDA Diffusion LMs]]
- **Training & Post-Training:** [[omn/pretraining|Pretraining]] · [[omn/scaling-laws|Scaling Laws]] · [[omn/post-training|Post-Training]] · [[omn/direct-preference-optimization|DPO]] · [[omn/grpo|GRPO]] · [[omn/rlvr-reasoning-emergence|RLVR]]
- **Generation, Search & Agents:** [[omn/chain-of-thought|Chain of Thought]] · [[omn/test-time-compute-scaling|Test-Time Scaling]] · [[omn/language-agents|Language Agents]] · [[omn/context-engineering|Context Engineering]] · [[omn/tool-verified-test-time-rl|Tool-Verified TTRL]]
- **Evaluation & Interpretability:** [[omn/interpretability|Interpretability]] · [[omn/mechanistic-interpretability|Mechanistic Interpretability]] · [[omn/superposition|Superposition]] · [[omn/sparse-autoencoder-dictionary-learning|Scaled SAEs]] · [[omn/conformal-test-time-llm-reasoning|Conformal Reasoning]]
- **Alignment & Safety:** [[omn/ai-alignment|AI Alignment]] · [[omn/scalable-oversight|Scalable Oversight]] · [[omn/reward-hacking|Reward Hacking]] · [[omn/deceptive-alignment|Deceptive Alignment]] · [[omn/prompt-injection|Prompt Injection]] · [[omn/ai-governance|AI Governance]]

## Iteration log & architecture notes

1. **Superset preservation:** All 40 original `concepts/<slug>` pages from `naiad.newpedia.net` are preserved verbatim at `omn/<slug>` with `derived_from: concepts/<slug>` frontmatter and internal links re-pointed to `omn/<slug>`.
2. **Naiad `FORMAT.md` compliance:** Uses YAML frontmatter, Obsidian callout infoboxes (`> [!infobox]`), typed `/d/` datasets (`d/omn-wiki-catalog`, `d/omn-union-index`), and `d/source/omn-*` provenance records.
3. **Next iterations:** Expand high-centrality multi-wiki redlinks from [[omn/union-index]] (e.g., attention variants, probabilistic graphical models, evaluation harnesses), add paper-level `sources/` pages for the 2000–2026 citations, and wire `omn/` into `naiad.newpedia.net` via `naiad import` or `?raw` `PUT`.
