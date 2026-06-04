---
type: paper
node_id: paper:yakovenko2026_coagents
title: "COAgents: Multi-Agent Framework to Learn and Navigate Routing Problems Search Space"
authors: ["Oleksandr Yakovenko", "Mahdi Mostajabdaveh", "Cheikh Ahmed", "Abdullah Ali Sivas", "Xiaorui Li", "Zirui Zhou", "Mao Kun"]
year: 2026
venue: "arXiv"
external_ids:
  arxiv: "2605.20618"
  doi: null
  s2: null
tags: ["multi-agent", "routing", "VRP", "search-space", "neural-guidance", "cooperative-learning"]
added: 2026-06-04T15:00:00Z
---

# COAgents: Multi-Agent Framework to Learn and Navigate Routing Problems Search Space

## One-line thesis
A cooperative multi-agent framework that models the search process of routing problems (VRP/TSP) as navigation through a search space, where agents learn to escape local minima through coordinated exploration.

## Problem / Gap
Traditional heuristics for VRP rely on handcrafted rules for local improvements and occasional jumps to escape local minima, but struggle to generalize across diverse instances. The search space navigation is not learned.

## Method
- Cooperative multi-agent framework
- Models search process as navigation through search space
- Agents learn when to apply local improvements vs global jumps
- Cooperative learning between multiple agents exploring different regions

## Key Results
- Outperforms traditional heuristics on diverse VRP instances
- Better generalization across instance distributions

## Assumptions
- VRP/TSP instances with known structure
- Multi-agent training is computationally feasible

## Limitations / Failure Modes
- Requires careful coordination mechanism between agents
- May have high computational cost for training
- Unclear scaling to very large instances (>1000 nodes)

## Reusable Ingredients
- Multi-agent search space navigation framework
- Cooperative learning for combinatorial optimization
- Hybrid local/global exploration strategy

## Open Questions
- Can this framework be adapted to exact branch-and-bound search trees?
- How to define agent reward for cooperative behavior?

## Claims

## Connections

## Relevance to This Project
Relevant for learning to navigate TSP/VRP search spaces. The multi-agent perspective offers a novel way to parallelize search tree exploration.
