"""
TSP Benchmark Toolkit

A reusable toolkit for benchmarking TSP solvers with fair comparison standards.
All methods run on CPU single-thread for hardware-independent comparison.

Usage:
    from tsp_benchmark import run_comparison, generate_instance
    results = run_comparison(n=20, methods=['held_karp', 'nn_2opt'])
"""

from .solvers import (
    brute_force,
    held_karp,
    nearest_neighbor,
    two_opt,
    greedy_insertion,
)
from .benchmark import run_comparison, generate_instance, SolverResult

__all__ = [
    'brute_force',
    'held_karp',
    'nearest_neighbor',
    'two_opt',
    'greedy_insertion',
    'run_comparison',
    'generate_instance',
    'SolverResult',
]
