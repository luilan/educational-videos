# Math for Machine Learning, Properly

The eleventh series. How LLMs Work: Foundations explained what a vector, a matrix, a gradient or a probability is, in
three minutes each. This series is the next level: the tools behind those ideas (eigenvectors, the SVD, Jacobians,
curvature, maximum likelihood, entropy, KL divergence) built up properly, and each one checked on a real model. Same
format as the other series: ~2 minute narrated Manim episodes, a study-guide PDF, and runnable code for every number on
screen. Ids `mNN`, code in `code/mNN_<topic>/`.

Everything runs on our CPU-only server (16 threads, 62 GB, no GPU): NumPy and PyTorch, GPT-2 small and
Qwen2.5-0.5B (both cached) as the "real models", and small networks we train in seconds. No new model downloads.

The running question: **where does this piece of math show up in a model you can run?** Every episode states the idea,
works one small example by hand, then measures it on a real model or a real training run.

Prerequisites: How LLMs Work: Foundations (vectors, matrices, gradients, probability, NumPy, autograd). Nothing else.
Most questions are numeric, so nearly every StepStone exercise is auto-graded.

## Part 1 · Linear algebra
| Id | Title | Idea | Experiment |
|---|---|---|---|
| m01 | Bases and Dimension | Span, basis, dimension, rank: how many independent directions a set of vectors really uses | GPT-2's 768-number embeddings: rank, and how many directions hold 90% / 99% of the variation |
| m02 | Matrices as Maps | A matrix is a function on space: composition = product, determinant = volume change, low rank = squashing | Attention's W_Q·W_Kᵀ in GPT-2: a 768×768 matrix that is low rank per head (64); what that means for which words can attend to which |
| m03 | Eigenvectors | Directions a matrix only stretches; power iteration; complex eigenvalues = rotation | Power iteration by hand; repeated multiplication explodes or vanishes by the largest eigenvalue (why deep products need care); RoPE's rotation blocks |
| m04 | The SVD | Every matrix = rotate, stretch, rotate; the best rank-k approximation (Eckart–Young) | Compress GPT-2 MLP weights to rank k: loss vs k; why LoRA's low-rank updates are enough |
| m05 | PCA | Directions of largest variance = eigenvectors of the covariance = SVD of centred data | PCA of token embeddings and of a layer's activations: variance explained, what the top directions separate |

## Part 2 · Calculus and optimisation
| Id | Title | Idea | Experiment |
|---|---|---|---|
| m06 | Derivatives as Linear Maps | The Jacobian; the chain rule is a matrix product; backprop = multiplying Jacobians right to left | Jacobian of a small layer by finite differences vs autograd; cost of forward vs reverse mode |
| m07 | Gradient Descent, Properly | Step size, curvature and the condition number decide speed; too large a step diverges | Quadratic bowls with condition 1, 10, 100: steps to converge; the largest stable learning rate = 2/λmax |
| m08 | Momentum and Adam | Momentum as a moving average of gradients; Adam's per-parameter scaling; bias correction derived | Same bowls and a tiny network: plain GD vs momentum vs Adam; Adam by hand matches torch |
| m09 | Curvature and the Hessian | Second derivatives; Hessian eigenvalues measure sharpness; Hessian-vector products without the Hessian | Top Hessian eigenvalue of a small trained net by power iteration on Hessian-vector products; sharpness vs learning rate |
| m10 | Landscapes and Minima | Convex vs non-convex; saddle points; why wide networks still train; linear interpolation between solutions | Loss along the line between initialisation and the trained weights, and between two trained solutions |

## Part 3 · Probability and statistics
| Id | Title | Idea | Experiment |
|---|---|---|---|
| m11 | Expectation and Variance | Linearity of expectation; variance of sums; why initialisation scales weights by 1/√n | Activations through 20 random layers with different init scales: exploding, vanishing, stable |
| m12 | Maximum Likelihood | Training = maximising likelihood; cross-entropy falls out; counting vs gradient give the same answer | Fit a bigram model by counting and by gradient descent on the same text: identical probabilities |
| m13 | Bayes' Rule | Prior × likelihood → posterior; MAP estimates; a Gaussian prior = weight decay | Coin and bigram with priors; MAP with a Gaussian prior equals L2-regularised training |
| m14 | High Dimensions | Random vectors are nearly orthogonal; norms concentrate; the Gaussian everywhere | Cosine of random 768-d vectors vs GPT-2's real embeddings; what "nearly orthogonal" buys (superposition) |

## Part 4 · Information theory
| Id | Title | Idea | Experiment |
|---|---|---|---|
| m15 | Entropy and Cross-Entropy | Bits, entropy, cross-entropy, perplexity; compression = prediction | Entropy of letters vs GPT-2's per-token cross-entropy on the same text; bits per character |
| m16 | KL Divergence | KL is not a distance (asymmetric); forward vs reverse KL (covering vs seeking); where LLMs use it (RLHF leash, distillation) | Fit one Gaussian to a two-peaked distribution with each KL; KL between GPT-2 and a fine-tuned copy, token by token |

## Status
| Id | Status |
|---|---|
| m01 | done |
| m02 | done |
| m03 | done |
| m04 | done |
| m05 | done |
| m06 | done |
| m07 | done |
| m08 | done |
| m09 | done |
| m10 | done |
| m11 | done |
| m12 | done |
| m13 | done |
| m14 | done |
| m15 | done |
| m16 | planned |
