---
id: nd11cwnd437m0
---
# Wiki Index — Research

NLP paper notes compounding into entity and concept pages.

## Overview

| Page | Summary |
|------|---------|
| [[synthesis]] | Transformer lineage across papers |
| [[contradictions]] | Conflicting claims ledger |
| [[List of NLP research areas]] | All areas by group, each with a canonical paper |
| [[List of NLP papers]] | All papers by date |
| [[comments]] | How to comment and suggest changes, with examples |
| [[log]] | What was added, and when |

## Entities

| Page | Summary |
|------|---------|
| [[entities/google-research]] | Authors of Transformer and BERT papers |
| [[entities/openai]] | Research company behind the GPT models and the first widely cited scaling laws. |
| [[entities/stanford]] | University in California, behind the SQuAD question set and much other work in the field. |
| [[entities/allen-institute-for-ai]] | Nonprofit research institute in Seattle, behind ELMo. |
| [[entities/hugging-face]] | Company behind widely used open libraries and model hosting, and behind DistilBERT. |
| [[entities/meta-ai]] | The research group of Meta, called Facebook AI Research when these papers appeared. |
| [[entities/google-deepmind]] | Research company in London, called DeepMind when these papers appeared. |
| [[entities/eleutherai]] | Open research group that began as a volunteer community, behind the Pile. |

## Concepts

### Representations

| Page | Summary |
|------|---------|
| [[concepts/word-embeddings]] | Vectors that stand for words, learned so that words used in similar ways lie close together. |
| [[concepts/contextual-embeddings]] | Word vectors computed from the whole sentence, so the same word gets different vectors in different uses. |
| [[concepts/tokenization]] | Splitting text into the units that a model reads, today usually pieces of words. |
| [[concepts/sentence-embeddings]] | One vector for a whole sentence, so that sentences with similar meaning lie close together. |

### Architectures

| Page | Summary |
|------|---------|
| [[concepts/transformer]] | Self-attention sequence architecture |
| [[concepts/self-attention]] | Attention mechanism without recurrence |
| [[concepts/sequence-to-sequence]] | Turning one sequence into another of a different length, with an encoder that reads and a decoder that writes. |
| [[concepts/attention]] | Letting a model weigh all parts of its input each time it produces an output. |
| [[concepts/positional-encoding]] | Information about word order that is added to a model which otherwise treats its input as an unordered set. |
| [[concepts/efficient-attention]] | Ways to lower the cost of attention, which grows with the square of the text length. |
| [[concepts/mixture-of-experts]] | Models with many specialized parts, of which only a few are used for each input. |
| [[concepts/state-space-models]] | Sequence models that carry a compact running state forward instead of looking back at every position. |

### Training

| Page | Summary |
|------|---------|
| [[concepts/pretraining]] | Unsupervised pre-train then fine-tune |
| [[concepts/language-modeling]] | Predicting the next word, or a missing word, from the words around it. |
| [[concepts/transfer-learning]] | Reusing what a model learned on one task or body of text to do better on another. |
| [[concepts/in-context-learning]] | Doing a new task from instructions or a few examples in the prompt, without changing the model. |
| [[concepts/scaling-laws]] | Regular relations between the size of a model, its data and computing time, and how well it predicts. |
| [[concepts/parameter-efficient-tuning]] | Adapting a large model by training only a small number of added or chosen weights. |
| [[concepts/knowledge-distillation]] | Training a small model to imitate a larger one. |

### Generation and control

| Page | Summary |
|------|---------|
| [[concepts/instruction-tuning]] | Training a language model to do what a person asks, using example answers and people's preferences. |
| [[concepts/chain-of-thought]] | Having a model write out intermediate steps before its answer. |
| [[concepts/text-generation]] | Choosing words one after another from a model's predictions to make a text. |
| [[concepts/language-agents]] | Language models that act in steps, for example by searching, and use what they find to go on. |

### Tasks

| Page | Summary |
|------|---------|
| [[concepts/machine-translation]] | Translating text from one language into another automatically. |
| [[concepts/question-answering]] | Answering questions in ordinary language, from a given text or from general knowledge. |
| [[concepts/summarization]] | Writing a short version of a text that keeps its main points. |
| [[concepts/dense-retrieval]] | Finding relevant passages by comparing learned vectors instead of matching words. |
| [[concepts/retrieval-augmented-generation]] | Finding relevant documents first, then writing an answer based on them. |
| [[concepts/sentiment-analysis]] | Deciding whether a text expresses a positive or a negative opinion. |
| [[concepts/named-entity-recognition]] | Finding the names in a text and sorting them into kinds, such as people, places and organizations. |
| [[concepts/parsing]] | Working out the grammatical structure of a sentence. |
| [[concepts/multilingual-models]] | Single models that work in many languages. |
| [[concepts/speech-recognition]] | Turning spoken language into text. |
| [[concepts/multimodal-models]] | Models that connect language with images, sound or other media. |

### Evaluation

| Page | Summary |
|------|---------|
| [[concepts/evaluation-benchmarks]] | Shared tasks and scores that make it possible to compare models. |
| [[concepts/evaluation-metrics]] | Formulas that score a generated text, usually by comparing it with one written by a person. |
| [[concepts/interpretability]] | Finding out what a model has learned and how it reaches its output. |
| [[concepts/factuality]] | Whether the statements in a generated text are true, and supported by a source. |

### Data and society

| Page | Summary |
|------|---------|
| [[concepts/training-data]] | The collections of text that models learn from, and how they are chosen, cleaned and described. |
| [[concepts/bias]] | Unfair patterns that models learn from text, and ways to measure and reduce them. |

## Sources

| Page | Summary | Raw file |
|------|---------|----------|
| [[sources/word2vec]] | Efficient Estimation of Word Representations in Vector Space, Mikolov et al. 2013 | [[raw/word2vec]] |
| [[sources/elmo]] | Deep contextualized word representations, Peters et al. 2018 | [[raw/elmo]] |
| [[sources/subword-units]] | Neural Machine Translation of Rare Words with Subword Units, Sennrich et al. 2015 | [[raw/subword-units]] |
| [[sources/seq2seq]] | Sequence to Sequence Learning with Neural Networks, Sutskever et al. 2014 | [[raw/seq2seq]] |
| [[sources/align-and-translate]] | Neural Machine Translation by Jointly Learning to Align and Translate, Bahdanau et al. 2014 | [[raw/align-and-translate]] |
| [[sources/roformer]] | RoFormer: Enhanced Transformer with Rotary Position Embedding, Su et al. 2021 | [[raw/roformer]] |
| [[sources/limits-of-language-modeling]] | Exploring the Limits of Language Modeling, Jozefowicz et al. 2016 | [[raw/limits-of-language-modeling]] |
| [[sources/t5]] | Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer, Raffel et al. 2019 | [[raw/t5]] |
| [[sources/gpt-3]] | Language Models are Few-Shot Learners, Brown et al. 2020 | [[raw/gpt-3]] |
| [[sources/scaling-laws]] | Scaling Laws for Neural Language Models, Kaplan et al. 2020 | [[raw/scaling-laws]] |
| [[sources/chinchilla]] | Training Compute-Optimal Large Language Models, Hoffmann et al. 2022 | [[raw/chinchilla]] |
| [[sources/lora]] | LoRA: Low-Rank Adaptation of Large Language Models, Hu et al. 2021 | [[raw/lora]] |
| [[sources/distilbert]] | DistilBERT, a distilled version of BERT: smaller, faster, cheaper and lighter, Sanh et al. 2019 | [[raw/distilbert]] |
| [[sources/gnmt]] | Google's Neural Machine Translation System: Bridging the Gap between Human and Machine Translation, Wu et al. 2016 | [[raw/gnmt]] |
| [[sources/squad]] | SQuAD: 100,000+ Questions for Machine Comprehension of Text, Rajpurkar et al. 2016 | [[raw/squad]] |
| [[sources/glue]] | GLUE: A Multi-Task Benchmark and Analysis Platform for Natural Language Understanding, Wang et al. 2018 | [[raw/glue]] |
| [[sources/pointer-generator]] | Get To The Point: Summarization with Pointer-Generator Networks, See et al. 2017 | [[raw/pointer-generator]] |
| [[sources/sentence-bert]] | Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks, Reimers and Gurevych 2019 | [[raw/sentence-bert]] |
| [[sources/longformer]] | Longformer: The Long-Document Transformer, Beltagy et al. 2020 | [[raw/longformer]] |
| [[sources/flashattention]] | FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness, Dao et al. 2022 | [[raw/flashattention]] |
| [[sources/switch-transformers]] | Switch Transformers: Scaling to Trillion Parameter Models with Simple and Efficient Sparsity, Fedus et al. 2021 | [[raw/switch-transformers]] |
| [[sources/mamba]] | Mamba: Linear-Time Sequence Modeling with Selective State Spaces, Gu and Dao 2023 | [[raw/mamba]] |
| [[sources/instructgpt]] | Training language models to follow instructions with human feedback, Ouyang et al. 2022 | [[raw/instructgpt]] |
| [[sources/chain-of-thought]] | Chain-of-Thought Prompting Elicits Reasoning in Large Language Models, Wei et al. 2022 | [[raw/chain-of-thought]] |
| [[sources/neural-text-degeneration]] | The Curious Case of Neural Text Degeneration, Holtzman et al. 2019 | [[raw/neural-text-degeneration]] |
| [[sources/react]] | ReAct: Synergizing Reasoning and Acting in Language Models, Yao et al. 2022 | [[raw/react]] |
| [[sources/dpr]] | Dense Passage Retrieval for Open-Domain Question Answering, Karpukhin et al. 2020 | [[raw/dpr]] |
| [[sources/rag]] | Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks, Lewis et al. 2020 | [[raw/rag]] |
| [[sources/thumbs-up]] | Thumbs up? Sentiment Classification using Machine Learning Techniques, Pang et al. 2002 | [[raw/thumbs-up]] |
| [[sources/neural-ner]] | Neural Architectures for Named Entity Recognition, Lample et al. 2016 | [[raw/neural-ner]] |
| [[sources/biaffine-parser]] | Deep Biaffine Attention for Neural Dependency Parsing, Dozat and Manning 2016 | [[raw/biaffine-parser]] |
| [[sources/xlm-r]] | Unsupervised Cross-lingual Representation Learning at Scale, Conneau et al. 2019 | [[raw/xlm-r]] |
| [[sources/wav2vec-2]] | wav2vec 2.0: A Framework for Self-Supervised Learning of Speech Representations, Baevski et al. 2020 | [[raw/wav2vec-2]] |
| [[sources/whisper]] | Robust Speech Recognition via Large-Scale Weak Supervision, Radford et al. 2022 | [[raw/whisper]] |
| [[sources/clip]] | Learning Transferable Visual Models From Natural Language Supervision, Radford et al. 2021 | [[raw/clip]] |
| [[sources/bertscore]] | BERTScore: Evaluating Text Generation with BERT, Zhang et al. 2019 | [[raw/bertscore]] |
| [[sources/what-does-bert-look-at]] | What Does BERT Look At? An Analysis of BERT's Attention, Clark et al. 2019 | [[raw/what-does-bert-look-at]] |
| [[sources/attention-is-not-explanation]] | Attention is not Explanation, Jain and Wallace 2019 | [[raw/attention-is-not-explanation]] |
| [[sources/attention-is-not-not-explanation]] | Attention is not not Explanation, Wiegreffe and Pinter 2019 | [[raw/attention-is-not-not-explanation]] |
| [[sources/truthfulqa]] | TruthfulQA: Measuring How Models Mimic Human Falsehoods, Lin et al. 2021 | [[raw/truthfulqa]] |
| [[sources/the-pile]] | The Pile: An 800GB Dataset of Diverse Text for Language Modeling, Gao et al. 2020 | [[raw/the-pile]] |
| [[sources/debiasing-embeddings]] | Man is to Computer Programmer as Woman is to Homemaker? Debiasing Word Embeddings, Bolukbasi et al. 2016 | [[raw/debiasing-embeddings]] |
| [[sources/emergent-abilities]] | Emergent Abilities of Large Language Models, Wei et al. 2022 | [[raw/emergent-abilities]] |
| [[sources/emergent-mirage]] | Are Emergent Abilities of Large Language Models a Mirage?, Schaeffer et al. 2023 | [[raw/emergent-mirage]] |
| [[sources/attention-is-all-you-need]] | Original Transformer paper | [[raw/attention-is-all-you-need]] |
| [[sources/bert-pretraining]] | BERT pre-training approach | [[raw/bert-pretraining]] |

## Answers

| Page | Summary |
|------|---------|
| | |
