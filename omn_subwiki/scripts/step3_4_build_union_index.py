#!/usr/bin/env python3
"""Steps 3 & 4: Build the Union Index of all article/section titles across all
cataloged wikis (plus base concepts/ and, when present, Step 5 literature topics),
with direct source links per wiki, and annotate topical-overlap clusters so every
non-canonical member is marked as an alias for its main article title."""

import json
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path("/home/antigravity/metasj/wiki-catalog/omn_subwiki")
RAW = ROOT / "raw"
VAULT = ROOT / "vault"

WIKI_SHORT = {
    "base-concepts": "base",
    "wikipedia-ai": "WP",
    "scholarpedia-ml": "Scholarpedia",
    "google-ml-glossary": "GoogleML",
    "ml-glossary": "MLGlossary",
    "hf-llm-course": "HF-Course",
    "d2l": "D2L",
    "jurafsky-martin-slp3": "SLP3",
    "nlp-progress": "NLP-Progress",
    "prompting-guide": "PromptGuide",
    "pathmind-ai-wiki": "Pathmind",
    "neel-mech-interp": "MechInterp",
    "aisafety-info": "AISafety",
    "literature-2000-2026": "Lit",
}

# Explicit topical cluster rules: (canonical_title, omn_slug_or_None, list_of_regex_patterns)
# Any index term matching a pattern joins that cluster; all non-canonical members are
# explicitly annotated as aliases for the main article title.
CANONICAL_CLUSTERS = [
    ("Artificial Intelligence", None, [
        r"^artificial intelligence(\s*\(ai\))?$", r"^ai$", r"^define artificial intelligence ai$",
        r"^ai vs\.? machine learning vs\.? deep learning$", r"^what is intelligence$",
    ]),
    ("Artificial General Intelligence", None, [
        r"^artificial general intelligence(\s*\(agi\))?$", r"^agi$", r"^strong ai",
        r"^what is artificial general intelligence", r"^human[- ]level ai$",
        r"^general intelligence$",
    ]),
    ("Superintelligence", None, [
        r"^superintelligence$", r"^artificial superintelligence(\s*\(asi\))?$",
        r"^what is superintelligence$", r"^implications of superintelligence$",
    ]),
    ("Machine Learning", "machine-learning", [
        r"^machine learning(\s*\(ml\))?$", r"^ml$", r"^machine learning algorithms$",
        r"^statistical learning$",
    ]),
    ("Deep Learning", "deep-learning", [
        r"^deep learning(\s*\(dl\))?$", r"^dl$", r"^deep neural networks?$",
    ]),
    ("Artificial Neural Networks", "artificial-neural-network", [
        r"^artificial neural networks?(\s*\(anns?\))?$", r"^neural networks?(\s*\(nn\))?$",
        r"^neural network architectures?$", r"^connectionis[mt]",
    ]),
    ("Multilayer Perceptrons", "multilayer-perceptrons", [
        r"^multilayer perceptrons?(\s*\(mlps?\))?$", r"^multi[- ]layer perceptrons?$",
        r"^mlps?$", r"^feed[- ]?forward neural networks?(\s*\(ffns?\))?$",
        r"^feed[- ]?forward networks?$", r"^ffns?$",
    ]),
    ("Convolutional Neural Networks", "convolutional-neural-networks", [
        r"^convolutional neural networks?(\s*\(cnns?\))?$", r"^convolutional networks?$",
        r"^modern convolutional neural networks$", r"^cnns?$", r"^convnets?$",
    ]),
    ("Recurrent Neural Networks", "recurrent-neural-networks", [
        r"^recurrent neural networks?(\s*\(rnns?\))?$", r"^rnns?$",
        r"^bidirectional recurrent neural networks?$", r"^rnns? and lstms?$",
        r"^elman networks?$",
    ]),
    ("Long Short-Term Memory", "lstm", [
        r"^long short[- ]term memory(\s*\(lstm\))?$", r"^lstms?$",
    ]),
    ("Gated Recurrent Units", "gru", [
        r"^gated recurrent units?(\s*\(gru\))?$", r"^grus?$",
    ]),
    ("Transformer", "transformer", [
        r"^transformers?(\s*\(deep learning architecture\))?$",
        r"^transformer architectures?$", r"^transformer models?$",
        r"^transformer basics$", r"^how do transformers work\??$",
        r"^transformers and pretraining$", r"^attention mechanisms and transformers$",
        r"^1\.\s*transformer models$",
    ]),
    ("Self-Attention", "self-attention", [
        r"^self[- ]attention(\s*mechanism)?$", r"^multi[- ]head(ed)?(\s*self[- ])?attention$",
        r"^scaled dot[- ]product attention$", r"^masked self[- ]attention$",
    ]),
    ("Attention", "attention", [
        r"^attention(\s*mechanisms?)?$", r"^attention mechanism memory network$",
        r"^cross[- ]attention$", r"^bahdanau attention$", r"^additive attention$",
    ]),
    ("Positional Encoding", "positional-encoding", [
        r"^positional encod(ing|ings)$", r"^positional embeddings?$",
        r"^position(al)? embeddings?$", r"^rotary position(al)? embedding", r"^rope$",
    ]),
    ("Efficient Attention", "efficient-attention", [
        r"^efficient attention$", r"^flash\s*attention$", r"^sparse attention$",
        r"^linear attention$", r"^grouped[- ]query attention", r"^multi[- ]query attention",
    ]),
    ("Mixture of Experts", "mixture-of-experts", [
        r"^mixture of experts(\s*\(moe\))?$", r"^moe$", r"^sparse mixture of experts$",
    ]),
    ("State Space Models", "state-space-models", [
        r"^state space models?(\s*\(ssms?\))?$", r"^ssms?$", r"^mamba$",
    ]),
    ("Sequence-to-Sequence Learning", "sequence-to-sequence", [
        r"^sequence[- ]to[- ]sequence(\s+learning|\s+models?)?$", r"^seq2seq$",
        r"^encoder[- ]decoder(\s+architecture|\s+models?)?$",
    ]),
    ("Natural Language Processing", "natural-language-processing", [
        r"^natural language processing(\s*\(nlp\))?$", r"^nlp$",
        r"^natural language processing and large language models$",
        r"^computational linguistics$",
    ]),
    ("Large Language Models", "large-language-models", [
        r"^large language models?(\s*\(llms?\))?$", r"^llms?$",
        r"^foundation models?$", r"^frontier models?$",
    ]),
    ("Language Modeling", "language-modeling", [
        r"^language model(l?ing|s?)$", r"^neural net language models?$",
        r"^statistical language models?$",
    ]),
    ("N-gram Language Models", "n-gram-language-models", [
        r"^n[- ]?gram(s|\s+language models?|\s+models?)?$", r"^kneser[- ]ney smoothing$",
    ]),
    ("Masked Language Modeling", "masked-language-modeling", [
        r"^masked language model(l?ing|s?)(\s*\(mlm\))?$", r"^mlm$",
        r"^fine-tuning a masked language model$",
    ]),
    ("Causal Language Modeling", "causal-language-modeling", [
        r"^causal language model(l?ing|s?)(\s*\(clm\))?$", r"^clm$",
        r"^autoregressive (language )?models?$", r"^next[- ]token prediction$",
        r"^training a causal language model from scratch$",
    ]),
    ("Word Embeddings", "word-embeddings", [
        r"^word embeddings?$", r"^embeddings?$", r"^embedding layer$",
        r"^embedding space$", r"^word2vec$", r"^glove$", r"^word vectors?$",
        r"^distributed representations?$",
    ]),
    ("Contextual Embeddings", "contextual-embeddings", [
        r"^contextual(ized)?(\s+word)?\s+embeddings?$", r"^contextual(ized)? representations?$",
        r"^elmo$",
    ]),
    ("Sentence Embeddings", "sentence-embeddings", [
        r"^sentence embeddings?$", r"^document embeddings?$", r"^text embeddings?$",
    ]),
    ("Tokenization", "tokenization", [
        r"^tokeni[zs]ation$", r"^tokeni[zs]ers?$", r"^subword tokeni[zs]ation$",
        r"^words and tokens$", r"^tokens?$", r"^subword(s|\s+units)?$",
    ]),
    ("Byte-Pair Encoding", "byte-pair-encoding", [
        r"^byte[- ]pair encoding(\s*\(bpe\)|\s+tokeni[zs]ation)?$", r"^bpe$",
    ]),
    ("WordPiece Tokenization", "wordpiece-tokenization", [
        r"^wordpiece(\s+tokeni[zs]ation)?$",
    ]),
    ("Bag of Words and TF-IDF", "bag-of-words-tf-idf", [
        r"^bag[- ]of[- ]words(\s*\(bow\))?$", r"^bagofwords tf idf$", r"^bow$",
        r"^tf[- ]?idf$", r"^term frequency[- ]inverse document frequency$", r"^bm25$",
    ]),
    ("Pretraining", "pretraining", [
        r"^pre[- ]?training$", r"^natural language processing:\s*pretraining$",
        r"^pre[- ]?trained models?$",
    ]),
    ("Fine-Tuning", "fine-tuning", [
        r"^fine[- ]?tuning$", r"^supervised fine[- ]?tuning(\s*\(sft\))?$", r"^sft$",
        r"^3\.\s*fine-tuning a pretrained model$", r"^fine-tuning with sfttrainer$",
        r"^fine-tuning a model with the trainer api$",
    ]),
    ("Post-Training of Language Models", "post-training", [
        r"^post[- ]?training(\s+of language models)?$",
    ]),
    ("Transfer Learning", "transfer-learning", [
        r"^transfer learning$", r"^domain adaptation$",
    ]),
    ("Parameter-Efficient Tuning", "parameter-efficient-tuning", [
        r"^parameter[- ]efficient (fine[- ]?)?tuning(\s*\(peft\))?$", r"^peft$",
        r"^lora(\s*\(low[- ]rank adaptation\))?$", r"^low[- ]rank adaptation(\s*\(lora\))?$",
        r"^qlora$", r"^adapters?$",
    ]),
    ("Knowledge Distillation", "knowledge-distillation", [
        r"^knowledge distillation$", r"^model distillation$", r"^distillation$",
    ]),
    ("Scaling Laws", "scaling-laws", [
        r"^scaling laws?$", r"^neural scaling laws?$", r"^chinchilla scaling",
    ]),
    ("In-Context Learning", "in-context-learning", [
        r"^in[- ]context learning(\s*\(icl\))?$", r"^few[- ]shot (learning|prompting)$",
        r"^one[- ]shot (learning|prompting)$", r"^n[- ]shot (learning|prompting)$",
    ]),
    ("Zero-Shot Prompting", "zero-shot-prompting", [
        r"^zero[- ]shot (learning|prompting|classification)$",
    ]),
    ("Instruction Tuning and Human Feedback", "instruction-tuning", [
        r"^instruction[- ]tuning(\s+and human feedback)?$",
        r"^reinforcement learning from human feedback(\s*\(rlhf\))?$", r"^rlhf$",
        r"^what is reinforcement learning from human feedback rlhf$",
        r"^human feedback$",
    ]),
    ("Chain-of-Thought Prompting", "chain-of-thought", [
        r"^chain[- ]of[- ]thought(\s+prompting|\s*\(cot\))?$", r"^cot$",
        r"^lm[- ]guided chain[- ]of[- ]thought$",
    ]),
    ("Tree of Thoughts", "tree-of-thoughts", [
        r"^tree of thoughts(\s*\(tot\))?$", r"^tot$",
    ]),
    ("Self-Consistency Decoding", "self-consistency", [
        r"^self[- ]consistency(\s+decoding)?$",
    ]),
    ("Text Generation and Decoding", "text-generation", [
        r"^text generation(\s+and decoding)?$", r"^natural language generation(\s*\(nlg\))?$",
        r"^nlg$", r"^decoding(\s+strategies)?$", r"^greedy decoding$",
        r"^nucleus sampling$", r"^top[- ]p sampling$", r"^top[- ]k sampling$",
    ]),
    ("Temperature Sampling", "temperature-sampling", [
        r"^temperature(\s+sampling)?$", r"^softmax temperature$",
    ]),
    ("Beam Search", "beam-search", [
        r"^beam search(\s+decoding)?$",
    ]),
    ("Language Agents and Tools", "language-agents", [
        r"^language agents(\s+and tools)?$", r"^ai agents?$", r"^agents?$",
        r"^react(\s+prompting)?$", r"^ai workflows vs\.? ai agents$",
        r"^introduction to ai agents$", r"^agent components$", r"^what is an agent$",
        r"^intelligent agents?$",
    ]),
    ("Function Calling and Tool Use", "function-calling", [
        r"^function calling(\s+in ai agents|\s+with llms)?$", r"^tool (use|calling)$",
    ]),
    ("Context Engineering", "context-engineering", [
        r"^context engineering$", r"^why context engineering\??$",
        r"^context window$",
    ]),
    ("Prompt Injection and Adversarial Prompting", "prompt-injection", [
        r"^prompt injection(\s+in llms)?$", r"^indirect prompt injection$",
        r"^adversarial prompting(\s+in llms)?$", r"^jailbreak(ing|s)?$",
    ]),
    ("Retrieval-Augmented Generation", "retrieval-augmented-generation", [
        r"^retrieval[- ]augmented generation(\s*\(rag\)|\s+for llms)?$", r"^rag$",
        r"^information retrieval and rag$",
        r"^what is retrieval augmented generation rag$",
    ]),
    ("Dense Retrieval", "dense-retrieval", [
        r"^dense (passage )?retrieval$", r"^vector search$", r"^semantic search$",
    ]),
    ("Machine Translation", "machine-translation", [
        r"^machine translation(\s*\(mt\))?$", r"^neural machine translation(\s*\(nmt\))?$",
        r"^statistical machine translation(\s*\(smt\))?$",
    ]),
    ("Question Answering", "question-answering", [
        r"^question answering(\s*\(qa\))?$", r"^reading comprehension$",
        r"^machine comprehension$", r"^open[- ]domain question answering$",
    ]),
    ("Summarization", "summarization", [
        r"^(text |automatic )?summari[zs]ation$", r"^abstractive summari[zs]ation$",
        r"^extractive summari[zs]ation$",
    ]),
    ("Sentiment Analysis", "sentiment-analysis", [
        r"^sentiment analysis$", r"^opinion mining$",
        r"^sentiment analysis:\s*using recurrent neural networks$",
    ]),
    ("Named Entity Recognition", "named-entity-recognition", [
        r"^named entity recognition(\s*\(ner\))?$", r"^ner$",
        r"^sequence labeling for parts of speech and named entities$",
    ]),
    ("Entity Linking", "entity-linking", [
        r"^entity linking$", r"^named entity disambiguation$", r"^entity disambiguation$",
    ]),
    ("Coreference Resolution", "coreference-resolution", [
        r"^coreference resolution(\s+and entity linking)?$", r"^anaphora resolution$",
    ]),
    ("Syntactic Parsing", "parsing", [
        r"^(syntactic )?parsing$", r"^combinatory categoric?al grammar(\s*\(ccg\))?$",
        r"^ccg$", r"^context[- ]free grammars?$",
    ]),
    ("Dependency Parsing", "dependency-parsing", [
        r"^dependency parsing$",
    ]),
    ("Constituency Parsing", "constituency-parsing", [
        r"^constituency parsing$", r"^statistical constituency parsing$",
        r"^context[- ]free grammars and constituency parsing$",
    ]),
    ("Semantic Role Labeling", "semantic-role-labeling", [
        r"^semantic role labeling(\s+and argument structure)?$", r"^srl$",
    ]),
    ("Natural Language Inference", "natural-language-inference", [
        r"^natural language inference(\s*\(nli\))?$", r"^nli$",
        r"^textual entailment$", r"^recognizing textual entailment$",
    ]),
    ("Dialogue Systems", "dialogue-systems", [
        r"^dialogue(\s+systems?)?$", r"^frame[- ]based dialogue systems$",
        r"^conversational ai$", r"^chatbots?$",
    ]),
    ("Speech Recognition", "speech-recognition", [
        r"^(automatic )?speech recognition(\s*\(asr\))?$", r"^asr$",
    ]),
    ("Text-to-Speech Synthesis", "text-to-speech", [
        r"^text[- ]to[- ]speech(\s+synthesis)?$", r"^tts$", r"^speech synthesis$",
    ]),
    ("Multimodal Models", "multimodal-models", [
        r"^multimodal(\s+models?|\s+learning|\s+ai)?$", r"^vision[- ]language models?$",
    ]),
    ("Multilingual Models", "multilingual-models", [
        r"^multilingual(\s+models?|\s+nlp)?$", r"^cross[- ]lingual",
    ]),
    ("Supervised Learning", "supervised-learning", [
        r"^supervised( machine)? learning$",
    ]),
    ("Unsupervised Learning", "unsupervised-learning", [
        r"^unsupervised( machine)? learning$",
    ]),
    ("Self-Supervised Learning", "self-supervised-learning", [
        r"^self[- ]supervised learning(\s*\(ssl\))?$",
    ]),
    ("Reinforcement Learning", "reinforcement-learning", [
        r"^(deep )?reinforcement learning(\s*\(rl\)|\s+definitions)?$", r"^rl$",
    ]),
    ("Policy Gradient Methods", "policy-gradient-methods", [
        r"^policy gradient(s|\s+methods?)?$", r"^proximal policy optimization(\s*\(ppo\))?$",
        r"^ppo$", r"^reinforce$",
    ]),
    ("Group Relative Policy Optimization", "grpo", [
        r"^grpo$", r"^group relative policy optimization$",
        r"^advanced understanding of grpo", r"^implementing grpo",
    ]),
    ("Temporal Difference Learning", "temporal-difference-learning", [
        r"^temporal difference(\s*\(td\))?\s+learning$", r"^td learning$",
        r"^q[- ]learning$", r"^sarsa$",
    ]),
    ("Support Vector Machines", "support-vector-machine", [
        r"^support vector machines?(\s*\(svms?\))?$", r"^svms?$",
    ]),
    ("Decision Trees", "decision-trees", [
        r"^decision trees?(\s+learning)?$", r"^random forests?$",
        r"^gradient boosted (decision )?trees?$",
    ]),
    ("Linear Regression", "linear-regression", [
        r"^linear regression$", r"^ordinary least squares$",
    ]),
    ("Logistic Regression", "logistic-regression", [
        r"^logistic regression(\s+and text classification)?$",
        r"^softmax regression$", r"^multinomial logistic regression$",
    ]),
    ("Naive Bayes Classification", "naive-bayes", [
        r"^naive bayes(\s+classifi(cation|ers?))?$", r"^bayes theorem naive bayes$",
    ]),
    ("Hidden Markov Models", "hidden-markov-models", [
        r"^hidden markov(\s+models?|\s*\(hmms?\))?$", r"^hmms?$",
    ]),
    ("Conditional Random Fields", "conditional-random-fields", [
        r"^conditional random fields?(\s*\(crfs?\))?$", r"^crfs?$",
    ]),
    ("Autoencoders", "autoencoders", [
        r"^(deep |variational |denoising )?autoencoders?(\s*\(vaes?\))?$", r"^vaes?$",
    ]),
    ("Generative Adversarial Networks", "generative-adversarial-networks", [
        r"^generative adversarial networks?(\s*\(gans?\)|\s+gan)?$", r"^gans?$",
    ]),
    ("Boltzmann Machines", "boltzmann-machine", [
        r"^boltzmann machines?$",
    ]),
    ("Restricted Boltzmann Machines", "restricted-boltzmann-machines", [
        r"^restricted boltzmann machines?(\s*\(rbms?\))?$", r"^rbms?$",
    ]),
    ("Hopfield Networks", "hopfield-network", [
        r"^hopfield networks?$",
    ]),
    ("Markov Chain Monte Carlo", "markov-chain-monte-carlo", [
        r"^markov chain monte carlo(\s*\(mcmc\))?$", r"^mcmc$", r"^gibbs sampling$",
    ]),
    ("Dimensionality Reduction", "dimensionality-reduction", [
        r"^dimensionality reduction$", r"^principal component analysis(\s*\(pca\))?$", r"^pca$",
    ]),
    ("Backpropagation", "backpropagation", [
        r"^back[- ]?propagation(\s+through time)?$", r"^backprop$",
    ]),
    ("Forward Propagation", "forward-propagation", [
        r"^forward[- ]?propagation$", r"^forward pass$",
    ]),
    ("Gradient Descent", "gradient-descent", [
        r"^(stochastic |mini[- ]batch |batch )?gradient descent(\s*\(sgd\))?$", r"^sgd$",
    ]),
    ("Optimization Algorithms for Neural Networks", "optimizers", [
        r"^optimi[zs](ers?|ation algorithms?)$", r"^adamw?$", r"^adagrad$", r"^rmsprop$",
    ]),
    ("Activation Functions", "activation-functions", [
        r"^activation functions?$", r"^relu$", r"^rectified linear unit", r"^gelu$",
        r"^sigmoid( function)?$", r"^softmax( function)?$",
    ]),
    ("Loss Functions", "loss-functions", [
        r"^loss(\s+functions?)?$", r"^cost functions?$", r"^objective functions?$",
    ]),
    ("Cross-Entropy Loss", "cross-entropy", [
        r"^cross[- ]entropy(\s+loss)?$", r"^log loss$", r"^negative log[- ]likelihood$",
        r"^perplexity$",
    ]),
    ("Overfitting and Generalization", "overfitting", [
        r"^overfitting(\s+and generalization)?$", r"^underfitting$",
        r"^generalization(\s+gap)?$", r"^bias[- ]variance trade[- ]?off$",
    ]),
    ("Regularization", "regularization", [
        r"^(l[12]\s+)?regulari[zs]ation$", r"^weight decay$", r"^ridge regression$",
        r"^lasso$",
    ]),
    ("Dropout", "dropout", [
        r"^dropout(\s+regulari[zs]ation)?$",
    ]),
    ("Batch Normalization", "batch-normalization", [
        r"^batch normali[zs]ation$", r"^layer normali[zs]ation$", r"^rmsnorm$",
    ]),
    ("Residual Networks", "residual-networks", [
        r"^residual networks?(\s*\(resnet\)|\s*\(resnet\) and resnext)?$",
        r"^resnets?$", r"^skip connections?$", r"^residual connections?$",
    ]),
    ("Model Quantization", "quantization", [
        r"^(model |weight )?quanti[zs]ation$", r"^post[- ]training quanti[zs]ation$",
    ]),
    ("Evaluation and Benchmarks", "evaluation-benchmarks", [
        r"^evaluation(\s+and benchmarks?)?$", r"^benchmarks?$", r"^glue$",
    ]),
    ("Automatic Evaluation Metrics", "evaluation-metrics", [
        r"^(automatic )?evaluation metrics?$", r"^accuracy precision recall f1$",
        r"^f1(\s+score)?$", r"^precision$", r"^recall$", r"^accuracy$",
        r"^bleu(\s+score)?$", r"^rouge(\s+score)?$",
    ]),
    ("Factuality", "factuality", [
        r"^factuality$", r"^factual accuracy$", r"^grounding$",
    ]),
    ("Hallucination", "hallucination", [
        r"^hallucinations?$", r"^confabulation$",
    ]),
    ("Interpretability", "interpretability", [
        r"^interpretability$", r"^explainability$", r"^explainable ai(\s*\(xai\))?$",
        r"^how might interpretability be helpful$",
        r"^what is the difference between verifiability interpretability transparency and explainability$",
    ]),
    ("Mechanistic Interpretability", "mechanistic-interpretability", [
        r"^mechanistic interpretability(\s+techniques)?$",
        r"^mi/mech int/mech interp/mechanistic interpretability$",
        r"^what is mechanistic interpretability$",
    ]),
    ("Superposition in Neural Networks", "superposition", [
        r"^superposition(\s+in neural networks)?$",
        r"^representations of features & superposition$",
        r"^toy model of superposition$",
    ]),
    ("Neuron Polysemanticity", "polysemanticity", [
        r"^(neuron )?polysemantic(ity| neurons?)?$", r"^monosemantic(ity| neurons?)?$",
    ]),
    ("Induction Heads", "induction-heads", [
        r"^induction (heads?|circuits?)$",
        r"^a walkthrough of in-context learning and induction heads",
    ]),
    ("Transformer Circuits", "transformer-circuits", [
        r"^transformer circuits$", r"^circuits as computational subgraphs$",
        r"^a mathematical framework for transformer circuits$",
    ]),
    ("Activation Patching", "activation-patching", [
        r"^activation patching$", r"^causal tracing$", r"^path patching$",
    ]),
    ("Logit Lens", "logit-lens", [
        r"^(tuned |logit )?lens$", r"^logit lens$",
    ]),
    ("Direct Logit Attribution", "direct-logit-attribution", [
        r"^direct logit attribution(\s*\(dla\))?$",
    ]),
    ("Grokking", "grokking", [
        r"^grokking$",
    ]),
    ("Training Data", "training-data", [
        r"^training data(sets?)?$", r"^datasets?(\s+ml)?$", r"^corpora$", r"^corpus$",
        r"^5\.\s*the.*datasets library$",
    ]),
    ("Bias and Fairness", "bias", [
        r"^bias(\s+and fairness|\s+and limitations)?$", r"^algorithmic bias$",
        r"^fairness$", r"^fairness metric$",
    ]),
    ("AI Alignment", "ai-alignment", [
        r"^(ai |value )?alignment(\s+problem|\s+research)?$",
        r"^what is ai alignment$", r"^the alignment problem$",
        r"^what alignment techniques are used on llms$",
    ]),
    ("Inner and Outer Alignment", "inner-and-outer-alignment", [
        r"^(inner|outer) alignment$", r"^inner and outer alignment$",
        r"^what is (inner|outer) alignment$",
        r"^what is the difference between inner and outer alignment$",
        r"^mesa[- ]optimi[zs](er|ers|ation)$",
        r"^what are the differences between subagents and mesa optimizers$",
    ]),
    ("Scalable Oversight", "scalable-oversight", [
        r"^scalable oversight$", r"^what is scalable oversight$",
        r"^superalignment$", r"^what is superalignment$",
    ]),
    ("Deceptive Alignment", "deceptive-alignment", [
        r"^deceptive alignment$", r"^what is deceptive alignment$",
        r"^do current ai models show deception$",
    ]),
    ("Reward Hacking", "reward-hacking", [
        r"^reward hacking$", r"^what is reward hacking$",
        r"^specification gaming$", r"^goodhart",
    ]),
    ("Instrumental Convergence", "instrumental-convergence", [
        r"^instrumental convergence$", r"^what is instrumental convergence$",
    ]),
    ("Corrigibility", "corrigibility", [
        r"^corrigibility$", r"^what is corrigibility$",
    ]),
    ("AI Governance and Compute Governance", "ai-governance", [
        r"^(ai |compute )governance$", r"^what is compute governance$",
        r"^what are the key problems in ai governance$",
        r"^what are the limitations of compute governance$",
    ]),
    ("AI Red Teaming", "red-teaming", [
        r"^(ai )?red[- ]teaming$", r"^how is red teaming used in ai alignment$",
    ]),
    ("Symbolic AI and Reasoning", "symbolic-ai", [
        r"^symbolic (ai|reasoning|artificial intelligence)$", r"^gofai$",
        r"^expert systems?$",
    ]),
    ("Meta-Learning", "metalearning", [
        r"^meta[- ]?learning$",
    ]),
    ("Sparse Coding", "sparse-coding", [
        r"^sparse coding$", r"^dictionary learning$",
    ]),
    ("Echo State Networks", "echo-state-network", [
        r"^echo state networks?$", r"^reservoir computing$",
    ]),
    ("Classification Algorithms", "classification-algorithms", [
        r"^(text |binary |multi[- ]class )?classification(\s+algorithms?)?$",
    ]),
    ("LLM Inference and Deployment", "llm-inference", [
        r"^inference(\s+with llms)?$", r"^optimized inference deployment$",
    ]),
    ("Discourse Coherence", "discourse-coherence", [
        r"^discourse( coherence| analysis)?$",
    ]),
    ("AI Winter", "ai-winter", [
        r"^ai winters?$",
    ]),
    ("Reflexion", "reflexion", [
        r"^reflexion$",
    ]),
]


def norm_key(title: str) -> str:
    s = title.lower().strip()
    s = re.sub(r"[’'`\"“”]", "", s)
    s = re.sub(r"\s+", " ", s)
    return s


def stem_key(title: str) -> str:
    """Secondary lexical clustering key for near-duplicate terms outside the explicit
    canonical map (strips parentheticals, hyphens, UK/US spelling, trailing plural 's')."""
    s = title.lower().strip()
    s = re.sub(r"^what (is|are)( an?| the)?\s+", "", s)
    s = re.sub(r"\s*\([^)]*\)\s*", " ", s)
    s = s.replace("modelling", "modeling").replace("tokenisation", "tokenization")
    s = s.replace("optimisation", "optimization").replace("regularisation", "regularization")
    s = s.replace("normalisation", "normalization").replace("summarisation", "summarization")
    s = s.replace("quantisation", "quantization").replace("generalisation", "generalization")
    s = re.sub(r"[^a-z0-9]+", " ", s).strip()
    words = s.split()
    out = []
    for w in words:
        if len(w) > 4 and w.endswith("ies"):
            out.append(w[:-3] + "y")
        elif len(w) > 4 and w.endswith("s") and not w.endswith(("ss", "us", "is")):
            out.append(w[:-1])
        else:
            out.append(w)
    return " ".join(out)


def refresh_catalog_counts(indices: list[dict]):
    meta_path = RAW / "catalog_metadata.json"
    meta = json.loads(meta_path.read_text(encoding="utf-8"))
    by_w = defaultdict(int)
    for x in indices:
        by_w[x["wiki_id"]] += 1
    for m in meta:
        m["indexed_titles"] = by_w[m["id"]]
    meta_path.write_text(json.dumps(meta, indent=2), encoding="utf-8")

    # Re-emit /d/omn-wiki-catalog.md and omn/wiki-catalog.md with exact cleaned counts
    from step1_catalog_and_extract import write_catalog_pages
    write_catalog_pages(meta)
    return meta


def main():
    indices = json.loads((RAW / "catalog_indices.json").read_text(encoding="utf-8"))
    meta = refresh_catalog_counts(indices)
    base_manifest = json.loads((RAW / "base_concepts_manifest.json").read_text(encoding="utf-8"))

    # Optional Step 5 literature topics (if already generated)
    lit_path = RAW / "literature_2000_2026.json"
    lit_topics = json.loads(lit_path.read_text(encoding="utf-8")) if lit_path.exists() else []

    # Collect all omn/ pages currently on disk -> title & slug lookup
    omn_pages = {}
    for p in sorted((VAULT / "omn").glob("*.md")):
        slug = p.stem
        if slug in ("Contents", "wiki-catalog", "catalog-selections", "union-index", "alias-clusters", "literature-2000-2026"):
            continue
        txt = p.read_text(encoding="utf-8")
        tm = re.search(r"^#\s+(.+)$", txt, re.M)
        title = tm.group(1).strip() if tm else slug
        omn_pages[slug] = title

    # Step 3: Build union entries grouped by exact normalized surface title
    # surface_key -> {display_title, sources: [{wiki_id, url, raw_title}], year_opt, omn_slug_opt}
    union = {}

    def add_entry(title: str, wiki_id: str, url: str, extra_omn_slug=None, year=None):
        k = norm_key(title)
        if not k or len(k) < 2:
            return
        if k not in union:
            union[k] = {
                "key": k,
                "title": title,
                "sources": [],
                "seen_wikis": set(),
                "omn_slug": extra_omn_slug,
                "lit_year": year,
            }
        rec = union[k]
        # Prefer Title-cased / cleaner display title (e.g., over all-lowercase Google ML Glossary)
        if rec["title"].islower() and not title.islower():
            rec["title"] = title
        if extra_omn_slug and not rec["omn_slug"]:
            rec["omn_slug"] = extra_omn_slug
        if year and not rec["lit_year"]:
            rec["lit_year"] = year
        if wiki_id not in rec["seen_wikis"]:
            rec["seen_wikis"].add(wiki_id)
            rec["sources"].append({"wiki_id": wiki_id, "url": url, "raw_title": title})

    # Add base concepts/ pages
    for b in base_manifest:
        add_entry(b["title"], "base-concepts", b["source_url"], extra_omn_slug=b["slug"])

    # Add all 12 cataloged wikis
    for item in indices:
        add_entry(item["title"], item["wiki_id"], item["url"])

    # Add Step 5 literature topics if present
    for lt in lit_topics:
        add_entry(lt["title"], "literature-2000-2026", lt["source_url"], extra_omn_slug=lt["slug"], year=lt["year"])

    # Step 4: Assign topical-overlap clusters
    compiled_clusters = [
        (canon_title, omn_slug, [re.compile(pat, re.I) for pat in pats])
        for canon_title, omn_slug, pats in CANONICAL_CLUSTERS
    ]

    # cluster_id -> list of union keys
    clusters = defaultdict(list)
    cluster_meta = {}  # cluster_id -> (canonical_title, omn_slug)

    for k, rec in union.items():
        matched = False
        for idx, (canon_title, omn_slug, rxs) in enumerate(compiled_clusters):
            if any(rx.search(rec["title"]) for rx in rxs):
                cid = f"C{idx:03d}"
                clusters[cid].append(k)
                cluster_meta[cid] = (canon_title, omn_slug)
                if omn_slug and not rec["omn_slug"] and norm_key(rec["title"]) == norm_key(canon_title):
                    rec["omn_slug"] = omn_slug
                matched = True
                break
        if not matched:
            sk = stem_key(rec["title"])
            if sk and len(sk) >= 3:
                cid = f"S:{sk}"
                clusters[cid].append(k)

    # Resolve canonical member per cluster (only clusters of size >= 2 produce aliases!)
    alias_clusters_out = []
    alias_count = 0

    for cid, keys in sorted(clusters.items()):
        if len(keys) < 2:
            continue
        if cid in cluster_meta:
            canon_title, omn_slug = cluster_meta[cid]
            # Find if exact canonical title is already a member; if not, choose best representative
            best_k = None
            for k in keys:
                if norm_key(union[k]["title"]) == norm_key(canon_title):
                    best_k = k
                    break
            if best_k is None:
                # Choose member with most wiki sources (tie-break: shortest clean title)
                best_k = sorted(keys, key=lambda kk: (-len(union[kk]["sources"]), len(union[kk]["title"])))[0]
            # If the canonical title itself exists as an omn page, all OTHER members point to it
            target_title = canon_title
            target_slug = omn_slug if omn_slug in omn_pages else None
            # Also if best_k itself has a different phrasing than canon_title AND omn_slug exists, mark best_k canonical if it matches or alias if not
            if norm_key(union[best_k]["title"]) == norm_key(canon_title):
                union[best_k]["is_cluster_main"] = True
                if target_slug:
                    union[best_k]["omn_slug"] = target_slug
                alias_members = [k for k in keys if k != best_k]
            else:
                # Even if canonical title wasn't literally in the raw titles (e.g. "Inner and Outer Alignment"),
                # pick best_k as the main index entry if no omn page, or link all non-best to target_title!
                if target_slug:
                    # Add canonical omn title into union if absent so there is 1 main member!
                    ck = norm_key(canon_title)
                    if ck not in union:
                        union[ck] = {
                            "key": ck,
                            "title": canon_title,
                            "sources": [],
                            "seen_wikis": set(),
                            "omn_slug": target_slug,
                            "lit_year": None,
                            "is_cluster_main": True,
                        }
                    else:
                        union[ck]["is_cluster_main"] = True
                        union[ck]["omn_slug"] = target_slug
                    best_k = ck
                    alias_members = [k for k in keys if k != ck]
                else:
                    union[best_k]["is_cluster_main"] = True
                    target_title = union[best_k]["title"]
                    alias_members = [k for k in keys if k != best_k]
        else:
            # Automatic stem cluster: choose member with omn_slug, else most sources, else shortest title
            best_k = sorted(
                keys,
                key=lambda kk: (
                    0 if union[kk].get("omn_slug") else 1,
                    -len(union[kk]["sources"]),
                    len(union[kk]["title"]),
                    union[kk]["title"].lower(),
                ),
            )[0]
            union[best_k]["is_cluster_main"] = True
            target_title = union[best_k]["title"]
            target_slug = union[best_k].get("omn_slug")
            alias_members = [k for k in keys if k != best_k]

        if not alias_members:
            continue

        for ak in alias_members:
            union[ak]["alias_of_title"] = target_title
            union[ak]["alias_of_slug"] = target_slug
            alias_count += 1

        alias_clusters_out.append(
            {
                "cluster_id": cid,
                "canonical_title": target_title,
                "canonical_slug": target_slug,
                "aliases": sorted([union[ak]["title"] for ak in alias_members], key=str.lower),
                "total_members": 1 + len(alias_members),
            }
        )

    # Also ensure every omn/ page (including Step 2 new articles) maps cleanly when exact title matches
    title_to_omn = {norm_key(t): s for s, t in omn_pages.items()}
    for k, rec in union.items():
        if not rec.get("omn_slug") and k in title_to_omn and not rec.get("alias_of_title"):
            rec["omn_slug"] = title_to_omn[k]

    # Sort all union entries alphabetically
    sorted_entries = sorted(union.values(), key=lambda r: r["title"].lower())
    multi_wiki_entries = [r for r in sorted_entries if len(r["sources"]) >= 2]
    omn_linked_count = sum(1 for r in sorted_entries if r.get("omn_slug"))

    # Save machine-readable JSON
    json_out = []
    for r in sorted_entries:
        json_out.append(
            {
                "title": r["title"],
                "omn_slug": r.get("omn_slug"),
                "lit_year": r.get("lit_year"),
                "alias_of_title": r.get("alias_of_title"),
                "alias_of_slug": r.get("alias_of_slug"),
                "sources": r["sources"],
            }
        )
    (RAW / "union_index.json").write_text(json.dumps(json_out, indent=2), encoding="utf-8")
    (RAW / "alias_clusters.json").write_text(json.dumps(alias_clusters_out, indent=2), encoding="utf-8")

    # Emit omn/alias-clusters.md (Step 4 dedicated cluster view)
    cl_lines = [
        "---",
        'title: "Union Index Topical Overlap & Alias Clusters"',
        "type: index",
        "tags: [omn, index, aliases, clustering]",
        "---",
        "",
        "# Topical Overlap & Alias Clusters",
        "",
        f"Across the **{len(sorted_entries):,}** entries in [[omn/union-index|the omn/ Union Index]], topical-overlap clustering identifies **{len(alias_clusters_out)} overlap clusters**, marking **{alias_count} variant/overlapping terms** as explicit aliases for a single canonical main article title.",
        "",
        "| Main Article Title | `omn/` Page | Aliases in Union Index |",
        "| --- | --- | --- |",
    ]
    for c in sorted(alias_clusters_out, key=lambda x: (-x["total_members"], x["canonical_title"].lower())):
        page_col = f"[[omn/{c['canonical_slug']}]]" if c["canonical_slug"] else "*(index only)*"
        aliases_str = "; ".join(c["aliases"])
        cl_lines.append(f"| **{c['canonical_title']}** | {page_col} | {aliases_str} |")
    cl_lines.extend(["", "## Connections", "", "- [[omn/union-index|Union Index]]", "- [[omn|omn/ Subwiki Home]]", "- [[omn/Contents]]", ""])
    (VAULT / "omn" / "alias-clusters.md").write_text("\n".join(cl_lines), encoding="utf-8")

    # Emit omn/union-index.md (Complete A-Z Union Index with source links + alias notes)
    ui_lines = [
        "---",
        'title: "omn/ Union Index of AI, ML, and NLP Topics"',
        "type: index",
        "tags: [omn, index, union-index, aliases]",
        "---",
        "",
        "# omn/ Union Index",
        "",
        f"Complete alphabetical union of article and section titles extracted live from all **{len(meta)} cataloged wikis** ([[omn/wiki-catalog]]), the **40 base `concepts/` articles**"
        + (f", and **{len(lit_topics)} brainstormed 2000–2026 literature topics** ([[omn/literature-2000-2026]])." if lit_topics else "."),
        "",
        f"- **Unique index entries:** {len(sorted_entries):,}",
        f"- **Multi-wiki terms (2+ sources):** {len(multi_wiki_entries):,}",
        f"- **Topical overlap clusters:** {len(alias_clusters_out)} (**{alias_count} alias annotations**; see [[omn/alias-clusters]])",
        f"- **Linked `omn/` pages:** {omn_linked_count}",
        "",
        "## Legend",
        "",
        "- Each term lists every cataloged wiki containing it with a direct link to the source page/section (`WP` = Wikipedia, `Scholarpedia`, `GoogleML` = Google ML Glossary, `MLGlossary` = ml-cheatsheet, `HF-Course` = Hugging Face LLM Course, `D2L` = Dive into Deep Learning, `SLP3` = Jurafsky & Martin 3rd ed., `NLP-Progress`, `PromptGuide` = DAIR.AI Prompting Guide, `Pathmind`, `MechInterp` = Neel Nanda Glossary, `AISafety` = AISafety.info, `base` = naiad.newpedia.net `concepts/`, `Lit` = 2000–2026 literature brainstorm).",
        "- Where multiple terms overlap topically, all non-canonical members are annotated `→ Alias for ...` pointing to the single canonical article title.",
        "",
    ]

    # Group by initial letter A-Z / 0-9
    by_letter = defaultdict(list)
    for r in sorted_entries:
        ch = r["title"][0].upper()
        bucket = ch if "A" <= ch <= "Z" else "0–9"
        by_letter[bucket].append(r)

    buckets = (["0–9"] if "0–9" in by_letter else []) + sorted(k for k in by_letter if k != "0–9")
    ui_lines.append("**Jump:** " + " · ".join(f"[{b}](#{b.lower().replace('–', '')})" for b in buckets))
    ui_lines.append("")

    for b in buckets:
        ui_lines.append(f"## {b}")
        ui_lines.append("")
        for r in by_letter[b]:
            if r.get("omn_slug"):
                term_disp = f"**[[omn/{r['omn_slug']}|{r['title']}]]**"
            else:
                term_disp = f"**{r['title']}**"

            src_links = []
            for s in r["sources"]:
                short = WIKI_SHORT.get(s["wiki_id"], s["wiki_id"])
                if s["wiki_id"] == "literature-2000-2026" and r.get("lit_year"):
                    short = f"Lit-{r['lit_year']}"
                src_links.append(f"[{short}]({s['url']})")
            src_part = ", ".join(src_links) if src_links else "*(canonical `omn/` hub)*"

            alias_part = ""
            if r.get("alias_of_title"):
                if r.get("alias_of_slug"):
                    alias_part = f" — → *Alias for [[omn/{r['alias_of_slug']}|{r['alias_of_title']}]]*"
                else:
                    alias_part = f" — → *Alias for **{r['alias_of_title']}***"

            ui_lines.append(f"- {term_disp} — {src_part}{alias_part}")
        ui_lines.append("")

    ui_lines.extend(["## Connections", "", "- [[omn|omn/ Subwiki Home]]", "- [[omn/wiki-catalog|Wiki Catalog]]", "- [[omn/alias-clusters|Alias Clusters]]", "- [[omn/Contents]]", ""])
    (VAULT / "omn" / "union-index.md").write_text("\n".join(ui_lines), encoding="utf-8")

    # Also emit compact /d/omn-union-index-summary.md typed dataset (top multi-wiki & canonical concepts)
    d_lines = [
        "---",
        'title: "omn/ Union Index Summary Dataset (Multi-Wiki & Canonical Topics)"',
        "tags: [omn, dataset, union-index]",
        "columns:",
        "  Topic: text",
        "  Page: page",
        "  Wiki Count: number",
        "  Sources: text",
        "  Alias Of: text",
        "---",
        "",
        "# omn/ Union Index Summary Dataset",
        "",
        f"Typed `/d/` table of multi-wiki topics (appearing in 2+ cataloged works) plus all `omn/`-linked topics; full {len(sorted_entries):,}-entry A–Z index lives at [[omn/union-index]].",
        "",
        "| Topic | Page | Wiki Count | Sources | Alias Of |",
        "| --- | --- | --: | --- | --- |",
    ]
    for r in sorted(
        [x for x in sorted_entries if len(x["sources"]) >= 2 or x.get("omn_slug")],
        key=lambda x: (-len(x["sources"]), x["title"].lower()),
    ):
        pg = f"[[omn/{r['omn_slug']}]]" if r.get("omn_slug") else ""
        srcs = ", ".join(WIKI_SHORT.get(s["wiki_id"], s["wiki_id"]) for s in r["sources"])
        al = r.get("alias_of_title") or ""
        safe_title = r["title"].replace("|", "/")
        d_lines.append(f"| {safe_title} | {pg} | {len(r['sources'])} | {srcs} | {al} |")
    d_lines.append("")
    (VAULT / "d" / "omn-union-index.md").write_text("\n".join(d_lines), encoding="utf-8")

    print(f"Steps 3 & 4 COMPLETE:")
    print(f"  Total unique union index entries: {len(sorted_entries):,}")
    print(f"  Multi-wiki terms (2+ sources):    {len(multi_wiki_entries):,}")
    print(f"  Topical overlap clusters:         {len(alias_clusters_out)}")
    print(f"  Alias annotations applied:        {alias_count}")
    print(f"  Entries linked to omn/ pages:     {omn_linked_count}")


if __name__ == "__main__":
    main()
