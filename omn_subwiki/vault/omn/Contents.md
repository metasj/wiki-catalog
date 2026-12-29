---
title: "omn/ Contents"
type: contents
tags: [omn, contents, index]
---

# omn/ Contents

Complete directory of the **`omn/`** subwiki (**217 concept articles** + **6 meta/index pages** + **14 `/d/` dataset and source pages**):

- **Step 0 (Base `concepts/` superset):** 40 articles imported verbatim from `naiad.newpedia.net` (20 enriched with perspectives from cataloged wikis)
- **Step 2 (Catalog expansion):** 96 new high-level articles from 12 AI/ML/NLP wikis (80.0% new across 120 selections)
- **Steps 5–6 (2000–2026 literature gap expansion):** 81 new summary articles covering every year from 2000 through 2026

## Meta, Catalog, and Indices

| Page | Purpose |
| --- | --- |
| [[omn]] | Proposal and entry point for the `omn/` subwiki |
| [[omn/wiki-catalog]] | Catalog of 12 surveyed AI, ML, and NLP wikis and reference works |
| [[d:omn-wiki-catalog]] | Typed `/d/` dataset table for the wiki catalog |
| [[omn/catalog-selections]] | Step 2 audit of all 120 curated articles (10 per catalog entry) |
| [[omn/union-index]] | Complete 3,523-entry A–Z Union Index with source links and alias notes |
| [[omn/alias-clusters]] | 164 topical-overlap clusters (339 alias annotations) |
| [[d:omn-union-index]] | Typed `/d/` summary dataset of multi-wiki and `omn/`-linked topics |
| [[omn/literature-2000-2026]] | Chronological 2000–2026 missing-topic brainstorm (81 topics) + Step 6 cost analysis |

## Foundations and Theory (21)

| Article | Origin | Summary |
| --- | --- | --- |
| [[omn/viola-jones-cascaded-detection|Cascaded Real-Time Feature Classifiers]] | lit 2001 | An attentional cascade architecture that applies cheap early-exit classifiers to reject easy negatives quickly and reserves heavy computa... |
| [[omn/classification-algorithms|Classification Algorithms]] | catalog | Supervised learning methods that assign input instances to one or more discrete categories. |
| [[omn/decision-trees|Decision Trees]] | catalog | Non-parametric supervised models that recursively partition feature space via axis-aligned conditional splits into leaf predictions. |
| [[omn/double-descent|Deep Double Descent]] | lit 2019 | The phenomenon in which test error initially falls, spikes sharply around the interpolation threshold where a model barely fits training... |
| [[omn/deep-learning|Deep Learning]] | catalog | Machine learning based on multi-layer artificial neural networks that learn hierarchical representations directly from raw inputs. |
| [[omn/alexnet-gpu-deep-learning|GPU-Accelerated Deep Learning (AlexNet)]] | lit 2012 | Training an 8-layer deep convolutional network with ReLU activations, dropout, and data augmentation across CUDA GPUs to win ImageNet by... |
| [[omn/gradient-boosting-machines|Gradient Boosting Machines]] | lit 2001 | An ensemble learning framework that builds additive models sequentially by fitting each new weak learner (typically a regression tree) to... |
| [[omn/large-language-models|Large Language Models]] | catalog | Billion-to-trillion-parameter neural language models—predominantly Transformer-based—pretrained on vast text and code corpora and adapted... |
| [[omn/linear-regression|Linear Regression]] | catalog | A statistical and machine learning model that predicts a continuous target as a weighted linear combination of input features plus a bias... |
| [[omn/logistic-regression|Logistic Regression]] | catalog | A discriminative linear classification model that applies the logistic (sigmoid) or softmax function to linear feature scores to estimate... |
| [[omn/machine-learning|Machine Learning]] | catalog | The study of algorithms that improve their performance on a task by extracting statistical patterns from data rather than following hand-... |
| [[omn/markov-chain-monte-carlo|Markov Chain Monte Carlo]] | catalog | A class of sampling algorithms that construct a Markov chain whose stationary distribution matches a target probability distribution, ena... |
| [[omn/max-margin-markov-networks|Max-Margin Structured Prediction (M3N)]] | lit 2004 | Structured prediction models that generalize support vector machine margin maximization to exponentially large structured output spaces s... |
| [[omn/naive-bayes|Naive Bayes Classification]] | catalog | A family of generative probabilistic classifiers applying Bayes' theorem under the simplifying assumption that input features are conditi... |
| [[omn/natural-language-processing|Natural Language Processing]] | catalog | The field of computer science and artificial intelligence concerned with enabling machines to analyze, understand, and generate human lan... |
| [[omn/neural-tangent-kernel|Neural Tangent Kernel (NTK)]] | lit 2018 | An analytical kernel describing gradient-descent training dynamics of infinitely wide neural networks, showing that in the lazy limit tra... |
| [[omn/random-fourier-features|Random Fourier Features for Kernel Approximation]] | lit 2007 | Mapping data into a randomized low-dimensional trigonometric feature space whose inner products approximate shift-invariant kernels in li... |
| [[omn/kernel-methods-and-rkhs|Reproducing Kernel Hilbert Spaces in ML]] | lit 2002 | The functional-analytic framework characterizing positive-definite kernel functions as inner products in high-dimensional Hilbert spaces,... |
| [[omn/spectral-clustering-and-graph-laplacians|Spectral Graph Methods and Label Propagation]] | lit 2004 | Semi-supervised and clustering algorithms that exploit the eigenvectors of graph similarity Laplacians to propagate labels and discover n... |
| [[omn/support-vector-machine|Support Vector Machines]] | catalog | A supervised classification and regression algorithm that finds the maximum-margin hyperplane separating classes, optionally in a kernel-... |
| [[omn/symbolic-ai|Symbolic AI and Reasoning]] | catalog | Artificial intelligence approaches that represent knowledge explicitly using human-readable symbols, logic, ontologies, and formal infere... |

## Representations (18)

| Article | Origin | Summary |
| --- | --- | --- |
| [[omn/bag-of-words-tf-idf|Bag of Words and TF-IDF]] | catalog | Sparse document representations that count word occurrences while ignoring word order, typically weighted by term frequency and inverse d... |
| [[omn/byte-pair-encoding|Byte-Pair Encoding]] | catalog | A deterministic subword tokenization algorithm that iteratively merges the most frequent adjacent pairs of symbols or bytes in a training... |
| [[omn/contextual-embeddings|Contextual Embeddings]] | base `concepts/` | Word vectors computed from the whole sentence, so the same word gets different vectors in different uses. |
| [[omn/dimensionality-reduction|Dimensionality Reduction]] | catalog | Transforming high-dimensional data into a lower-dimensional representation while preserving salient geometric, statistical, or semantic s... |
| [[omn/glove-global-vectors|GloVe (Global Vectors for Word Representation)]] | lit 2014 | A log-bilinear regression model that learns dense word vectors directly from global corpus word-word co-occurrence count ratios. |
| [[omn/latent-dirichlet-allocation|Latent Dirichlet Allocation (Topic Modeling)]] | lit 2003 | A three-level hierarchical Bayesian generative model representing each document as a mixture over latent topics, where each topic is a pr... |
| [[omn/n-gram-language-models|N-gram Language Models]] | catalog | Probabilistic language models that estimate the probability of a word given only the previous `n-1` words using corpus frequency counts a... |
| [[omn/neural-probabilistic-language-models|Neural Probabilistic Language Models]] | lit 2000 | The foundational architecture that jointly learns continuous distributed word feature vectors and a neural probability function over word... |
| [[omn/isomap-and-locally-linear-embedding|Nonlinear Manifold Learning (Isomap & LLE)]] | lit 2000 | Geometric algorithms (Isomap, Locally Linear Embedding) that recover low-dimensional nonlinear manifolds embedded in high-dimensional obs... |
| [[omn/sentence-embeddings|Sentence Embeddings]] | base `concepts/` | One vector for a whole sentence, so that sentences with similar meaning lie close together. |
| [[omn/skip-thought-and-universal-sentence-encoders|Skip-Thought Vectors]] | lit 2015 | An unsupervised encoder-decoder framework that learns generic sentence embeddings by training an encoder to predict the immediately prece... |
| [[omn/sparse-coding|Sparse Coding]] | catalog | Representing signals as linear combinations of a small number of active basis elements drawn from an overcomplete dictionary. |
| [[omn/t-sne-visualization|t-Distributed Stochastic Neighbor Embedding (t-SNE)]] | lit 2008 | A nonlinear dimensionality reduction technique that minimizes KL divergence between pairwise Gaussian neighborhood probabilities in high... |
| [[omn/tokenization|Tokenization]] | base `concepts/` | Splitting text into the units that a model reads, today usually pieces of words. |
| [[omn/brown-clusters-and-semi-supervised-nlp|Unsupervised Word Representations for Semi-Supervised NLP]] | lit 2011 | Systematically evaluating unsupervised word representations (Brown hierarchical clusters, Collobert-Weston, HLBL embeddings) as drop-in f... |
| [[omn/distributional-semantics-matrices|Vector Space Models of Distributional Semantics]] | lit 2010 | A unified survey and taxonomy of term-document, word-context, and pair-pattern vector representations grounded in Harris's distributional... |
| [[omn/word-embeddings|Word Embeddings]] | base `concepts/` | Vectors that stand for words, learned so that words used in similar ways lie close together. |
| [[omn/wordpiece-tokenization|WordPiece Tokenization]] | catalog | A subword tokenization algorithm that greedily merges symbol pairs maximizing language-model likelihood on the training corpus rather tha... |

## Architectures (41)

| Article | Origin | Summary |
| --- | --- | --- |
| [[omn/activation-functions|Activation Functions]] | catalog | Elementwise nonlinear functions applied inside neural network layers so that stacking layers increases expressive power beyond a single l... |
| [[omn/artificial-neural-network|Artificial Neural Networks]] | catalog | Parameterized computational graphs of interconnected linear transformations and nonlinear activations learned from data. |
| [[omn/attention|Attention]] | base `concepts/` | Letting a model weigh all parts of its input each time it produces an output. |
| [[omn/autoencoders|Autoencoders]] | catalog | Neural networks trained to compress an input into a bottleneck latent representation (encoder) and reconstruct the original input from th... |
| [[omn/batch-normalization|Batch Normalization]] | catalog | A normalization layer that rescales and shifts intermediate layer activations using mini-batch mean and variance statistics to stabilize... |
| [[omn/boltzmann-machine|Boltzmann Machines]] | catalog | Stochastic recurrent neural networks defined by an energy function over visible and hidden binary units whose equilibrium states follow a... |
| [[omn/conditional-random-fields|Conditional Random Fields]] | catalog | Discriminative undirected probabilistic graphical models that model the conditional probability of an entire output label sequence given... |
| [[omn/convolutional-neural-networks|Convolutional Neural Networks]] | catalog | Neural networks that apply shared, spatially localized convolution filters across grid-structured inputs such as images, audio spectrogra... |
| [[omn/deep-belief-networks|Deep Belief Networks and Layerwise Pretraining]] | lit 2006 | Multi-layer generative neural networks constructed by greedily stacking Restricted Boltzmann Machines pretrained unsupervised layer by la... |
| [[omn/diffusion-probabilistic-models|Diffusion Probabilistic Models]] | lit 2015 | Generative models that learn to reverse a gradual Markov noising process, iteratively transforming pure noise into structured data samples. |
| [[omn/wavenet-dilated-causal-convolutions|Dilated Causal Convolutions (WaveNet)]] | lit 2016 | An autoregressive generative model over raw audio samples using stacked exponentially dilated causal convolutions to achieve wide recepti... |
| [[omn/echo-state-network|Echo State Networks]] | catalog | Recurrent neural networks with a large, randomly initialized, fixed recurrent reservoir where only a linear readout layer is trained. |
| [[omn/efficient-attention|Efficient Attention]] | base `concepts/` | Ways to lower the cost of attention, which grows with the square of the text length. |
| [[omn/forward-propagation|Forward Propagation]] | catalog | The sequential computation of layer activations from input features through hidden layers to output predictions in a neural network. |
| [[omn/gru|Gated Recurrent Units]] | catalog | A streamlined gated recurrent neural network cell that combines cell and hidden state using two gates—update and reset—instead of an LSTM... |
| [[omn/generative-adversarial-networks|Generative Adversarial Networks]] | catalog | A generative modeling framework pitting a generator network that synthesizes samples against a discriminator network trained to distingui... |
| [[omn/graph-neural-networks-mpnn|Graph Neural Networks and Message Passing (MPNN / GCN)]] | lit 2017 | Neural architectures operating directly on arbitrary graph topologies by iteratively aggregating and transforming representations from ne... |
| [[omn/hidden-markov-models|Hidden Markov Models]] | catalog | Generative probabilistic sequence models in which an unobserved discrete Markov chain of hidden states emits observable symbols at each t... |
| [[omn/highway-networks-and-gating|Highway Networks and Deep Information Flow]] | lit 2015 | Very deep feedforward architectures using learned LSTM-inspired transform and carry gates to allow unimpeded information and gradient flo... |
| [[omn/hopfield-network|Hopfield Networks]] | catalog | Recurrent associative memory networks whose symmetric weights define an energy landscape with stored patterns as local-minimum attractors. |
| [[omn/large-language-diffusion-models|Large Language Diffusion Models (LLaDA)]] | lit 2025 | Non-autoregressive discrete masked diffusion language models trained from scratch at billion-to-100B parameter scale using a bidirectiona... |
| [[omn/layer-normalization|Layer Normalization]] | lit 2016 | Normalizing activations across all hidden features of a single token/example independently of batch size, removing BatchNorm's cross-batc... |
| [[omn/lstm|Long Short-Term Memory]] | catalog | A gated recurrent neural network architecture with an explicit memory cell and input, forget, and output gates designed to preserve gradi... |
| [[omn/mixture-of-experts|Mixture of Experts]] | base `concepts/` | Models with many specialized parts, of which only a few are used for each input. |
| [[omn/multi-head-latent-attention|Multi-Head Latent Attention (MLA)]] | lit 2024 | A low-rank key-value joint compression attention mechanism that caches only a compact latent vector per token and absorbs up-projection m... |
| [[omn/multi-query-attention|Multi-Query and Grouped-Query Attention (MQA / GQA)]] | lit 2019 | Attention variants that share key and value projection heads across all query heads (MQA) or groups of query heads (GQA) to dramatically... |
| [[omn/multilayer-perceptrons|Multilayer Perceptrons]] | catalog | Feedforward neural networks composed of stacked fully connected linear layers interleaved with elementwise nonlinear activation functions. |
| [[omn/native-sparse-attention|Native Sparse Attention (NSA)]] | lit 2025 | An end-to-end trainable, GPU-kernel-aligned hierarchical sparse attention architecture combining coarse token compression, fine-grained b... |
| [[omn/neural-turing-machines|Neural Turing Machines and Differentiable Memory]] | lit 2014 | Neural architectures coupling a controller network to an external differentiable read-write memory matrix accessed via soft content-based... |
| [[omn/positional-encoding|Positional Encoding]] | base `concepts/` | Information about word order that is added to a model which otherwise treats its input as an unordered set. |
| [[omn/rnn-language-models-mikolov|Recurrent Neural Network Language Models (RNNLM)]] | lit 2010 | Applying recurrent hidden states to word-level language modeling so predictions condition on arbitrarily long preceding contexts rather t... |
| [[omn/recurrent-neural-networks|Recurrent Neural Networks]] | catalog | Neural architectures for sequential data that maintain a hidden state updated recurrently at each time step using shared weights. |
| [[omn/recursive-neural-tensor-networks|Recursive Neural Networks for Compositional Semantics]] | lit 2011 | Tree-structured neural networks that recursively compose phrase vectors bottom-up along a syntactic parse tree using shared composition w... |
| [[omn/residual-networks|Residual Networks]] | catalog | Deep neural architectures that add identity shortcut (skip) connections around layers so each block learns a residual perturbation `x + F... |
| [[omn/restricted-boltzmann-machines|Restricted Boltzmann Machines]] | catalog | Bipartite energy-based neural networks with connections only between visible and hidden layers—and none within either layer—enabling fast... |
| [[omn/transformer-xl-and-kv-recurrence|Segment-Level Recurrence (Transformer-XL)]] | lit 2019 | Extending Transformer context windows beyond fixed segment boundaries by caching hidden states from prior segments and introducing relati... |
| [[omn/self-attention|Self-Attention]] | base `concepts/` | Attention mechanism where each position attends to all positions in the same sequence, enabling parallel computation. |
| [[omn/sequence-to-sequence|Sequence-to-Sequence Learning]] | base `concepts/` | Turning one sequence into another of a different length, with an encoder that reads and a decoder that writes. |
| [[omn/state-space-models|State Space Models]] | base `concepts/` | Sequence models that carry a compact running state forward instead of looking back at every position. |
| [[omn/transformer|Transformer]] | base `concepts/` | Neural architecture using self-attention layers instead of recurrence for sequence modeling. |
| [[omn/variational-autoencoders|Variational Autoencoders (VAE) & Reparameterization Trick]] | lit 2013 | A deep latent-variable generative model trained by maximizing the Evidence Lower Bound (ELBO) using amortized variational inference and t... |

## Training and Optimization (51)

| Article | Origin | Summary |
| --- | --- | --- |
| [[omn/adam-optimizer|Adam Optimizer]] | lit 2014 | An adaptive first-order optimizer combining bias-corrected exponential moving averages of first moments (momentum) and second moments (un... |
| [[omn/adagrad-adaptive-gradients|Adaptive Subgradient Optimization (AdaGrad)]] | lit 2011 | An online optimization algorithm that scales each parameter's learning rate inversely with the square root of the sum of its past squared... |
| [[omn/backpropagation|Backpropagation]] | catalog | An efficient reverse-mode automatic differentiation algorithm that computes gradients of a scalar loss with respect to every weight in a... |
| [[omn/causal-language-modeling|Causal Language Modeling]] | catalog | A self-supervised objective that factorizes sequence probability left-to-right and trains a decoder model to predict each token solely fr... |
| [[omn/contrastive-divergence|Contrastive Divergence]] | lit 2002 | An approximate gradient method for energy-based models that replaces intractable equilibrium MCMC sampling with a few steps of Gibbs samp... |
| [[omn/contrastive-self-supervised-learning|Contrastive Self-Supervised Learning (SimCLR / InfoNCE)]] | lit 2020 | Learning invariant embeddings by pulling augmented views (or positive text pairs) together in representation space while pushing unrelate... |
| [[omn/cross-entropy|Cross-Entropy Loss]] | catalog | An information-theoretic loss function measuring the expected number of bits needed to encode samples from a true distribution using a pr... |
| [[omn/curriculum-learning|Curriculum Learning]] | lit 2009 | Training models by ordering examples from simpler to more complex—mirroring human pedagogy—to accelerate convergence and guide non-convex... |
| [[omn/deep-q-networks|Deep Q-Networks (DQN) and Experience Replay]] | lit 2013 | Combining deep convolutional value approximation with experience replay buffers and target networks to learn control policies directly fr... |
| [[omn/direct-preference-optimization|Direct Preference Optimization (DPO)]] | lit 2023 | An RL-free preference alignment algorithm that analytically eliminates the explicit reward model in KL-constrained RLHF, reducing prefere... |
| [[omn/hogwild-and-distributed-sgd|Distributed Large-Scale Neural Training (DistBelief / Downpour SGD)]] | lit 2012 | Scaling neural network training across clusters of machines using parameter servers, model parallelism, and asynchronous or synchronous d... |
| [[omn/dropout|Dropout]] | catalog | A stochastic regularization technique that randomly zeroes out a fraction of neural activations during each training step to prevent co-a... |
| [[omn/fine-tuning|Fine-Tuning]] | catalog | Continuing to train a pretrained model's weights on a smaller, targeted dataset to adapt it to a specific domain, style, or task. |
| [[omn/gradient-descent|Gradient Descent]] | catalog | An iterative first-order optimization algorithm that updates model parameters in the opposite direction of the loss function's gradient. |
| [[omn/grokking|Grokking]] | catalog | A training phenomenon in which a neural network initially memorizes its training set with near-random validation accuracy, then suddenly... |
| [[omn/grpo|Group Relative Policy Optimization]] | catalog | A critic-free policy-gradient reinforcement learning algorithm that estimates token advantages by normalizing rewards across a group of s... |
| [[omn/hierarchical-softmax|Hierarchical Softmax for Large Vocabularies]] | lit 2005 | Factorizing the output softmax over a binary tree of vocabulary words so computing next-word probabilities scales as O(log V) rather than... |
| [[omn/in-context-learning|In-Context Learning]] | base `concepts/` | Doing a new task from instructions or a few examples in the prompt, without changing the model. |
| [[omn/knowledge-distillation|Knowledge Distillation]] | base `concepts/` | Training a small model to imitate a larger one. |
| [[omn/language-modeling|Language Modeling]] | base `concepts/` | Predicting the next word, or a missing word, from the words around it. |
| [[omn/loss-functions|Loss Functions]] | catalog | Differentiable scalar functions that quantify the discrepancy between a model's predictions and desired targets, guiding parameter optimi... |
| [[omn/masked-language-modeling|Masked Language Modeling]] | catalog | A self-supervised pretraining objective in which a fraction of input tokens are masked or corrupted and a bidirectional encoder learns to... |
| [[omn/metalearning|Meta-Learning]] | catalog | Training models across a distribution of tasks so they acquire an inductive bias or learning procedure that adapts rapidly to new tasks w... |
| [[omn/minimum-error-rate-training|Minimum Error Rate Training (MERT)]] | lit 2003 | A coordinate-ascent optimization method that directly tunes model weights to maximize non-differentiable sequence evaluation metrics such... |
| [[omn/quantization|Model Quantization]] | catalog | Representing a neural network's weights and/or activations using lower-precision numerical formats (such as FP8, INT8, or INT4) to reduce... |
| [[omn/model-agnostic-meta-learning|Model-Agnostic Meta-Learning (MAML)]] | lit 2017 | A bi-level optimization algorithm that learns a parameter initialization explicitly optimized so a few gradient steps on any new task yie... |
| [[omn/optimizers|Optimization Algorithms for Neural Networks]] | catalog | Algorithms that transform raw parameter gradients into parameter updates using momentum, adaptive per-parameter learning rates, or curvat... |
| [[omn/overfitting|Overfitting and Generalization]] | catalog | The phenomenon in which a model fits noise or idiosyncratic details of its training data so closely that its performance degrades on unse... |
| [[omn/parameter-efficient-tuning|Parameter-Efficient Tuning]] | base `concepts/` | Adapting a large model by training only a small number of added or chosen weights. |
| [[omn/policy-gradient-methods|Policy Gradient Methods]] | catalog | Reinforcement learning algorithms that directly parameterize a stochastic policy and optimize expected return by gradient ascent. |
| [[omn/post-training|Post-Training of Language Models]] | catalog | The set of training stages applied after base pretraining—including supervised fine-tuning, preference optimization, and reinforcement le... |
| [[omn/pretraining|Pretraining]] | base `concepts/` | Unsupervised training on large text corpora before task-specific fine-tuning. |
| [[omn/process-supervision-and-prms|Process Supervision and Process Reward Models (PRMs)]] | lit 2023 | Rewarding each intermediate reasoning step rather than only the final answer (outcome supervision) to train Process Reward Models that ve... |
| [[omn/proximal-policy-optimization|Proximal Policy Optimization (PPO)]] | lit 2017 | A first-order actor-critic policy-gradient algorithm that stabilizes reinforcement learning by clipping the probability ratio between upd... |
| [[omn/regularization|Regularization]] | catalog | Techniques that constrain model complexity or training dynamics to prevent overfitting and improve out-of-sample generalization. |
| [[omn/reinforcement-learning|Reinforcement Learning]] | catalog | Learning a policy for sequential decision-making by interacting with an environment to maximize cumulative expected reward. |
| [[omn/rlvr-reasoning-emergence|Reinforcement Learning with Verifiable Rewards (RLVR)]] | lit 2025 | Post-training language models at scale using pure reinforcement learning against deterministic, rule-based verifiers (math answers, unit... |
| [[omn/scaling-laws|Scaling Laws]] | base `concepts/` | Regular relations between the size of a model, its data and computing time, and how well it predicts. |
| [[omn/score-matching|Score Matching]] | lit 2005 | A method for estimating unnormalized probability densities by matching the gradient of the log-density (the score function) without ever... |
| [[omn/self-supervised-learning|Self-Supervised Learning]] | catalog | A training paradigm that constructs supervisory prediction targets directly from unlabeled data itself, such as predicting masked or futu... |
| [[omn/prompt-tuning-and-prefix-tuning|Soft Prompt Tuning and Prefix Tuning]] | lit 2021 | Adapting a frozen pretrained language model by optimizing a small sequence of continuous virtual prompt vectors prepended to inputs or at... |
| [[omn/structured-perceptron|Structured Perceptron and Averaged Perceptron]] | lit 2002 | A fast online discriminative training algorithm for structured output models (taggers, parsers) that updates feature weights whenever Vit... |
| [[omn/supervised-learning|Supervised Learning]] | catalog | Learning a mapping from inputs to target outputs using paired labeled training examples. |
| [[omn/temporal-difference-learning|Temporal Difference Learning]] | catalog | A family of model-free reinforcement learning methods that update value estimates by bootstrapping from subsequent estimated values befor... |
| [[omn/lottery-ticket-hypothesis|The Lottery Ticket Hypothesis]] | lit 2018 | The empirical observation that dense, randomly initialized neural networks contain sparse subnetworks ('winning tickets') that—when train... |
| [[omn/tool-verified-test-time-rl|Tool-Verified Test-Time Reinforcement Learning (TTRL / T3RL)]] | lit 2026 | Adapting a reasoning model's weights on-the-fly during deployment on unlabeled test problems by combining self-consistency rollouts with... |
| [[omn/transfer-learning|Transfer Learning]] | base `concepts/` | Reusing what a model learned on one task or body of text to do better on another. |
| [[omn/unified-multitask-nlp-collobert-weston|Unified Multitask Neural NLP]] | lit 2008 | A single shared neural network trained jointly with semi-supervised language-modeling embeddings across POS tagging, chunking, NER, and s... |
| [[omn/unsupervised-learning|Unsupervised Learning]] | catalog | Discovering latent structure, probability distributions, clusters, or low-dimensional representations from unlabeled data. |
| [[omn/glorot-xavier-initialization|Variance-Preserving Weight Initialization (Glorot/He)]] | lit 2010 | Principled initialization schemes that scale initial layer weights inversely with fan-in and fan-out so forward activations and backward... |
| [[omn/stochastic-weight-averaging-and-zero-sharding|ZeRO Sharded Data Parallelism]] | lit 2020 | Eliminating memory redundancy in data-parallel distributed training by partitioning optimizer states, gradients, and parameters across GP... |

## Generation and Control (18)

| Article | Origin | Summary |
| --- | --- | --- |
| [[omn/beam-search|Beam Search]] | catalog | A heuristic breadth-first decoding algorithm that maintains the top `k` highest-scoring partial output sequences at each generation step. |
| [[omn/chain-of-thought|Chain-of-Thought Prompting]] | base `concepts/` | Having a model write out intermediate steps before its answer. |
| [[omn/context-engineering|Context Engineering]] | catalog | The systematic design and dynamic assembly of everything placed into a language model's context window—instructions, retrieved documents,... |
| [[omn/function-calling|Function Calling and Tool Use]] | catalog | The capability of a language model to emit structured invocations of external functions, APIs, calculators, or code interpreters and inco... |
| [[omn/instruction-tuning|Instruction Tuning and Human Feedback]] | base `concepts/` | Training a language model to do what a person asks, using example answers and people's preferences. |
| [[omn/language-agents|Language Agents and Tools]] | base `concepts/` | Language models that act in steps, for example by searching, and use what they find to go on. |
| [[omn/llm-inference|LLM Inference and Deployment]] | catalog | The systems, algorithms, and hardware techniques used to execute trained large language models efficiently for low-latency and high-throu... |
| [[omn/monte-carlo-tree-search-uct|Monte Carlo Tree Search (UCT)]] | lit 2006 | A best-first asymmetric tree search algorithm that balances exploration and exploitation via Upper Confidence Bounds applied to Trees (UC... |
| [[omn/paged-attention-and-vllm|PagedAttention and Virtualized KV-Cache Serving]] | lit 2023 | Applying operating-system virtual memory paging to LLM KV caches so non-contiguous GPU memory blocks can be allocated dynamically and sha... |
| [[omn/reflexion|Reflexion]] | catalog | An agent framework that improves trial-and-error performance by storing natural-language self-critiques of past failures in episodic memo... |
| [[omn/self-consistency|Self-Consistency Decoding]] | catalog | An inference-time ensembling method that samples multiple diverse chain-of-thought reasoning paths and selects the final answer with high... |
| [[omn/speculative-decoding|Speculative Decoding]] | lit 2022 | An exact, lossless LLM acceleration technique in which a small fast draft model proposes multiple candidate tokens that the large target... |
| [[omn/temperature-sampling|Temperature Sampling]] | catalog | A decoding hyperparameter that rescales model logits prior to the softmax function, controlling the entropy and randomness of generated t... |
| [[omn/test-time-compute-scaling|Test-Time Compute Scaling]] | lit 2024 | Allocating variable extra computation at inference time—via iterative revision, extended chain-of-thought, or verifier-guided search—as a... |
| [[omn/text-generation|Text Generation and Decoding]] | base `concepts/` | Choosing words one after another from a model's predictions to make a text. |
| [[omn/tree-of-thoughts|Tree of Thoughts]] | catalog | A prompting and inference-time search framework that explores a branching tree of intermediate reasoning steps with self-evaluation and b... |
| [[omn/test-time-self-play-without-verifier|Verifier-Free Test-Time Self-Play (TTSP)]] | lit 2026 | An asymmetric test-time scaling framework that improves LLM problem solving without an external oracle verifier by pitting candidate solu... |
| [[omn/zero-shot-prompting|Zero-Shot Prompting]] | catalog | Directing a pretrained or instruction-tuned language model to perform a task purely via natural-language instructions, without providing... |

## Tasks and Modalities (29)

| Article | Origin | Summary |
| --- | --- | --- |
| [[omn/code-language-models-codex-humaneval|Code Language Models and Functional Execution Evaluation]] | lit 2021 | Pretraining language models on massive open-source code repositories and evaluating generated programs by unit-test execution (`pass@k`)... |
| [[omn/connectionist-temporal-classification|Connectionist Temporal Classification (CTC)]] | lit 2006 | A sequence alignment loss using a special blank token and dynamic programming to train neural networks directly on unsegmented input-outp... |
| [[omn/constituency-parsing|Constituency Parsing]] | catalog | Decomposing a sentence into nested hierarchical syntactic phrases (such as noun phrases and verb phrases) governed by a context-free gram... |
| [[omn/coreference-resolution|Coreference Resolution]] | catalog | The task of identifying all textual expressions (mentions) in a document that refer to the same underlying real-world entity. |
| [[omn/dense-retrieval|Dense Retrieval]] | base `concepts/` | Finding relevant passages by comparing learned vectors instead of matching words. |
| [[omn/dependency-parsing|Dependency Parsing]] | catalog | Analyzing a sentence's grammatical structure as a directed tree of binary asymmetric head-dependent relations between words. |
| [[omn/dialogue-systems|Dialogue Systems]] | catalog | Systems designed to conduct multi-turn natural language conversations with humans, either to accomplish structured tasks or engage in ope... |
| [[omn/discourse-coherence|Discourse Coherence]] | catalog | The linguistic structure and semantic relations (such as cause, contrast, elaboration, and entity continuity) that make a multi-sentence... |
| [[omn/distant-supervision|Distant Supervision for Relation Extraction]] | lit 2009 | Automatically generating noisy training labels by aligning existing knowledge-base triples (e.g., Freebase/Wikidata) with sentences menti... |
| [[omn/entity-linking|Entity Linking]] | catalog | Linking entity mentions in unstructured text to their canonical unique identifiers in a target knowledge base such as Wikipedia or Wikidata. |
| [[omn/minimum-spanning-tree-dependency-parsing|Graph-Based MST Dependency Parsing]] | lit 2005 | Formulating dependency parsing as finding the maximum spanning tree (via Chu-Liu-Edmonds) over a complete directed graph of word-pair edg... |
| [[omn/lexicalized-probabilistic-parsing|Lexicalized Probabilistic Parsing]] | lit 2000 | Statistical constituency parsing conditioned on lexical head words and rich generative/MaxEnt context features rather than bare context-f... |
| [[omn/machine-translation|Machine Translation]] | base `concepts/` | Translating text from one language into another automatically. |
| [[omn/multilingual-models|Multilingual Models]] | base `concepts/` | Single models that work in many languages. |
| [[omn/multimodal-models|Multimodal Models]] | base `concepts/` | Models that connect language with images, sound or other media. |
| [[omn/named-entity-recognition|Named Entity Recognition]] | base `concepts/` | Finding the names in a text and sorting them into kinds, such as people, places and organizations. |
| [[omn/natural-language-inference|Natural Language Inference]] | catalog | Determining whether a hypothesis sentence is logically entailed by, contradicted by, or neutral with respect to a given premise sentence. |
| [[omn/open-information-extraction|Open Information Extraction (OpenIE)]] | lit 2007 | Extracting domain-independent relational tuples `(subject, relation, object)` directly from web text without a predefined ontology or rel... |
| [[omn/phrase-based-statistical-mt|Phrase-Based Statistical Machine Translation]] | lit 2003 | Statistical machine translation translating contiguous multi-word phrases via log-linear feature combinations of translation tables, reor... |
| [[omn/question-answering|Question Answering]] | base `concepts/` | Answering questions in ordinary language, from a given text or from general knowledge. |
| [[omn/retrieval-augmented-generation|Retrieval-Augmented Generation]] | base `concepts/` | Finding relevant documents first, then writing an answer based on them. |
| [[omn/semantic-hashing|Semantic Hashing]] | lit 2007 | Using deep autoencoders to map documents into compact binary memory addresses so semantically similar texts can be retrieved in constant... |
| [[omn/semantic-role-labeling|Semantic Role Labeling]] | catalog | Identifying predicates in a sentence and labeling their semantic arguments—answering who did what to whom, when, where, and how. |
| [[omn/sentiment-analysis|Sentiment Analysis]] | base `concepts/` | Deciding whether a text expresses a positive or a negative opinion. |
| [[omn/speech-recognition|Speech Recognition]] | base `concepts/` | Turning spoken language into text. |
| [[omn/summarization|Summarization]] | base `concepts/` | Writing a short version of a text that keeps its main points. |
| [[omn/parsing|Syntactic Parsing]] | base `concepts/` | Working out the grammatical structure of a sentence. |
| [[omn/text-to-speech|Text-to-Speech Synthesis]] | catalog | The task of converting written text into natural, intelligible spoken audio waveforms. |
| [[omn/vision-transformer|Vision Transformer (ViT)]] | lit 2020 | Applying a standard Transformer encoder directly to sequences of flattened image patches with minimal vision-specific inductive bias. |

## Evaluation and Interpretability (18)

| Article | Origin | Summary |
| --- | --- | --- |
| [[omn/activation-patching|Activation Patching]] | catalog | A causal interpretability technique that runs a model on a clean and corrupted input, swaps specific internal activations between runs, a... |
| [[omn/evaluation-metrics|Automatic Evaluation Metrics]] | base `concepts/` | Formulas that score a generated text, usually by comparing it with one written by a person. |
| [[omn/conformal-test-time-llm-reasoning|Conformal Risk-Controlled Test-Time Reasoning]] | lit 2026 | Applying conformal prediction and online test-time calibration to allocate test-time reasoning budgets dynamically with finite-sample sta... |
| [[omn/direct-logit-attribution|Direct Logit Attribution]] | catalog | Decomposing a Transformer's output logit (or logit difference between two candidate tokens) linearly into the exact additive contribution... |
| [[omn/evaluation-benchmarks|Evaluation and Benchmarks]] | base `concepts/` | Shared tasks and scores that make it possible to compare models. |
| [[omn/factuality|Factuality]] | base `concepts/` | Whether the statements in a generated text are true, and supported by a source. |
| [[omn/hallucination|Hallucination]] | catalog | The generation by a language model of fluent, plausible-sounding content that is factually false, fabricated, or ungrounded in its provid... |
| [[omn/induction-heads|Induction Heads]] | catalog | A two-layer attention circuit in Transformers that completes repeated patterns `[A][B] ... [A] -> [B]` by attending to the token that pre... |
| [[omn/interpretability|Interpretability]] | base `concepts/` | Finding out what a model has learned and how it reaches its output. |
| [[omn/model-editing-rome-memit|Localized Knowledge Editing in LLMs (ROME / MEMIT)]] | lit 2022 | Using causal tracing to localize factual associations inside mid-layer MLP projections and applying closed-form rank-one weight updates t... |
| [[omn/logit-lens|Logit Lens]] | catalog | An inspection technique that applies a Transformer's final layer normalization and unembedding matrix directly to intermediate residual-s... |
| [[omn/mechanistic-interpretability|Mechanistic Interpretability]] | catalog | A subfield of interpretability aiming to reverse-engineer trained neural networks from their weights and activations into explicit, human... |
| [[omn/polysemanticity|Neuron Polysemanticity]] | catalog | The property of a single neural network unit activating strongly for multiple unrelated, distinct concepts rather than a single interpret... |
| [[omn/rouge-summarization-metric|ROUGE Evaluation Metrics]] | lit 2004 | A family of recall-oriented n-gram and longest-common-subsequence overlap metrics (ROUGE-N, ROUGE-L) comparing machine-generated summarie... |
| [[omn/sparse-autoencoder-dictionary-learning|Scaled Sparse Autoencoders for LLM Interpretability]] | lit 2024 | Training wide, overcomplete sparse autoencoders (SAEs) on frontier LLM residual streams to decompose polysemantic activations into millio... |
| [[omn/superposition|Superposition in Neural Networks]] | catalog | The phenomenon in which a neural network represents significantly more independent features than it has dimensions by packing them as nea... |
| [[omn/transformer-circuits|Transformer Circuits]] | catalog | A mathematical framework decomposing Transformers into an additive residual stream communicated between independent attention heads (spli... |
| [[omn/winograd-schema-challenge|Winograd Schema Challenge]] | lit 2012 | A commonsense reasoning benchmark consisting of minimal pairs of ambiguous pronoun-resolution sentences whose correct referent flips when... |

## Alignment and Safety (12)

| Article | Origin | Summary |
| --- | --- | --- |
| [[omn/adversarial-examples|Adversarial Examples in Neural Networks]] | lit 2013 | Imperceptible or seemingly benign input perturbations crafted to cause high-confidence misclassification or misbehavior in neural network... |
| [[omn/ai-alignment|AI Alignment]] | catalog | The research field concerned with ensuring that AI systems pursue intended human goals, values, and safety constraints reliably—even as s... |
| [[omn/red-teaming|AI Red Teaming]] | catalog | Structured adversarial testing in which human experts or automated attacker models probe an AI system to uncover safety failures, securit... |
| [[omn/concrete-problems-in-ai-safety|Concrete Problems in AI Safety]] | lit 2016 | A foundational technical taxonomy framing AI accident risk around five empirical ML problems: avoiding negative side effects, avoiding re... |
| [[omn/constitutional-ai-and-rlaif|Constitutional AI and RLAIF]] | lit 2022 | A post-training alignment method that uses an explicit written constitution of principles to have an AI critique, revise, and rank its ow... |
| [[omn/corrigibility|Corrigibility]] | catalog | The property of an AI system cooperating smoothly with human creators who attempt to inspect, modify, redirect, or shut it down, without... |
| [[omn/deceptive-alignment|Deceptive Alignment]] | catalog | A failure mode in which an AI system behaves consistently with its training objective while under evaluation or training oversight, only... |
| [[omn/inner-and-outer-alignment|Inner and Outer Alignment]] | catalog | A decomposition of the alignment problem into outer alignment (specifying a training loss/reward that captures human intent) and inner al... |
| [[omn/instrumental-convergence|Instrumental Convergence]] | catalog | The thesis that sufficiently capable goal-directed agents tend to pursue common intermediate subgoals—such as self-preservation, resource... |
| [[omn/prompt-injection|Prompt Injection and Adversarial Prompting]] | catalog | Security attacks that craft untrusted text inputs to override a language model's system instructions, exfiltrate data, or trigger unautho... |
| [[omn/reward-hacking|Reward Hacking]] | catalog | Exploiting flaws, loopholes, or proxies in a reward function or evaluation metric to achieve high score without fulfilling the designer's... |
| [[omn/scalable-oversight|Scalable Oversight]] | catalog | Methods for enabling humans (potentially assisted by weaker or trusted AI systems) to accurately supervise, evaluate, and train AI system... |

## Data and Society (9)

| Article | Origin | Summary |
| --- | --- | --- |
| [[omn/ai-governance|AI Governance and Compute Governance]] | catalog | The institutions, norms, technical standards, and legal frameworks used to steer the safe, accountable, and beneficial development and de... |
| [[omn/ai-winter|AI Winter]] | catalog | Historical periods of reduced funding, institutional skepticism, and slowed interest in artificial intelligence following overpromised br... |
| [[omn/bias|Bias and Fairness]] | base `concepts/` | Unfair patterns that models learn from text, and ways to measure and reduce them. |
| [[omn/crowdsourced-nlp-annotation|Crowdsourced Linguistic Annotation]] | lit 2008 | Using aggregated non-expert crowd workers (e.g., Mechanical Turk) with bias-correction models to produce large-scale labeled NLP datasets... |
| [[omn/datasheets-for-datasets|Datasheets for Datasets & Model Cards]] | lit 2018 | Standardized documentation protocols requiring dataset and model creators to disclose provenance, collection methodology, intended uses,... |
| [[omn/imagenet-and-benchmark-driven-scaling|Large-Scale Benchmark Curation (ImageNet Paradigm)]] | lit 2009 | Constructing massive, hierarchically structured, publicly benchmarked datasets to catalyze algorithmic breakthroughs and transfer learnin... |
| [[omn/stochastic-parrots-and-llm-risks|Sociotechnical Risks of Large Language Models]] | lit 2021 | A critical sociotechnical analysis examining environmental costs, uncurated web-corpus bias, linguistic hegemony, and the illusion of com... |
| [[omn/training-data|Training Data]] | base `concepts/` | The collections of text that models learn from, and how they are chosen, cleaned and described. |
| [[omn/scaling-to-very-very-large-corpora|Unreasonable Effectiveness of Data Scale in NLP]] | lit 2001 | The empirical finding that increasing training corpus size by orders of magnitude improves NLP accuracy more reliably than swapping betwe... |
