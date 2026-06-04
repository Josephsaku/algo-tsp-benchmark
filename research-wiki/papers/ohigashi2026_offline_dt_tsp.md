---
type: paper
node_id: paper:ohigashi2026_offline_dt_tsp
title: "Offline Decision Transformers for Neural Combinatorial Optimization: Surpassing Heuristics on the Traveling Salesman Problem"
authors: ["Hironori Ohigashi", "Shinichiro Hamada"]
year: 2026
venue: "arXiv"
external_ids:
  arxiv: "2603.25241"
  doi: null
  s2: null
tags: ["TSP", "offline-RL", "decision-transformer", "neural-combinatorial-optimization", "heuristic-learning"]
added: 2026-06-04T15:00:00Z
---

# Offline Decision Transformers for Neural Combinatorial Optimization: Surpassing Heuristics on the Traveling Salesman Problem

## One-line thesis
Applies offline RL framework (Decision Transformer) to learn superior TSP strategies directly from datasets of heuristic solutions, avoiding the deployment challenges of online RL while surpassing the heuristics that generated the training data.

## Problem / Gap
Neural combinatorial optimization typically relies on online RL (PPO, REINFORCE), which is unstable, sample-inefficient, and hard to deploy. Decades of heuristic algorithms generate rich solution datasets that are underutilized.

## Method
- Decision Transformer: learns from offline datasets of heuristic trajectories
- Treats combinatorial optimization as a sequence modeling problem
- Learns to predict high-reward actions conditioned on desired return
- Training data: trajectories from LKH, greedy heuristics, etc.

## Key Results
- Surpasses the heuristics that generated the training data
- More stable than online RL approaches
- Faster training (no environment interaction needed)

## Assumptions
- Access to high-quality heuristic solution datasets
- Return-to-go can be estimated from training data
- Sequence model can capture combinatorial structure

## Limitations / Failure Modes
- Performance ceiling is limited by training data quality
- Cannot discover fundamentally new strategies not present in data
- Requires large offline datasets

## Reusable Ingredients
- Offline RL framework for combinatorial optimization
- Decision Transformer architecture for routing problems
- Method for converting heuristic trajectories into training data

## Open Questions
- Can offline RL learn branch decisions in B&B trees from solver logs?
- How to generate diverse enough offline data for good generalization?

## Claims

## Connections

## Relevance to This Project
Relevant for learning from existing solver data rather than training from scratch. Could be applied to learning from branch-and-bound solver traces.
