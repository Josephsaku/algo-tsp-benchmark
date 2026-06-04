# Research Wiki Log

<!-- Append-only timeline. Do not edit existing entries. -->

## 2026-06-04T10:12:00Z — Wiki initialized

Created research-wiki/ directory structure.
- papers/
- ideas/
- experiments/
- claims/
- graph/edges.jsonl

## 2026-06-04T15:00:00Z — Literature review: Neural methods for TSP search trees

Searched arXiv for "TSP + neural network + search tree / branch / learning to search".
Ingested 8 papers into wiki:
- irazusta2026_first_guess (Learning to Search in TSP)
- yakovenko2026_coagents (Multi-Agent Routing Search)
- strang2025_mdp_branch_bound (MDP for B&B Branching)
- bayramoglu2026_sparse_branching (Sparse Learning for Branching)
- tran2026_dynaco (Dynamic Neural Guidance for ACO)
- lv2025_cascaded_tsp (Cascaded Neural TSP Solving)
- ohigashi2026_offline_dt_tsp (Offline DT for NCO)
- lin2026_graph_sparsification_tsp (ML Graph Sparsification for TSP)

Added 6 edges to graph/edges.jsonl.
Identified 4 field gaps (G1-G4) in gap_map.

## 2026-06-04T16:00:00Z — Experiment: TSP solver comparison + fair framework

Ran practical solver comparison experiment (exp:001):
- Brute Force DFS vs Held-Karp DP vs NN+2-opt heuristic
- Instance sizes: n=8,10,12,14,16,18,20
- Key findings:
  * NN+2-opt finds exact optimal for all n≤16 (gap=0.00%)
  * NN+2-opt is 185,132x faster than Held-Karp at n=20
  * Brute force becomes impractical at n>12 (34s at n=12)
- Created 3 claims: C1, C2, C3
- Added 3 experiment edges to graph/edges.jsonl
- Saved fair comparison script: tsp_fair_comparison.py
- Added gap G5: fair comparison framework for neural vs heuristic solvers

