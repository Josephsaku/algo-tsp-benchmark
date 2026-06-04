"""
Benchmark framework for fair TSP solver comparison.

All comparisons are hardware-independent (CPU single-thread, pure Python).
To include GPU neural methods, use the "fixed time budget" or "fixed quality"
standardization modes.

Usage:
    from tsp_benchmark import run_comparison
    results = run_comparison(n=20, methods=['held_karp', 'nn_2opt'])
"""

import time
import random
import math
import json
from dataclasses import dataclass, asdict
from typing import List, Dict, Optional, Tuple

from .solvers import brute_force, held_karp, nearest_neighbor, two_opt, greedy_insertion


@dataclass
class SolverResult:
    """Result of running a single solver on a single instance."""
    name: str
    cost: Optional[float]
    time_ms: float
    complexity_class: str
    optimal: bool  # True if guarantees optimal
    hardware_dependent: bool = False

    def speedup_vs(self, baseline_time_ms: float) -> float:
        if self.time_ms <= 0:
            return float('inf')
        return baseline_time_ms / self.time_ms

    def gap_vs_optimal(self, optimal_cost: float) -> Optional[float]:
        if optimal_cost is None or self.cost is None or optimal_cost <= 0:
            return None
        return (self.cost - optimal_cost) / optimal_cost * 100


def generate_instance(n: int, seed: int = 42, max_coord: float = 1000.0) -> List[List[float]]:
    """
    Generate a random Euclidean TSP instance.

    Args:
        n: number of nodes
        seed: random seed for reproducibility
        max_coord: coordinate range [0, max_coord]

    Returns:
        n x n distance matrix
    """
    random.seed(seed)
    points = [(random.uniform(0, max_coord), random.uniform(0, max_coord))
              for _ in range(n)]
    dist = [[0.0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i != j:
                dx = points[i][0] - points[j][0]
                dy = points[i][1] - points[j][1]
                dist[i][j] = math.sqrt(dx * dx + dy * dy)
    return dist


SOLVER_REGISTRY = {
    'brute_force': {
        'fn': brute_force,
        'complexity': 'O(n!)',
        'optimal': True,
        'max_n': 12,
    },
    'held_karp': {
        'fn': held_karp,
        'complexity': 'O(n^2 * 2^n)',
        'optimal': True,
        'max_n': 22,
    },
    'nearest_neighbor': {
        'fn': nearest_neighbor,
        'complexity': 'O(n^2)',
        'optimal': False,
        'max_n': float('inf'),
    },
    'greedy_insertion': {
        'fn': greedy_insertion,
        'complexity': 'O(n^3)',
        'optimal': False,
        'max_n': float('inf'),
    },
    'nn_2opt': {
        'fn': None,  # special: combine nn + 2opt
        'complexity': 'O(n^2 * k)',
        'optimal': False,
        'max_n': float('inf'),
    },
}


def run_solver(name: str, dist: List[List[float]]) -> SolverResult:
    """Run a single solver and return timed result."""
    n = len(dist)
    meta = SOLVER_REGISTRY[name]

    # Check practical limits
    if n > meta['max_n']:
        return SolverResult(
            name=name,
            cost=None,
            time_ms=0.0,
            complexity_class=meta['complexity'],
            optimal=meta['optimal'],
        )

    if name == 'nn_2opt':
        t0 = time.perf_counter()
        nn_cost, tour = nearest_neighbor(dist)
        opt_cost, _ = two_opt(dist, tour.copy())
        elapsed_ms = (time.perf_counter() - t0) * 1000
        return SolverResult(
            name='nn_2opt',
            cost=opt_cost,
            time_ms=elapsed_ms,
            complexity_class='O(n^2 * k)',
            optimal=False,
        )

    fn = meta['fn']
    t0 = time.perf_counter()
    cost, _ = fn(dist)
    elapsed_ms = (time.perf_counter() - t0) * 1000

    return SolverResult(
        name=name,
        cost=cost,
        time_ms=elapsed_ms,
        complexity_class=meta['complexity'],
        optimal=meta['optimal'],
    )


def run_comparison(
    n: int,
    methods: List[str],
    seed: int = 42,
    verbose: bool = True,
) -> Dict[str, SolverResult]:
    """
    Run a fair comparison of multiple solvers on a single instance.

    Args:
        n: instance size
        methods: list of solver names from SOLVER_REGISTRY
        seed: random seed for reproducibility
        verbose: print results

    Returns:
        dict mapping solver name -> SolverResult
    """
    dist = generate_instance(n, seed=seed)
    results = {}

    for name in methods:
        if name not in SOLVER_REGISTRY:
            raise ValueError(f"Unknown solver: {name}. Available: {list(SOLVER_REGISTRY.keys())}")
        results[name] = run_solver(name, dist)

    if verbose:
        print(f"\n--- n = {n} ---")
        optimal_results = [r for r in results.values() if r.optimal and r.cost is not None]
        heuristic_results = [r for r in results.values() if not r.optimal and r.cost is not None]

        for name, r in results.items():
            cost_str = f"{r.cost:.2f}" if r.cost is not None else "N/A"
            opt_mark = "✅ optimal" if r.optimal else "⚠️ heuristic"
            print(f"  {name:<20} | {r.complexity_class:<12} | {r.time_ms:>8.2f}ms | cost={cost_str:<8} | {opt_mark}")

        if optimal_results and heuristic_results:
            best_opt = min(optimal_results, key=lambda r: r.time_ms)
            print(f"\n  Speedup vs {best_opt.name}:")
            for r in heuristic_results:
                speedup = r.speedup_vs(best_opt.time_ms)
                gap = r.gap_vs_optimal(best_opt.cost)
                gap_str = f"{gap:.2f}%" if gap is not None else "N/A"
                print(f"    {r.name:<20} : {speedup:>10,.0f}x faster | gap={gap_str}")

    return results


def run_batch(
    sizes: List[int],
    methods: List[str],
    seed: int = 42,
    output_file: Optional[str] = None,
) -> Dict[int, Dict[str, SolverResult]]:
    """
    Run comparison across multiple instance sizes.

    Args:
        sizes: list of n values
        methods: list of solver names
        seed: random seed
        output_file: optional JSON file to save results

    Returns:
        dict mapping n -> {solver_name -> SolverResult}
    """
    all_results = {}
    for n in sizes:
        all_results[n] = run_comparison(n, methods, seed=seed, verbose=True)

    if output_file:
        # Convert to serializable format
        serializable = {}
        for n, res_dict in all_results.items():
            serializable[n] = {name: asdict(r) for name, r in res_dict.items()}
        with open(output_file, 'w') as f:
            json.dump(serializable, f, indent=2)
        print(f"\nResults saved to {output_file}")

    return all_results


def main():
    """CLI entry point for quick benchmark."""
    import sys

    # Default benchmark
    sizes = [8, 10, 12, 14, 16, 18, 20]
    methods = ['brute_force', 'held_karp', 'nearest_neighbor', 'nn_2opt']

    print("=" * 70)
    print("TSP Benchmark Toolkit")
    print("Fair comparison: CPU-only, single-thread, pure Python")
    print("=" * 70)

    run_batch(sizes, methods, output_file="results/benchmark.json")

    print("\n" + "=" * 70)
    print("Summary: use `results/benchmark.json` for further analysis")
    print("=" * 70)


if __name__ == "__main__":
    main()
