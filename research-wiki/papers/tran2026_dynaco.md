---
type: paper
node_id: paper:tran2026_dynaco
title: "Beyond Static Priors: Dynamic Neural Guidance for Large-Scale Ant Colony Optimization"
authors: ["Dat Thanh Tran", "Van Khu Vu", "Yining Ma"]
year: 2026
venue: "arXiv"
external_ids:
  arxiv: "2606.04039"
  doi: null
  s2: null
tags: ["ant-colony-optimization", "neural-guidance", "dynamic-priors", "TSP", "large-scale"]
added: 2026-06-04T15:00:00Z
---

# Beyond Static Priors: Dynamic Neural Guidance for Large-Scale Ant Colony Optimization

## One-line thesis
Neural-guided ACO policies are typically trained to produce static priors (heatmaps) but deployed in iterative search; DyNACO fixes this misalignment by dynamically observing pheromone distribution and incumbent solution to adjust guidance throughout the search.

## Problem / Gap
Neural-guided ACO suffers from training-inference misalignment: policies generate static priors (e.g., edge heatmaps) at the start, but ACO is an iterative, long-horizon search process where the optimal guidance should change as pheromones evolve and better solutions are found.

## Method
- DyNACO framework: periodically observes pheromone distribution and incumbent solution
- Neural network adjusts guidance dynamically during ACO iterations
- Tractable at scale through efficient architecture design
- Combines neural prior with online pheromone feedback

## Key Results
- Outperforms static neural guidance on large-scale TSP instances
- Better utilization of compute budget over search horizon
- Scales to instances with thousands of nodes

## Assumptions
- ACO as the base search algorithm
- Neural network can be evaluated efficiently during search
- Euclidean/geometric TSP instances

## Limitations / Failure Modes
- Still relies on ACO as the underlying search mechanism
- Dynamic evaluation adds overhead per iteration
- Training requires ACO simulation environment

## Reusable Ingredients
- Dynamic neural guidance architecture for iterative search
- Framework for closing training-inference gap in search algorithms
- Method for combining neural priors with online search state

## Open Questions
- Can dynamic guidance be applied to other tree search algorithms (MCTS, B&B)?
- How to generalize across different search algorithm families?

## Claims

## Connections

## Relevance to This Project
Highly relevant: directly addresses learning to guide an iterative search process. The dynamic guidance concept could transfer to tree search where node selection should adapt as the tree grows.
