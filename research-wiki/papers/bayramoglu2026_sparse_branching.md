---
type: paper
node_id: paper:bayramoglu2026_sparse_branching
title: "Speeding Up Mixed-Integer Programming Solvers with Sparse Learning for Branching"
authors: ["Selin Bayramoğlu", "George L Nemhauser", "Nikolaos V Sahinidis"]
year: 2026
venue: "arXiv"
external_ids:
  arxiv: "2604.00094"
  doi: null
  s2: null
tags: ["branch-and-bound", "MILP", "sparse-learning", "interpretable-ML", "variable-selection"]
added: 2026-06-04T15:00:00Z
---

# Speeding Up Mixed-Integer Programming Solvers with Sparse Learning for Branching

## One-line thesis
Instead of expensive deep learning for branching, uses simple, interpretable, sparse models (decision trees with few features) that are fast to train and deploy, achieving competitive performance with much lower computational overhead.

## Problem / Gap
Most neural branching approaches use deep learning, requiring large training datasets, GPU resources, and substantial inference time. This creates a deployment bottleneck for real-world MILP solvers.

## Method
- Sparse learning: selects a small subset of features for branching decisions
- Interpretable models (shallow decision trees, logistic regression)
- Feature selection based on correlation with branching quality
- Fast CPU inference (no GPU needed)

## Key Results
- Competitive with deep learning approaches on standard benchmarks
- Orders of magnitude faster inference
- Much smaller training data requirements
- Interpretable branching rules

## Assumptions
- MILP instances from known distributions
- Feature engineering is possible (LP relaxation statistics available)

## Limitations / Failure Modes
- May not match deep learning on very complex instance families
- Requires careful feature engineering
- Performance gap on out-of-distribution instances

## Reusable Ingredients
- Sparse feature selection for branching
- Lightweight interpretable branching models
- Framework for trading off model complexity vs inference speed

## Open Questions
- What is the minimum feature set needed for good branching in TSP specifically?
- Can sparse models be combined with neural methods in a cascade?

## Claims

## Connections

## Relevance to This Project
Important counterpoint to neural branching: shows that simple, fast models can be sufficient. Relevant for practical deployment of learned branching in TSP solvers where inference speed matters.
