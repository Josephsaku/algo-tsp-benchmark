# Research Wiki Index

<!-- Auto-generated. Do not edit manually. -->

## Papers

| Slug | Title | Year | Tags |
|------|-------|------|------|
| irazusta2026_first_guess | A First Guess is Rarely the Final Answer: Learning to Search in TSP | 2026 | neural-combinatorial-optimization, learning-to-search, TSP |
| yakovenko2026_coagents | COAgents: Multi-Agent Framework for Routing Search Space | 2026 | multi-agent, routing, search-space, neural-guidance |
| strang2025_mdp_branch_bound | A Markov Decision Process for Variable Selection in B&B | 2025 | branch-and-bound, MILP, reinforcement-learning, MDP |
| bayramoglu2026_sparse_branching | Speeding Up MIP Solvers with Sparse Learning for Branching | 2026 | branch-and-bound, MILP, sparse-learning, interpretable-ML |
| tran2026_dynaco | Dynamic Neural Guidance for Large-Scale ACO | 2026 | ant-colony-optimization, neural-guidance, dynamic-priors, TSP |
| lv2025_cascaded_tsp | Cascaded Large-Scale TSP Solving with Unified Neural Guidance | 2025 | TSP, neural-guidance, large-scale, local-search, population-search |
| ohigashi2026_offline_dt_tsp | Offline Decision Transformers for Neural Combinatorial Optimization | 2026 | TSP, offline-RL, decision-transformer, heuristic-learning |
| lin2026_graph_sparsification_tsp | Machine Learning for Two-Stage Graph Sparsification for TSP | 2026 | TSP, graph-sparsification, machine-learning, LKH |

## Experiments

| ID | Title | Status | Linked Claims |
|----|-------|--------|---------------|
| exp:001 | TSP Solver Comparison: Brute Force vs Held-Karp vs Heuristics | completed | C1, C2, C3 |

## Claims

| ID | Statement | Status | Evidence |
|----|-----------|--------|----------|
| C1 | NN+2-opt finds exact optimal for Euclidean TSP up to n=16 | supported | exp:001 |
| C2 | Modern heuristics are 100,000x+ faster than brute force | supported | exp:001 |
| C3 | No 2026 theoretical breakthrough in TSP exact algorithm complexity | reported | Literature survey |

## Gaps

| ID | Gap | Status | Linked Ideas | Linked Papers |
|----|-----|--------|--------------|---------------|
| G1 | No neural method directly learns branch decisions in TSP-specific branch-and-cut trees | unresolved | - | strang2025_mdp_branch_bound (general MILP), bayramoglu2026_sparse_branching (general MILP) |
| G2 | Neural local search lacks global restructuring capability | unresolved | - | irazusta2026_first_guess |
| G3 | How to combine neural guidance with exact branch-and-bound for optimality guarantees | unresolved | - | lv2025_cascaded_tsp, tran2026_dynaco |
| G4 | Offline RL for learning from B&B solver traces is underexplored | unresolved | - | ohigashi2026_offline_dt_tsp |
| G5 | Fair comparison framework for neural vs heuristic solvers (hardware-independent) | unresolved | - | bayramoglu2026_sparse_branching, afifi2026_amortized_efficiency |
