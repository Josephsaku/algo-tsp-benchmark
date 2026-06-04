---
type: paper
node_id: paper:lin2026_graph_sparsification_tsp
title: "Machine Learning for Two-Stage Graph Sparsification for the Travelling Salesman Problem"
authors: ["Bo-Cheng Lin", "Yi Mei", "Mengjie Zhang"]
year: 2026
venue: "arXiv"
external_ids:
  arxiv: "2604.20236"
  doi: null
  s2: null
tags: ["TSP", "graph-sparsification", "machine-learning", "LKH", "candidate-graph", "edge-selection"]
added: 2026-06-04T15:00:00Z
---

# Machine Learning for Two-Stage Graph Sparsification for the Travelling Salesman Problem

## One-line thesis
High-performance TSP solvers like LKH search within a sparsified candidate graph rather than all edges; this paper uses machine learning to learn which edges to keep, outperforming traditional heuristics (α-Nearest, POPMUSIC) across instance sizes.

## Problem / Gap
Graph sparsification is critical for scaling TSP solvers: too many edges waste time, too few lose optimal edges. Existing heuristics (α-Nearest, POPMUSIC) are hand-designed and no single heuristic works well across all instance sizes and distributions.

## Method
- Two-stage sparsification: coarse filtering + fine ML-based edge selection
- Machine learning model predicts edge membership in optimal tour
- Combines geometric features with graph neural network embeddings
- Adaptive sparsification level based on instance characteristics

## Key Results
- Better sparsification than α-Nearest and POPMUSIC
- Enables faster solving with LKH while maintaining solution quality
- Generalizes across different instance distributions

## Assumptions
- TSP instances have geometric structure
- Optimal tour edges can be predicted from local features
- LKH or similar solver is used downstream

## Limitations / Failure Modes
- Requires labeled training data (optimal tours or near-optimal)
- Sparsification quality depends on feature representation
- May fail on highly irregular/non-metric instances

## Reusable Ingredients
- Two-stage graph sparsification framework
- Edge prediction model for TSP
- Method for balancing sparsity vs solution quality

## Open Questions
- Can learned sparsification guide branch-and-bound by reducing the search space?
- How to combine with exact methods for optimality guarantees?

## Claims

## Connections

## Relevance to This Project
Reducing the search space via learned sparsification is a form of neural-guided search tree pruning. Highly relevant for combining ML with exact TSP solvers.
