---
id: nbqr8nb8fjqh1
type: list
updated: 2026-12-25
---

# List of NLP research areas

40 research areas in natural language processing, each with one paper to start from. Until Naiad has category pages, this list does their job.

All papers are ordered by date in [[List of NLP papers]].

## Representations

- **[[concepts/word-embeddings|Word Embeddings]].** Vectors that stand for words, learned so that words used in similar ways lie close together. *Start with* [[sources/word2vec|Efficient Estimation of Word Representations in Vector Space]], 2013.
- **[[concepts/contextual-embeddings|Contextual Embeddings]].** Word vectors computed from the whole sentence, so the same word gets different vectors in different uses. *Start with* [[sources/elmo|Deep contextualized word representations]], 2018.
- **[[concepts/tokenization|Tokenization]].** Splitting text into the units that a model reads, today usually pieces of words. *Start with* [[sources/subword-units|Neural Machine Translation of Rare Words with Subword Units]], 2015.
- **[[concepts/sentence-embeddings|Sentence Embeddings]].** One vector for a whole sentence, so that sentences with similar meaning lie close together. *Start with* [[sources/sentence-bert|Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks]], 2019.

## Architectures

- **[[concepts/transformer|Transformer]].** Neural architecture using self-attention layers instead of recurrence for sequence modeling. *Start with* [[sources/attention-is-all-you-need|Attention Is All You Need]], 2017.
- **[[concepts/self-attention|Self-Attention]].** Attention mechanism where each position attends to all positions in the same sequence, enabling parallel computation. *Start with* [[sources/attention-is-all-you-need|Attention Is All You Need]], 2017.
- **[[concepts/sequence-to-sequence|Sequence-to-Sequence Learning]].** Turning one sequence into another of a different length, with an encoder that reads and a decoder that writes. *Start with* [[sources/seq2seq|Sequence to Sequence Learning with Neural Networks]], 2014.
- **[[concepts/attention|Attention]].** Letting a model weigh all parts of its input each time it produces an output. *Start with* [[sources/align-and-translate|Neural Machine Translation by Jointly Learning to Align and Translate]], 2014.
- **[[concepts/positional-encoding|Positional Encoding]].** Information about word order that is added to a model which otherwise treats its input as an unordered set. *Start with* [[sources/roformer|RoFormer: Enhanced Transformer with Rotary Position Embedding]], 2021.
- **[[concepts/efficient-attention|Efficient Attention]].** Ways to lower the cost of attention, which grows with the square of the text length. *Start with* [[sources/longformer|Longformer: The Long-Document Transformer]], 2020.
- **[[concepts/mixture-of-experts|Mixture of Experts]].** Models with many specialized parts, of which only a few are used for each input. *Start with* [[sources/switch-transformers|Switch Transformers: Scaling to Trillion Parameter Models with Simple and Efficient Sparsity]], 2021.
- **[[concepts/state-space-models|State Space Models]].** Sequence models that carry a compact running state forward instead of looking back at every position. *Start with* [[sources/mamba|Mamba: Linear-Time Sequence Modeling with Selective State Spaces]], 2023.

## Training

- **[[concepts/pretraining|Pretraining]].** Unsupervised training on large text corpora before task-specific fine-tuning. *Start with* [[sources/bert-pretraining|BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding]], 2018.
- **[[concepts/language-modeling|Language Modeling]].** Predicting the next word, or a missing word, from the words around it. *Start with* [[sources/limits-of-language-modeling|Exploring the Limits of Language Modeling]], 2016.
- **[[concepts/transfer-learning|Transfer Learning]].** Reusing what a model learned on one task or body of text to do better on another. *Start with* [[sources/t5|Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer]], 2019.
- **[[concepts/in-context-learning|In-Context Learning]].** Doing a new task from instructions or a few examples in the prompt, without changing the model. *Start with* [[sources/gpt-3|Language Models are Few-Shot Learners]], 2020.
- **[[concepts/scaling-laws|Scaling Laws]].** Regular relations between the size of a model, its data and computing time, and how well it predicts. *Start with* [[sources/scaling-laws|Scaling Laws for Neural Language Models]], 2020.
- **[[concepts/parameter-efficient-tuning|Parameter-Efficient Tuning]].** Adapting a large model by training only a small number of added or chosen weights. *Start with* [[sources/lora|LoRA: Low-Rank Adaptation of Large Language Models]], 2021.
- **[[concepts/knowledge-distillation|Knowledge Distillation]].** Training a small model to imitate a larger one. *Start with* [[sources/distilbert|DistilBERT, a distilled version of BERT: smaller, faster, cheaper and lighter]], 2019.

## Generation and control

- **[[concepts/instruction-tuning|Instruction Tuning and Human Feedback]].** Training a language model to do what a person asks, using example answers and people's preferences. *Start with* [[sources/instructgpt|Training language models to follow instructions with human feedback]], 2022.
- **[[concepts/chain-of-thought|Chain-of-Thought Prompting]].** Having a model write out intermediate steps before its answer. *Start with* [[sources/chain-of-thought|Chain-of-Thought Prompting Elicits Reasoning in Large Language Models]], 2022.
- **[[concepts/text-generation|Text Generation and Decoding]].** Choosing words one after another from a model's predictions to make a text. *Start with* [[sources/neural-text-degeneration|The Curious Case of Neural Text Degeneration]], 2019.
- **[[concepts/language-agents|Language Agents and Tools]].** Language models that act in steps, for example by searching, and use what they find to go on. *Start with* [[sources/react|ReAct: Synergizing Reasoning and Acting in Language Models]], 2022.

## Tasks

- **[[concepts/machine-translation|Machine Translation]].** Translating text from one language into another automatically. *Start with* [[sources/gnmt|Google's Neural Machine Translation System: Bridging the Gap between Human and Machine Translation]], 2016.
- **[[concepts/question-answering|Question Answering]].** Answering questions in ordinary language, from a given text or from general knowledge. *Start with* [[sources/squad|SQuAD: 100,000+ Questions for Machine Comprehension of Text]], 2016.
- **[[concepts/summarization|Summarization]].** Writing a short version of a text that keeps its main points. *Start with* [[sources/pointer-generator|Get To The Point: Summarization with Pointer-Generator Networks]], 2017.
- **[[concepts/dense-retrieval|Dense Retrieval]].** Finding relevant passages by comparing learned vectors instead of matching words. *Start with* [[sources/dpr|Dense Passage Retrieval for Open-Domain Question Answering]], 2020.
- **[[concepts/retrieval-augmented-generation|Retrieval-Augmented Generation]].** Finding relevant documents first, then writing an answer based on them. *Start with* [[sources/rag|Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks]], 2020.
- **[[concepts/sentiment-analysis|Sentiment Analysis]].** Deciding whether a text expresses a positive or a negative opinion. *Start with* [[sources/thumbs-up|Thumbs up? Sentiment Classification using Machine Learning Techniques]], 2002.
- **[[concepts/named-entity-recognition|Named Entity Recognition]].** Finding the names in a text and sorting them into kinds, such as people, places and organizations. *Start with* [[sources/neural-ner|Neural Architectures for Named Entity Recognition]], 2016.
- **[[concepts/parsing|Syntactic Parsing]].** Working out the grammatical structure of a sentence. *Start with* [[sources/biaffine-parser|Deep Biaffine Attention for Neural Dependency Parsing]], 2016.
- **[[concepts/multilingual-models|Multilingual Models]].** Single models that work in many languages. *Start with* [[sources/xlm-r|Unsupervised Cross-lingual Representation Learning at Scale]], 2019.
- **[[concepts/speech-recognition|Speech Recognition]].** Turning spoken language into text. *Start with* [[sources/wav2vec-2|wav2vec 2.0: A Framework for Self-Supervised Learning of Speech Representations]], 2020.
- **[[concepts/multimodal-models|Multimodal Models]].** Models that connect language with images, sound or other media. *Start with* [[sources/clip|Learning Transferable Visual Models From Natural Language Supervision]], 2021.

## Evaluation

- **[[concepts/evaluation-benchmarks|Evaluation and Benchmarks]].** Shared tasks and scores that make it possible to compare models. *Start with* [[sources/glue|GLUE: A Multi-Task Benchmark and Analysis Platform for Natural Language Understanding]], 2018.
- **[[concepts/evaluation-metrics|Automatic Evaluation Metrics]].** Formulas that score a generated text, usually by comparing it with one written by a person. *Start with* [[sources/bertscore|BERTScore: Evaluating Text Generation with BERT]], 2019.
- **[[concepts/interpretability|Interpretability]].** Finding out what a model has learned and how it reaches its output. *Start with* [[sources/what-does-bert-look-at|What Does BERT Look At? An Analysis of BERT's Attention]], 2019.
- **[[concepts/factuality|Factuality]].** Whether the statements in a generated text are true, and supported by a source. *Start with* [[sources/truthfulqa|TruthfulQA: Measuring How Models Mimic Human Falsehoods]], 2021.

## Data and society

- **[[concepts/training-data|Training Data]].** The collections of text that models learn from, and how they are chosen, cleaned and described. *Start with* [[sources/the-pile|The Pile: An 800GB Dataset of Diverse Text for Language Modeling]], 2020.
- **[[concepts/bias|Bias and Fairness]].** Unfair patterns that models learn from text, and ways to measure and reduce them. *Start with* [[sources/debiasing-embeddings|Man is to Computer Programmer as Woman is to Homemaker? Debiasing Word Embeddings]], 2016.

## Related

- [[synthesis]]
- [[contents]]
