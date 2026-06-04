---
type: paper
node_id: paper:irazusta2026_first_guess
title: "A First Guess is Rarely the Final Answer: Learning to Search in the Traveling Salesperson Problem"
authors: ["Andoni Irazusta Garmendia"]
year: 2026
venue: "arXiv"
external_ids:
  arxiv: "2604.06940"
  doi: null
  s2: null
tags: ["neural-combinatorial-optimization", "learning-to-search", "TSP", "local-search", "policy-learning"]
added: 2026-06-04T15:00:00Z
---

# A First Guess is Rarely the Final Answer: Learning to Search in the Traveling Salesperson Problem

## One-line thesis
Most neural TSP solvers output a single solution; this paper asks whether the search procedure itself can be learned, proposing a neural policy that applies local modifications to iteratively improve candidate solutions.

## Problem / Gap
Existing neural TSP solvers are trained to output a single solution. At test time, practitioners routinely spend extra compute on sampling or post-hoc search. The gap is: can the search/improvement procedure itself be learned rather than hand-designed?

## Method
- Neural improvement method: learns a policy that applies local modifications (2-opt, 3-opt, etc.) to a candidate solution
- Accumulates gains through iterative application
- Policy decides which move to apply at each step

## Key Results
- Demonstrates that learned search policies can outperform single-shot neural solvers
- Shows iterative improvement is more natural for neural approaches than one-shot construction

## Assumptions
- Euclidean TSP instances
- Fixed-size training distribution

## Limitations / Failure Modes
- Limited to local search neighborhoods
- May struggle with global restructuring needs
- Training requires demonstration or reward signal for improvement steps

## Reusable Ingredients
- Neural local search policy architecture
- Training framework for iterative improvement on TSP
- Method for converting construction solvers into improvement solvers

## Open Questions
- Can global (non-local) moves be learned?
- How to combine with exact branch-and-bound for optimality guarantees?

## Claims

## Connections

## Relevance to This Project
Directly addresses the core question of learning TSP search procedures rather than single solutions. Most relevant paper for "neural search tree" approaches to TSP.
