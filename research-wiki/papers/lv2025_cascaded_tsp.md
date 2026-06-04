---
type: paper
node_id: paper:lv2025_cascaded_tsp
title: "Cascaded Large-Scale TSP Solving with Unified Neural Guidance: Bridging Local and Population-based Search"
authors: ["Haoze Lv", "Wenjie Chen", "Zhiyuan Wang", "Shengcai Liu"]
year: 2025
venue: "arXiv"
external_ids:
  arxiv: "2501.14285"
  doi: null
  s2: null
tags: ["TSP", "neural-guidance", "large-scale", "local-search", "population-search", "cascaded"]
added: 2026-06-04T15:00:00Z
---

# Cascaded Large-Scale TSP Solving with Unified Neural Guidance: Bridging Local and Population-based Search

## One-line thesis
Proposes a cascaded framework that uses a single neural model to guide both local search (single-solution improvement) and population-based search (genetic algorithm), unifying neural guidance across different search paradigms for large-scale TSP.

## Problem / Gap
Neural TSP solvers typically specialize in one search paradigm (either construction, local search, or population-based). Large-scale instances (>1000 nodes) require hybrid approaches, but unifying neural guidance across paradigms is underexplored.

## Method
- Unified neural guidance model shared across search paradigms
- Cascade: population search for global exploration → local search for exploitation
- Neural network provides edge priors/heatmaps used by both levels
- Adaptive switching between search modes based on progress

## Key Results
- State-of-the-art on large-scale TSP instances (up to 10,000 nodes)
- Beats traditional heuristics and prior neural methods
- Demonstrates cross-paradigm neural guidance is feasible

## Assumptions
- Large-scale Euclidean TSP
- Sufficient compute for population-based search
- Neural network generalizes across instance sizes

## Limitations / Failure Modes
- Requires training on diverse instance sizes
- Population search is memory-intensive
- May not find optimal solutions (no optimality guarantee)

## Reusable Ingredients
- Unified neural guidance architecture
- Cascaded search framework combining population + local search
- Method for sharing neural representations across search paradigms

## Open Questions
- Can exact branch-and-bound be added as a third cascade level?
- How to guarantee solution quality as instance size grows?

## Claims

## Connections

## Relevance to This Project
Shows that neural guidance can bridge multiple search paradigms. The cascaded approach (global → local) is analogous to search tree strategies (exploration → exploitation).
