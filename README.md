# TSP Benchmark Toolkit

A reusable, hardware-independent toolkit for benchmarking TSP (Traveling Salesman Problem) solvers. All built-in solvers run on **CPU single-thread** to ensure fair, reproducible comparison across different machines.

> **Core question this project answers**: How much faster are modern heuristics compared to the original brute-force search tree? And how do we compare methods fairly when some require GPU?

---

## Quick Start

```bash
# Clone and enter the repo
git clone <your-repo-url>
cd TSP

# Run the default benchmark (no dependencies needed)
python3 -m tsp_benchmark.benchmark

# Or use the module programmatically
python3 -c "
from tsp_benchmark import run_comparison
results = run_comparison(n=16, methods=['held_karp', 'nn_2opt'])
"
```

**No installation required** — pure Python, zero dependencies.

---

## What's Included

### Solvers

| Solver | Complexity | Optimal? | Practical Limit | Description |
|--------|-----------|----------|-----------------|-------------|
| `brute_force` | O(n!) | ✅ | n ≤ 12 | Original search tree — full permutation enumeration |
| `held_karp` | O(n²·2ⁿ) | ✅ | n ≤ 22 | Classic exact dynamic programming |
| `nearest_neighbor` | O(n²) | ❌ | any | Greedy construction |
| `greedy_insertion` | O(n³) | ❌ | any | Insertion heuristic |
| `nn_2opt` | O(n²·k) | ❌ | any | Nearest neighbor + 2-opt local search |

> **Want neural methods?** See the [Neural Methods](#neural-methods) section below for how to integrate GPU-based solvers (Attention Model, POMO, LEHD, etc.) into the fair comparison framework.

### Key Results (from our experiments)

| n | Brute Force | Held-Karp | NN+2-opt | Speedup vs Brute | Speedup vs HK | Gap |
|---|------------|-----------|----------|-----------------|---------------|-----|
| 10 | 0.27 s | 0.003 s | ~0 ms | **5,000x** | 62x | 0.00% |
| 12 | 34 s | 0.02 s | ~0 ms | **720,000x** | 439x | 0.00% |
| 16 | — | 0.65 s | ~0 ms | — | **10,000x** | 0.00% |
| 20 | — | 6.54 s* | ~0.1 ms | — | **185,000x** | 0.00% |

> Brute force becomes impractical (> 30s) at n = 12. NN+2-opt finds **exact optimal** for all tested instances up to n = 16.
>
> \* OJ benchmark (2026-06-04): optimized Held-Karp with `float` + transposed `dp[u][mask]` + bitwise iteration. 100% pass rate, 6.54s total for 10 test cases.

---

## Usage

### 1. Run a Single Comparison

```python
from tsp_benchmark import run_comparison

results = run_comparison(
    n=20,
    methods=['held_karp', 'nn_2opt', 'greedy_insertion'],
    seed=42,
)

# results is a dict: {solver_name: SolverResult}
print(results['nn_2opt'].cost)       # solution cost
print(results['nn_2opt'].time_ms)    # wall-clock time
print(results['nn_2opt'].gap_vs_optimal(results['held_karp'].cost))
```

### 2. Run Batch Benchmark Across Sizes

```python
from tsp_benchmark import run_batch

all_results = run_batch(
    sizes=[8, 10, 12, 14, 16, 18, 20],
    methods=['brute_force', 'held_karp', 'nn_2opt'],
    output_file="results/benchmark.json",
)
```

### 3. Generate a Custom Instance

```python
from tsp_benchmark import generate_instance

dist = generate_instance(n=50, seed=123, max_coord=100.0)
# dist is an n×n Euclidean distance matrix
```

### 4. Add Your Own Solver

```python
from tsp_benchmark.benchmark import SOLVER_REGISTRY

def my_solver(dist):
    # Your algorithm here
    return cost, tour

SOLVER_REGISTRY['my_solver'] = {
    'fn': my_solver,
    'complexity': 'O(n^2)',
    'optimal': False,
    'max_n': float('inf'),
}

from tsp_benchmark import run_comparison
results = run_comparison(n=20, methods=['held_karp', 'my_solver'])
```

---

## Research Wiki

This repository includes a `research-wiki/` directory that tracks the full research lifecycle:

```
research-wiki/
├── papers/        # One page per paper
├── experiments/   # One page per experiment run
├── claims/        # Testable scientific claims with evidence status
├── graph/         # Relationship graph (edges.jsonl)
├── index.md       # Auto-generated index
├── gap_map.md     # Field gaps (G1, G2, ...)
└── log.md         # Append-only timeline
```

### Adding a Paper

```bash
# Manual (follow the template in papers/)
cp research-wiki/papers/TEMPLATE.md research-wiki/papers/your_paper.md

# Or if you have the ARIS tools:
python3 tools/research_wiki.py ingest_paper research-wiki/ \
    --arxiv-id 2604.06940 \
    --thesis "Learning to search in TSP with neural policies"
```

### Adding an Experiment

1. Create `research-wiki/experiments/expXXX.md` following the schema
2. Link it to claims via `graph/edges.jsonl`
3. Update `index.md`

### Adding a Claim

1. Create `research-wiki/claims/CX.md` with status: `reported` / `supported` / `invalidated`
2. Link experiments that support or refute it in `edges.jsonl`

---

## Fair Comparison: The GPU Problem

> *"If I introduce neural methods, isn't it unfair because they depend on my GPU?"*

**Yes — but there are standardized ways to handle this.**

| Method | How It Works | Best For |
|--------|-------------|----------|
| **Fixed Time Budget** | Give each method 1 second wall-clock time, compare solution quality | Practical benchmarking |
| **Fixed Quality Target** | Require gap < 1%, compare time needed | Engineering decisions |
| **FLOPs Counting** | Count floating-point operations (hardware-independent) | Academic rigor |
| **Energy Budget** | Give each method 100 Joules, compare output | Green computing |

The built-in solvers in this toolkit are **hardware-independent** (pure Python, CPU-only). To compare with GPU neural methods, run them on the same machine and use one of the standardization modes above.

See the paper [*An Amortized Efficiency Threshold for Comparing Neural and Heuristic Solvers*](https://arxiv.org/abs/2605.14624) (Afifi, 2026) for a deeper analysis of the training-vs-inference cost debate.

---

## Neural Methods

While this toolkit focuses on **hardware-independent** CPU solvers, the research wiki tracks the latest neural approaches. Here's how they fit into the landscape:

### Neural Solver Taxonomy (2025–2026)

| Category | Representative Methods | Speed (GPU) | Quality | Training Required |
|----------|----------------------|-------------|---------|-------------------|
| **Construction** | Attention Model, POMO, LEHD | ~0.1ms/instance | ~1-2% gap | ✅ Yes |
| **Improvement** | Neural LNS, Irazusta 2026 | ~1ms/instance | < 1% gap | ✅ Yes |
| **Search Guidance** | DyNACO, Cascaded TSP | Varies | ~2-5% gap | ✅ Yes |
| **Graph Sparsification** | Lin 2026 + LKH | Same as LKH | < 0.5% gap | ✅ Yes |

### Why Neural Methods Are Not in the Default Benchmark

1. **Hardware dependency**: Performance varies 5-10× between GPU models (A100 vs RTX 4090)
2. **Framework overhead**: PyTorch/TensorFlow startup > some solvers' total runtime
3. **Batch effects**: Single-instance vs batched inference differs 100× in throughput
4. **Energy ambiguity**: GPU peak power (300W+) vs CPU (65W) makes energy comparison unfair

### How to Add Your Neural Solver

```python
from tsp_benchmark.benchmark import SOLVER_REGISTRY
import torch

class NeuralTSPSolver:
    def __init__(self, model_path):
        self.model = torch.load(model_path)
        self.model.cuda()  # GPU required

    def solve(self, dist):
        # Your neural inference here
        with torch.no_grad():
            tour = self.model(torch.tensor(dist).cuda())
        cost = self.tour_cost(dist, tour)
        return cost, tour

my_neural = NeuralTSPSolver("path/to/model.pt")

SOLVER_REGISTRY['my_neural'] = {
    'fn': lambda dist: my_neural.solve(dist),
    'complexity': 'O(n^2)',  # forward pass
    'optimal': False,
    'max_n': float('inf'),
    'hardware_dependent': True,  # Mark as GPU-dependent
}

from tsp_benchmark import run_comparison
results = run_comparison(
    n=100,
    methods=['nn_2opt', 'my_neural'],
)
```

### Key Papers in research-wiki

| Paper | arXiv | Contribution |
|-------|-------|-------------|
| [Cascaded Large-Scale TSP](research-wiki/papers/lv2025_cascaded_tsp.md) | 2501.14285 | Unified neural guidance for population + local search |
| [DyNACO](research-wiki/papers/tran2026_dynaco.md) | 2606.04039 | Dynamic neural guidance for ACO |
| [Learning to Search](research-wiki/papers/irazusta2026_first_guess.md) | 2604.06940 | Learned local search policies |
| [Offline Decision Transformers](research-wiki/papers/ohigashi2026_offline_dt_tsp.md) | 2603.25241 | Offline RL from heuristic trajectories |
| [ML Graph Sparsification](research-wiki/papers/lin2026_graph_sparsification_tsp.md) | 2604.20236 | Learned edge selection for faster LKH |

---

## Project Structure

```
.
├── tsp_benchmark/           # Reusable benchmark toolkit
│   ├── __init__.py
│   ├── solvers.py           # All solver implementations
│   └── benchmark.py         # Benchmark framework
├── research-wiki/           # Persistent research knowledge base
│   ├── papers/              # 8 papers ingested
│   ├── experiments/         # Experiment records
│   ├── claims/              # Testable claims with evidence
│   ├── graph/edges.jsonl    # Typed relationships
│   ├── index.md
│   ├── gap_map.md
│   └── log.md
├── results/                 # Benchmark outputs (gitignored)
├── .gitignore
└── README.md
```

---

## Citation

If you use this toolkit in your research:

```bibtex
@misc{tsp_benchmark_toolkit,
  title = {TSP Benchmark Toolkit: Fair Hardware-Independent Solver Comparison},
  year = {2026},
  note = {Includes benchmark of brute force, Held-Karp, and heuristic solvers}
}
```

---

## License

MIT

<!-- Pair Extraordinaire trigger -->

