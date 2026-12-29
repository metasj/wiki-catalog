---
title: "Literature Gap Brainstorm (2000–2026)"
type: index
tags: [omn, literature, timeline, index]
---

# Landmark Literature Topics Missing from Surveyed Wikis (2000–2026)

Systematic year-by-year audit across all **27 years from 2000 through 2026** (**81 topics**, 3 per year) identifying influential AI, ML, NLP, and language-model breakthroughs not already covered by the 40 base `concepts/` pages or the 12 cataloged wikis' curated selections. Every topic is integrated into [[omn/union-index|the Union Index]] with its primary literature link and given its own short summary page in `omn/`.

## Step 6 Cost & Feasibility Assessment: Generating Summaries Inline

> [!note] Decision: Generate short summary pages inline during expansion
> - **Token budget:** A crisp, Naiad-style concept stub (`Definition`, `Historical significance`, `Primary literature`, `Open questions`, `Connections`) averages **~160 words (~230–320 output tokens)**.
> - **Total batch cost:** Across all **81 topics**, generating complete individual pages takes **~22,000–26,000 output tokens**—roughly **\$0.05–\$0.40** on current frontier/mid-tier APIs (and negligible marginal latency when produced alongside the brainstorm itself).
> - **Why do it immediately:** Generating summaries at index-expansion time avoids accumulating hundreds of empty redlinks, locks in verified primary citations while the research context is hot, and immediately makes every year from 2000 to 2026 searchable via Naiad's SQLite FTS5 index.
> - **When to defer:** Only full multi-section survey articles (>1,500 words with figure reproduction and multi-paper contradiction ledgers) warrant a separate asynchronous pass.

## Chronological Index (2000–2026)

### 2000

- **[[omn/neural-probabilistic-language-models|Neural Probabilistic Language Models]]** — The foundational architecture that jointly learns continuous distributed word feature vectors and a neural probability function over word sequences to overcome the curse of dimensionality in n-gram models. *Source:* [Bengio, Ducharme, Vincent, & Jauvin (2000/2003), A Neural Probabilistic Language Model, NeurIPS 2000 / JMLR 3:1137–1155](https://www.jmlr.org/papers/v3/bengio03a.html).
- **[[omn/isomap-and-locally-linear-embedding|Nonlinear Manifold Learning (Isomap & LLE)]]** — Geometric algorithms (Isomap, Locally Linear Embedding) that recover low-dimensional nonlinear manifolds embedded in high-dimensional observation spaces by preserving geodesic or local neighborhood structure. *Source:* [Tenenbaum, de Silva, & Langford (2000), A Global Geometric Framework for Nonlinear Dimensionality Reduction, Science 290(5500):2319–2323](https://doi.org/10.1126/science.290.5500.2319).
- **[[omn/lexicalized-probabilistic-parsing|Lexicalized Probabilistic Parsing]]** — Statistical constituency parsing conditioned on lexical head words and rich generative/MaxEnt context features rather than bare context-free nonterminals. *Source:* [Charniak (2000), A Maximum-Entropy-Inspired Parser, NAACL 2000](https://aclanthology.org/A00-2018/).

### 2001

- **[[omn/scaling-to-very-very-large-corpora|Unreasonable Effectiveness of Data Scale in NLP]]** — The empirical finding that increasing training corpus size by orders of magnitude improves NLP accuracy more reliably than swapping between competing model families on small datasets. *Source:* [Banko & Brill (2001), Scaling to Very Very Large Corpora for Natural Language Disambiguation, ACL 2001](https://aclanthology.org/P01-1005/).
- **[[omn/gradient-boosting-machines|Gradient Boosting Machines]]** — An ensemble learning framework that builds additive models sequentially by fitting each new weak learner (typically a regression tree) to the negative gradient of a differentiable loss function. *Source:* [Friedman (2001), Greedy Function Approximation: A Gradient Boosting Machine, Annals of Statistics 29(5):1189–1232](https://doi.org/10.1214/aos/1013203451).
- **[[omn/viola-jones-cascaded-detection|Cascaded Real-Time Feature Classifiers]]** — An attentional cascade architecture that applies cheap early-exit classifiers to reject easy negatives quickly and reserves heavy computation for hard ambiguous inputs. *Source:* [Viola & Jones (2001), Rapid Object Detection using a Boosted Cascade of Simple Features, CVPR 2001](https://doi.org/10.1109/CVPR.2001.990517).

### 2002

- **[[omn/structured-perceptron|Structured Perceptron and Averaged Perceptron]]** — A fast online discriminative training algorithm for structured output models (taggers, parsers) that updates feature weights whenever Viterbi decoding disagrees with the gold structure. *Source:* [Collins (2002), Discriminative Training Methods for Hidden Markov Models: Theory and Experiments with Perceptron Algorithms, EMNLP 2002](https://aclanthology.org/W02-1001/).
- **[[omn/contrastive-divergence|Contrastive Divergence]]** — An approximate gradient method for energy-based models that replaces intractable equilibrium MCMC sampling with a few steps of Gibbs sampling initialized at the training data. *Source:* [Hinton (2002), Training Products of Experts by Minimizing Contrastive Divergence, Neural Computation 14(8):1771–1800](https://doi.org/10.1162/089976602760128018).
- **[[omn/kernel-methods-and-rkhs|Reproducing Kernel Hilbert Spaces in ML]]** — The functional-analytic framework characterizing positive-definite kernel functions as inner products in high-dimensional Hilbert spaces, unifying SVMs, Gaussian processes, and kernel PCA. *Source:* [Schölkopf & Smola (2002), Learning with Kernels: Support Vector Machines, Regularization, Optimization, and Beyond, MIT Press](https://mitpress.mit.edu/9780262536578/learning-with-kernels/).

### 2003

- **[[omn/latent-dirichlet-allocation|Latent Dirichlet Allocation (Topic Modeling)]]** — A three-level hierarchical Bayesian generative model representing each document as a mixture over latent topics, where each topic is a probability distribution over words. *Source:* [Blei, Ng, & Jordan (2003), Latent Dirichlet Allocation, JMLR 3:993–1022](https://www.jmlr.org/papers/v3/blei03a.html).
- **[[omn/phrase-based-statistical-mt|Phrase-Based Statistical Machine Translation]]** — Statistical machine translation translating contiguous multi-word phrases via log-linear feature combinations of translation tables, reordering models, and n-gram language models. *Source:* [Koehn, Och, & Marcu (2003), Statistical Phrase-Based Translation, HLT-NAACL 2003](https://aclanthology.org/N03-1017/).
- **[[omn/minimum-error-rate-training|Minimum Error Rate Training (MERT)]]** — A coordinate-ascent optimization method that directly tunes model weights to maximize non-differentiable sequence evaluation metrics such as BLEU over k-best translation lists. *Source:* [Och (2003), Minimum Error Rate Training in Statistical Machine Translation, ACL 2003](https://aclanthology.org/P03-1021/).

### 2004

- **[[omn/rouge-summarization-metric|ROUGE Evaluation Metrics]]** — A family of recall-oriented n-gram and longest-common-subsequence overlap metrics (ROUGE-N, ROUGE-L) comparing machine-generated summaries against human reference summaries. *Source:* [Lin (2004), ROUGE: A Package for Automatic Evaluation of Summaries, ACL 2004 Workshop on Text Summarization](https://aclanthology.org/W04-1013/).
- **[[omn/max-margin-markov-networks|Max-Margin Structured Prediction (M3N)]]** — Structured prediction models that generalize support vector machine margin maximization to exponentially large structured output spaces such as sequences and parse trees. *Source:* [Taskar, Guestrin, & Koller (2004), Max-Margin Markov Networks, NeurIPS 2003 / 2004](https://papers.nips.cc/paper/2003/hash/878d5691c824ee2bbf77aebdc7e67c98-Abstract.html).
- **[[omn/spectral-clustering-and-graph-laplacians|Spectral Graph Methods and Label Propagation]]** — Semi-supervised and clustering algorithms that exploit the eigenvectors of graph similarity Laplacians to propagate labels and discover non-convex clusters. *Source:* [Zhou, Bousquet, Lal, Weston, & Schölkopf (2004), Learning with Local and Global Consistency, NeurIPS 2003 / 2004](https://papers.nips.cc/paper/2003/hash/87682805257e619d49b8e0dfdc14affa-Abstract.html).

### 2005

- **[[omn/minimum-spanning-tree-dependency-parsing|Graph-Based MST Dependency Parsing]]** — Formulating dependency parsing as finding the maximum spanning tree (via Chu-Liu-Edmonds) over a complete directed graph of word-pair edge scores. *Source:* [McDonald, Pereira, Ribarov, & Hajič (2005), Non-projective Dependency Parsing using Spanning Tree Algorithms, HLT-EMNLP 2005](https://aclanthology.org/H05-1066/).
- **[[omn/score-matching|Score Matching]]** — A method for estimating unnormalized probability densities by matching the gradient of the log-density (the score function) without ever computing the intractable partition function. *Source:* [Hyvärinen (2005), Estimation of Non-Normalized Statistical Models by Score Matching, JMLR 6:695–709](https://www.jmlr.org/papers/v6/hyvarinen05a.html).
- **[[omn/hierarchical-softmax|Hierarchical Softmax for Large Vocabularies]]** — Factorizing the output softmax over a binary tree of vocabulary words so computing next-word probabilities scales as O(log V) rather than O(V). *Source:* [Morin & Bengio (2005), Hierarchical Probabilistic Neural Network Language Model, AISTATS 2005](https://proceedings.mlr.press/r5/morin05a.html).

### 2006

- **[[omn/connectionist-temporal-classification|Connectionist Temporal Classification (CTC)]]** — A sequence alignment loss using a special blank token and dynamic programming to train neural networks directly on unsegmented input-output sequence pairs of differing lengths. *Source:* [Graves, Fernández, Gomez, & Schmidhuber (2006), Connectionist Temporal Classification: Labelling Unsegmented Sequence Data with Recurrent Neural Networks, ICML 2006](https://doi.org/10.1145/1143844.1143891).
- **[[omn/deep-belief-networks|Deep Belief Networks and Layerwise Pretraining]]** — Multi-layer generative neural networks constructed by greedily stacking Restricted Boltzmann Machines pretrained unsupervised layer by layer before supervised fine-tuning. *Source:* [Hinton, Osindero, & Teh (2006), A Fast Learning Algorithm for Deep Belief Nets, Neural Computation 18(7):1527–1554](https://doi.org/10.1162/neco.2006.18.7.1527).
- **[[omn/monte-carlo-tree-search-uct|Monte Carlo Tree Search (UCT)]]** — A best-first asymmetric tree search algorithm that balances exploration and exploitation via Upper Confidence Bounds applied to Trees (UCT) combined with random or learned rollouts. *Source:* [Kocsis & Szepesvári (2006), Bandit Based Monte-Carlo Planning, ECML 2006](https://doi.org/10.1007/11871842_29).

### 2007

- **[[omn/open-information-extraction|Open Information Extraction (OpenIE)]]** — Extracting domain-independent relational tuples `(subject, relation, object)` directly from web text without a predefined ontology or relation schema. *Source:* [Banko, Cafarella, Soderland, Broadhead, & Etzioni (2007), Open Information Extraction from the Web, IJCAI 2007](https://www.ijcai.org/Proceedings/07/Papers/429.pdf).
- **[[omn/random-fourier-features|Random Fourier Features for Kernel Approximation]]** — Mapping data into a randomized low-dimensional trigonometric feature space whose inner products approximate shift-invariant kernels in linear time. *Source:* [Rahimi & Recht (2007), Random Features for Large-Scale Kernel Machines, NeurIPS 2007](https://papers.nips.cc/paper/2007/hash/013a006f03dbc5392effeb8f18fda755-Abstract.html).
- **[[omn/semantic-hashing|Semantic Hashing]]** — Using deep autoencoders to map documents into compact binary memory addresses so semantically similar texts can be retrieved in constant time via Hamming-ball lookup. *Source:* [Salakhutdinov & Hinton (2007/2009), Semantic Hashing, SIGIR 2007 Workshop / Int. J. Approximate Reasoning 50(7):969–978](https://doi.org/10.1016/j.ijar.2008.11.006).

### 2008

- **[[omn/t-sne-visualization|t-Distributed Stochastic Neighbor Embedding (t-SNE)]]** — A nonlinear dimensionality reduction technique that minimizes KL divergence between pairwise Gaussian neighborhood probabilities in high dimensions and heavy-tailed Student-t probabilities in 2D/3D. *Source:* [van der Maaten & Hinton (2008), Visualizing Data using t-SNE, JMLR 9:2579–2605](https://www.jmlr.org/papers/v9/vandermaaten08a.html).
- **[[omn/unified-multitask-nlp-collobert-weston|Unified Multitask Neural NLP]]** — A single shared neural network trained jointly with semi-supervised language-modeling embeddings across POS tagging, chunking, NER, and semantic role labeling without task-specific feature engineering. *Source:* [Collobert & Weston (2008), A Unified Architecture for Natural Language Processing: Deep Neural Networks with Multitask Learning, ICML 2008](https://doi.org/10.1145/1390156.1390177).
- **[[omn/crowdsourced-nlp-annotation|Crowdsourced Linguistic Annotation]]** — Using aggregated non-expert crowd workers (e.g., Mechanical Turk) with bias-correction models to produce large-scale labeled NLP datasets at a fraction of expert annotation cost. *Source:* [Snow, O'Connor, Jurafsky, & Ng (2008), Cheap and Fast—But is it Good? Evaluating Non-Expert Annotations for Natural Language Tasks, EMNLP 2008](https://aclanthology.org/D08-1027/).

### 2009

- **[[omn/imagenet-and-benchmark-driven-scaling|Large-Scale Benchmark Curation (ImageNet Paradigm)]]** — Constructing massive, hierarchically structured, publicly benchmarked datasets to catalyze algorithmic breakthroughs and transfer learning across an entire AI subfield. *Source:* [Deng, Dong, Socher, Li, Li, & Fei-Fei (2009), ImageNet: A Large-Scale Hierarchical Image Database, CVPR 2009](https://doi.org/10.1109/CVPR.2009.5206848).
- **[[omn/curriculum-learning|Curriculum Learning]]** — Training models by ordering examples from simpler to more complex—mirroring human pedagogy—to accelerate convergence and guide non-convex optimization toward better minima. *Source:* [Bengio, Louradour, Collobert, & Weston (2009), Curriculum Learning, ICML 2009](https://doi.org/10.1145/1553374.1553380).
- **[[omn/distant-supervision|Distant Supervision for Relation Extraction]]** — Automatically generating noisy training labels by aligning existing knowledge-base triples (e.g., Freebase/Wikidata) with sentences mentioning both entities in large unlabeled text corpora. *Source:* [Mintz, Bills, Snow, & Jurafsky (2009), Distant Supervision for Relation Extraction without Labeled Data, ACL-IJCNLP 2009](https://aclanthology.org/P09-1113/).

### 2010

- **[[omn/rnn-language-models-mikolov|Recurrent Neural Network Language Models (RNNLM)]]** — Applying recurrent hidden states to word-level language modeling so predictions condition on arbitrarily long preceding contexts rather than a fixed n-gram window. *Source:* [Mikolov, Karafiát, Burget, Černocký, & Khudanpur (2010), Recurrent Neural Network Based Language Model, INTERSPEECH 2010](https://www.isca-archive.org/interspeech_2010/mikolov10_interspeech.html).
- **[[omn/glorot-xavier-initialization|Variance-Preserving Weight Initialization (Glorot/He)]]** — Principled initialization schemes that scale initial layer weights inversely with fan-in and fan-out so forward activations and backward gradients neither vanish nor explode across depth. *Source:* [Glorot & Bengio (2010), Understanding the Difficulty of Training Deep Feedforward Neural Networks, AISTATS 2010](https://proceedings.mlr.press/v9/glorot10a.html).
- **[[omn/distributional-semantics-matrices|Vector Space Models of Distributional Semantics]]** — A unified survey and taxonomy of term-document, word-context, and pair-pattern vector representations grounded in Harris's distributional hypothesis. *Source:* [Turney & Pantel (2010), From Frequency to Meaning: Vector Space Models of Semantics, JAIR 37:141–188](https://doi.org/10.1613/jair.2934).

### 2011

- **[[omn/adagrad-adaptive-gradients|Adaptive Subgradient Optimization (AdaGrad)]]** — An online optimization algorithm that scales each parameter's learning rate inversely with the square root of the sum of its past squared gradients, favoring rare informative features. *Source:* [Duchi, Hazan, & Singer (2011), Adaptive Subgradient Methods for Online Learning and Stochastic Optimization, JMLR 12:2121–2159](https://www.jmlr.org/papers/v12/duchi11a.html).
- **[[omn/recursive-neural-tensor-networks|Recursive Neural Networks for Compositional Semantics]]** — Tree-structured neural networks that recursively compose phrase vectors bottom-up along a syntactic parse tree using shared composition weights. *Source:* [Socher, Lin, Ng, & Manning (2011), Parsing Natural Scenes and Natural Language with Recursive Neural Networks, ICML 2011](https://icml.cc/2011/papers/125_icmlpaper.pdf).
- **[[omn/brown-clusters-and-semi-supervised-nlp|Unsupervised Word Representations for Semi-Supervised NLP]]** — Systematically evaluating unsupervised word representations (Brown hierarchical clusters, Collobert-Weston, HLBL embeddings) as drop-in features for supervised NLP tasks. *Source:* [Turian, Ratinov, & Bengio (2010/2011), Word Representations: A Simple and General Method for Semi-Supervised Learning, ACL 2010 / 2011 benchmark wave](https://aclanthology.org/P10-1040/).

### 2012

- **[[omn/alexnet-gpu-deep-learning|GPU-Accelerated Deep Learning (AlexNet)]]** — Training an 8-layer deep convolutional network with ReLU activations, dropout, and data augmentation across CUDA GPUs to win ImageNet by a massive margin. *Source:* [Krizhevsky, Sutskever, & Hinton (2012), ImageNet Classification with Deep Convolutional Neural Networks, NeurIPS 2012](https://papers.nips.cc/paper/2012/hash/c399862d3b9d6b76c8436e924a68c45b-Abstract.html).
- **[[omn/winograd-schema-challenge|Winograd Schema Challenge]]** — A commonsense reasoning benchmark consisting of minimal pairs of ambiguous pronoun-resolution sentences whose correct referent flips when a single word changes. *Source:* [Levesque, Davis, & Morgenstern (2012), The Winograd Schema Challenge, KR 2012](https://cdn.aaai.org/ocs/index.php/KR/KR12/paper/view/4492).
- **[[omn/hogwild-and-distributed-sgd|Distributed Large-Scale Neural Training (DistBelief / Downpour SGD)]]** — Scaling neural network training across clusters of machines using parameter servers, model parallelism, and asynchronous or synchronous distributed SGD. *Source:* [Dean et al. (2012), Large Scale Distributed Deep Networks, NeurIPS 2012](https://papers.nips.cc/paper/2012/hash/6aca97005c68f1206823815f66102863-Abstract.html).

### 2013

- **[[omn/variational-autoencoders|Variational Autoencoders (VAE) & Reparameterization Trick]]** — A deep latent-variable generative model trained by maximizing the Evidence Lower Bound (ELBO) using amortized variational inference and the reparameterization trick for low-variance gradients. *Source:* [Kingma & Welling (2013/2014), Auto-Encoding Variational Bayes, ICLR 2014 (arXiv:1312.6114)](https://arxiv.org/abs/1312.6114).
- **[[omn/deep-q-networks|Deep Q-Networks (DQN) and Experience Replay]]** — Combining deep convolutional value approximation with experience replay buffers and target networks to learn control policies directly from raw high-dimensional sensory inputs. *Source:* [Mnih et al. (2013/2015), Playing Atari with Deep Reinforcement Learning, NeurIPS 2013 Workshop / Nature 2015](https://arxiv.org/abs/1312.5602).
- **[[omn/adversarial-examples|Adversarial Examples in Neural Networks]]** — Imperceptible or seemingly benign input perturbations crafted to cause high-confidence misclassification or misbehavior in neural networks, often transferring across distinct models. *Source:* [Szegedy et al. (2013/2014), Intriguing Properties of Neural Networks, ICLR 2014 (arXiv:1312.6199)](https://arxiv.org/abs/1312.6199).

### 2014

- **[[omn/adam-optimizer|Adam Optimizer]]** — An adaptive first-order optimizer combining bias-corrected exponential moving averages of first moments (momentum) and second moments (uncentered variance) for every parameter. *Source:* [Kingma & Ba (2014/2015), Adam: A Method for Stochastic Optimization, ICLR 2015 (arXiv:1412.6980)](https://arxiv.org/abs/1412.6980).
- **[[omn/glove-global-vectors|GloVe (Global Vectors for Word Representation)]]** — A log-bilinear regression model that learns dense word vectors directly from global corpus word-word co-occurrence count ratios. *Source:* [Pennington, Socher, & Manning (2014), GloVe: Global Vectors for Word Representation, EMNLP 2014](https://aclanthology.org/D14-1162/).
- **[[omn/neural-turing-machines|Neural Turing Machines and Differentiable Memory]]** — Neural architectures coupling a controller network to an external differentiable read-write memory matrix accessed via soft content-based and location-based attention heads. *Source:* [Graves, Wayne, & Danihelka (2014), Neural Turing Machines, arXiv:1410.5401](https://arxiv.org/abs/1410.5401).

### 2015

- **[[omn/diffusion-probabilistic-models|Diffusion Probabilistic Models]]** — Generative models that learn to reverse a gradual Markov noising process, iteratively transforming pure noise into structured data samples. *Source:* [Sohl-Dickstein, Weiss, Maheswaranathan, & Ganguli (2015), Deep Unsupervised Learning using Nonequilibrium Thermodynamics, ICML 2015](https://arxiv.org/abs/1503.03585).
- **[[omn/highway-networks-and-gating|Highway Networks and Deep Information Flow]]** — Very deep feedforward architectures using learned LSTM-inspired transform and carry gates to allow unimpeded information and gradient flow across hundreds of layers. *Source:* [Srivastava, Greff, & Schmidhuber (2015), Training Very Deep Networks, NeurIPS 2015](https://arxiv.org/abs/1507.06228).
- **[[omn/skip-thought-and-universal-sentence-encoders|Skip-Thought Vectors]]** — An unsupervised encoder-decoder framework that learns generic sentence embeddings by training an encoder to predict the immediately preceding and following sentences in a book corpus. *Source:* [Kiros et al. (2015), Skip-Thought Vectors, NeurIPS 2015](https://arxiv.org/abs/1506.06726).

### 2016

- **[[omn/layer-normalization|Layer Normalization]]** — Normalizing activations across all hidden features of a single token/example independently of batch size, removing BatchNorm's cross-batch dependency. *Source:* [Ba, Kiros, & Hinton (2016), Layer Normalization, arXiv:1607.06450](https://arxiv.org/abs/1607.06450).
- **[[omn/wavenet-dilated-causal-convolutions|Dilated Causal Convolutions (WaveNet)]]** — An autoregressive generative model over raw audio samples using stacked exponentially dilated causal convolutions to achieve wide receptive fields with parallelizable training. *Source:* [van den Oord et al. (2016), WaveNet: A Generative Model for Raw Audio, arXiv:1609.03499](https://arxiv.org/abs/1609.03499).
- **[[omn/concrete-problems-in-ai-safety|Concrete Problems in AI Safety]]** — A foundational technical taxonomy framing AI accident risk around five empirical ML problems: avoiding negative side effects, avoiding reward hacking, scalable oversight, safe exploration, and robustness to distributional shift. *Source:* [Amodei, Olah, Steinhardt, Christiano, Schulman, & Mané (2016), Concrete Problems in AI Safety, arXiv:1606.06565](https://arxiv.org/abs/1606.06565).

### 2017

- **[[omn/proximal-policy-optimization|Proximal Policy Optimization (PPO)]]** — A first-order actor-critic policy-gradient algorithm that stabilizes reinforcement learning by clipping the probability ratio between updated and old policies within a trust-region interval. *Source:* [Schulman, Wolski, Dhariwal, Radford, & Klimov (2017), Proximal Policy Optimization Algorithms, arXiv:1707.06347](https://arxiv.org/abs/1707.06347).
- **[[omn/graph-neural-networks-mpnn|Graph Neural Networks and Message Passing (MPNN / GCN)]]** — Neural architectures operating directly on arbitrary graph topologies by iteratively aggregating and transforming representations from neighboring nodes via learned message-passing functions. *Source:* [Kipf & Welling (2017), Semi-Supervised Classification with Graph Convolutional Networks, ICLR 2017 (arXiv:1609.02907); Gilmer et al. (2017), ICML 2017](https://arxiv.org/abs/1609.02907).
- **[[omn/model-agnostic-meta-learning|Model-Agnostic Meta-Learning (MAML)]]** — A bi-level optimization algorithm that learns a parameter initialization explicitly optimized so a few gradient steps on any new task yield strong generalization. *Source:* [Finn, Abbeel, & Levine (2017), Model-Agnostic Meta-Learning for Fast Adaptation of Deep Networks, ICML 2017](https://arxiv.org/abs/1703.03400).

### 2018

- **[[omn/neural-tangent-kernel|Neural Tangent Kernel (NTK)]]** — An analytical kernel describing gradient-descent training dynamics of infinitely wide neural networks, showing that in the lazy limit training behaves like linear kernel regression. *Source:* [Jacot, Gabriel, & Hongler (2018), Neural Tangent Kernel: Convergence and Generalization in Neural Networks, NeurIPS 2018](https://arxiv.org/abs/1806.07572).
- **[[omn/lottery-ticket-hypothesis|The Lottery Ticket Hypothesis]]** — The empirical observation that dense, randomly initialized neural networks contain sparse subnetworks ('winning tickets') that—when trained in isolation from their original initialization—match the full network's accuracy. *Source:* [Frankle & Carbin (2018/2019), The Lottery Ticket Hypothesis: Finding Sparse, Trainable Neural Networks, ICLR 2019 (arXiv:1803.03635)](https://arxiv.org/abs/1803.03635).
- **[[omn/datasheets-for-datasets|Datasheets for Datasets & Model Cards]]** — Standardized documentation protocols requiring dataset and model creators to disclose provenance, collection methodology, intended uses, ethical caveats, and known biases. *Source:* [Gebru et al. (2018/2021), Datasheets for Datasets, Communications of the ACM 64(12):86–92 (arXiv:1803.09010)](https://arxiv.org/abs/1803.09010).

### 2019

- **[[omn/double-descent|Deep Double Descent]]** — The phenomenon in which test error initially falls, spikes sharply around the interpolation threshold where a model barely fits training data, and then decreases again as model size or training epochs grow further. *Source:* [Belkin, Hsu, Ma, & Mandal (2019), Reconciling Modern Machine-Learning Practice and the Classical Bias-Variance Trade-off, PNAS 116(32):15849–15854; Nakkiran et al. (2019)](https://doi.org/10.1073/pnas.1903070116).
- **[[omn/transformer-xl-and-kv-recurrence|Segment-Level Recurrence (Transformer-XL)]]** — Extending Transformer context windows beyond fixed segment boundaries by caching hidden states from prior segments and introducing relative positional encodings. *Source:* [Dai, Yang, Yang, Carbonell, Le, & Salakhutdinov (2019), Transformer-XL: Attentive Language Models Beyond a Fixed-Length Context, ACL 2019](https://aclanthology.org/P19-1285/).
- **[[omn/multi-query-attention|Multi-Query and Grouped-Query Attention (MQA / GQA)]]** — Attention variants that share key and value projection heads across all query heads (MQA) or groups of query heads (GQA) to dramatically shrink KV-cache memory bandwidth during autoregressive decoding. *Source:* [Shazeer (2019), Fast Transformer Decoding: One Write-Head is All You Need, arXiv:1911.02150](https://arxiv.org/abs/1911.02150).

### 2020

- **[[omn/vision-transformer|Vision Transformer (ViT)]]** — Applying a standard Transformer encoder directly to sequences of flattened image patches with minimal vision-specific inductive bias. *Source:* [Dosovitskiy et al. (2020/2021), An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale, ICLR 2021 (arXiv:2010.11929)](https://arxiv.org/abs/2010.11929).
- **[[omn/contrastive-self-supervised-learning|Contrastive Self-Supervised Learning (SimCLR / InfoNCE)]]** — Learning invariant embeddings by pulling augmented views (or positive text pairs) together in representation space while pushing unrelated negative samples apart via the InfoNCE loss. *Source:* [Chen, Kornblith, Norouzi, & Hinton (2020), A Simple Framework for Contrastive Learning of Visual Representations, ICML 2020 (arXiv:2002.05709)](https://arxiv.org/abs/2002.05709).
- **[[omn/stochastic-weight-averaging-and-zero-sharding|ZeRO Sharded Data Parallelism]]** — Eliminating memory redundancy in data-parallel distributed training by partitioning optimizer states, gradients, and parameters across GPUs rather than replicating them. *Source:* [Rajbhandari, Rasley, Ruwase, & He (2020), ZeRO: Memory Optimizations Toward Training Trillion Parameter Models, SC20 (arXiv:1910.02054)](https://arxiv.org/abs/1910.02054).

### 2021

- **[[omn/stochastic-parrots-and-llm-risks|Sociotechnical Risks of Large Language Models]]** — A critical sociotechnical analysis examining environmental costs, uncurated web-corpus bias, linguistic hegemony, and the illusion of communicative intent in web-scale language models. *Source:* [Bender, Gebru, McMillan-Major, & Shmitchell (2021), On the Dangers of Stochastic Parrots: Can Language Models Be Too Big?, FAccT 2021](https://doi.org/10.1145/3442188.3445922).
- **[[omn/code-language-models-codex-humaneval|Code Language Models and Functional Execution Evaluation]]** — Pretraining language models on massive open-source code repositories and evaluating generated programs by unit-test execution (`pass@k`) rather than text overlap. *Source:* [Chen et al. (2021), Evaluating Large Language Models Trained on Code, arXiv:2107.03374](https://arxiv.org/abs/2107.03374).
- **[[omn/prompt-tuning-and-prefix-tuning|Soft Prompt Tuning and Prefix Tuning]]** — Adapting a frozen pretrained language model by optimizing a small sequence of continuous virtual prompt vectors prepended to inputs or attention keys/values. *Source:* [Li & Liang (2021), Prefix-Tuning: Optimizing Continuous Prompts for Generation, ACL 2021; Lester et al. (2021), EMNLP 2021](https://aclanthology.org/2021.acl-long.353/).

### 2022

- **[[omn/constitutional-ai-and-rlaif|Constitutional AI and RLAIF]]** — A post-training alignment method that uses an explicit written constitution of principles to have an AI critique, revise, and rank its own outputs (RLAIF) instead of relying solely on human harmfulness labels. *Source:* [Bai et al. (2022), Constitutional AI: Harmlessness from AI Feedback, arXiv:2212.08073](https://arxiv.org/abs/2212.08073).
- **[[omn/speculative-decoding|Speculative Decoding]]** — An exact, lossless LLM acceleration technique in which a small fast draft model proposes multiple candidate tokens that the large target model verifies in parallel in a single forward pass. *Source:* [Leviathan, Kalman, & Matias (2022/2023), Fast Inference from Transformers via Speculative Decoding, ICML 2023 (arXiv:2211.17192)](https://arxiv.org/abs/2211.17192).
- **[[omn/model-editing-rome-memit|Localized Knowledge Editing in LLMs (ROME / MEMIT)]]** — Using causal tracing to localize factual associations inside mid-layer MLP projections and applying closed-form rank-one weight updates to edit individual facts without retraining. *Source:* [Meng, Bau, Andonian, & Belinkov (2022), Locating and Editing Factual Associations in GPT, NeurIPS 2022 (arXiv:2202.05262)](https://arxiv.org/abs/2202.05262).

### 2023

- **[[omn/direct-preference-optimization|Direct Preference Optimization (DPO)]]** — An RL-free preference alignment algorithm that analytically eliminates the explicit reward model in KL-constrained RLHF, reducing preference optimization to a simple supervised binary cross-entropy loss on chosen vs. rejected response pairs. *Source:* [Rafailov, Sharma, Mitchell, Ermon, Manning, & Finn (2023), Direct Preference Optimization: Your Language Model is Secretly a Reward Model, NeurIPS 2023 (arXiv:2305.18290)](https://arxiv.org/abs/2305.18290).
- **[[omn/paged-attention-and-vllm|PagedAttention and Virtualized KV-Cache Serving]]** — Applying operating-system virtual memory paging to LLM KV caches so non-contiguous GPU memory blocks can be allocated dynamically and shared across requests and beams with near-zero fragmentation. *Source:* [Kwon et al. (2023), Efficient Memory Management for Large Language Model Serving with PagedAttention, SOSP 2023 (arXiv:2309.06180)](https://arxiv.org/abs/2309.06180).
- **[[omn/process-supervision-and-prms|Process Supervision and Process Reward Models (PRMs)]]** — Rewarding each intermediate reasoning step rather than only the final answer (outcome supervision) to train Process Reward Models that verify and guide multi-step mathematical and logical derivations. *Source:* [Lightman et al. (2023), Let's Verify Step by Step, ICLR 2024 (arXiv:2305.20050)](https://arxiv.org/abs/2305.20050).

### 2024

- **[[omn/test-time-compute-scaling|Test-Time Compute Scaling]]** — Allocating variable extra computation at inference time—via iterative revision, extended chain-of-thought, or verifier-guided search—as a second scaling axis complementary to pretraining compute. *Source:* [Snell, Lee, Xu, & Kumar (2024), Scaling LLM Test-Time Compute Optimally Can Be More Effective Than Scaling Model Parameters, arXiv:2408.03314](https://arxiv.org/abs/2408.03314).
- **[[omn/multi-head-latent-attention|Multi-Head Latent Attention (MLA)]]** — A low-rank key-value joint compression attention mechanism that caches only a compact latent vector per token and absorbs up-projection matrices into query/output weights during inference. *Source:* [DeepSeek-AI (2024), DeepSeek-V2: A Strong, Economical, and Efficient Mixture-of-Experts Language Model, arXiv:2405.04434](https://arxiv.org/abs/2405.04434).
- **[[omn/sparse-autoencoder-dictionary-learning|Scaled Sparse Autoencoders for LLM Interpretability]]** — Training wide, overcomplete sparse autoencoders (SAEs) on frontier LLM residual streams to decompose polysemantic activations into millions of human-interpretable, causally steerable monosemantic features. *Source:* [Templeton et al. (2024), Scaling Monosemanticity: Extracting Interpretable Features from Claude 3 Sonnet, Transformer Circuits Thread (2024); Gao et al. (2024), arXiv:2406.04093](https://arxiv.org/abs/2406.04093).

### 2025

- **[[omn/rlvr-reasoning-emergence|Reinforcement Learning with Verifiable Rewards (RLVR)]]** — Post-training language models at scale using pure reinforcement learning against deterministic, rule-based verifiers (math answers, unit tests, formal checkers) rather than learned human preference reward models. *Source:* [DeepSeek-AI (2025), DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning, arXiv:2501.12948](https://arxiv.org/abs/2501.12948).
- **[[omn/large-language-diffusion-models|Large Language Diffusion Models (LLaDA)]]** — Non-autoregressive discrete masked diffusion language models trained from scratch at billion-to-100B parameter scale using a bidirectional Transformer that iteratively unmasks tokens in parallel. *Source:* [Nie et al. (2025), Large Language Diffusion Models, arXiv:2502.09992](https://arxiv.org/abs/2502.09992).
- **[[omn/native-sparse-attention|Native Sparse Attention (NSA)]]** — An end-to-end trainable, GPU-kernel-aligned hierarchical sparse attention architecture combining coarse token compression, fine-grained block selection, and local sliding-window branches. *Source:* [Yuan et al. (2025), Native Sparse Attention: Hardware-Aligned and Natively Trainable Sparse Attention, arXiv:2502.11089](https://arxiv.org/abs/2502.11089).

### 2026

- **[[omn/tool-verified-test-time-rl|Tool-Verified Test-Time Reinforcement Learning (TTRL / T3RL)]]** — Adapting a reasoning model's weights on-the-fly during deployment on unlabeled test problems by combining self-consistency rollouts with executable tool verification (Python interpreters, SMT solvers) to construct reliable online RL rewards. *Source:* [Zuo et al. (2025), TTRL: Test-Time Reinforcement Learning, arXiv:2504.16084; Tool Verification for Test-Time Reinforcement Learning (T3RL), arXiv:2603.02203 (2026)](https://arxiv.org/abs/2603.02203).
- **[[omn/conformal-test-time-llm-reasoning|Conformal Risk-Controlled Test-Time Reasoning]]** — Applying conformal prediction and online test-time calibration to allocate test-time reasoning budgets dynamically with finite-sample statistical error guarantees. *Source:* [Test-Time Training Enables Generalizable Conformal LLM Reasoning, arXiv:2604.01170 (2026)](https://arxiv.org/abs/2604.01170).
- **[[omn/test-time-self-play-without-verifier|Verifier-Free Test-Time Self-Play (TTSP)]]** — An asymmetric test-time scaling framework that improves LLM problem solving without an external oracle verifier by pitting candidate solution generation against adversarial test/critique generation in self-play. *Source:* [Test-Time Self-Play: Scaling without a Verifier, arXiv:2611.07367 (2026)](https://arxiv.org/abs/2611.07367).

## Connections

- [[omn|omn/ Subwiki Home]]
- [[omn/union-index|Union Index]]
- [[omn/Contents]]
