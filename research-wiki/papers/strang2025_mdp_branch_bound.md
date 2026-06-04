---
type: paper
node_id: paper:strang2025_mdp_branch_bound
title: "A Markov Decision Process for Variable Selection in Branch & Bound"
authors: ["Paul Strang", "Zacharie Alès", "Côme Bissuel", "Olivier Juan", "Safia Kedad-Sidhoum", "Emmanuel Rachelson"]
year: 2025
venue: "arXiv"
external_ids:
  arxiv: "2510.19348"
  doi: null
  s2: null
tags: ["branch-and-bound", "MILP", "reinforcement-learning", "variable-selection", "MDP"]
added: 2026-06-04T15:00:00Z
---

# A Markov Decision Process for Variable Selection in Branch & Bound

## One-line thesis
Reformulates the variable selection heuristic in Branch & Bound as a Markov Decision Process, enabling RL algorithms to learn optimal branching policies with better theoretical grounding than prior imitation learning approaches.

## Problem / Gap
Branch & Bound (B&B) solvers rely on variable selection heuristics that greatly influence performance. Prior ML approaches used imitation learning (copying Strong Branching), which is computationally expensive and may not find better policies than the expert.

## Method
- Formalizes variable selection as an MDP
- State: current B&B node and tree statistics
- Action: which variable to branch on
- Reward: reduction in tree size or improvement in bound
- Applies RL algorithms (value-based and policy-based) to learn branching policies

## Key Results
- RL-trained policies can outperform imitation learning on some problem classes
- More sample-efficient than imitation learning for some distributions
- Provides theoretical framework for understanding branching as sequential decision making

## Assumptions
- MILP instances from a fixed distribution
- RL training is feasible (simulation environment available)

## Limitations / Failure Modes
- State space is large and partially observable
- Reward signal is sparse and delayed (tree size only known after full solve)
- May overfit to training distribution
- Not directly applicable to TSP (designed for general MILP)

## Reusable Ingredients
- MDP formulation for B&B branching
- RL training framework for combinatorial search
- Reward shaping techniques for tree search

## Open Questions
- Can this be specialized for TSP-specific branch-and-cut?
- How to handle the credit assignment problem in very deep search trees?

## Claims

## Connections

## Relevance to This Project
The most rigorous theoretical framework for learning branch decisions in search trees. While designed for MILP, the MDP formulation could be adapted to TSP branch-and-cut or branch-and-bound solvers.
