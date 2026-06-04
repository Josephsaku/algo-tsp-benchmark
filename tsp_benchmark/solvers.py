"""
TSP solver implementations for fair comparison.
All solvers are pure Python, CPU-only, single-threaded.

Complexity classes:
    - brute_force:  O(n!)          — original search tree
    - held_karp:    O(n^2 * 2^n)   — classic exact DP
    - nearest_neighbor: O(n^2)     — greedy construction
    - greedy_insertion: O(n^3)     — insertion heuristic
    - two_opt:      O(n^2 * k)     — local search improvement
"""

import itertools
import math
from typing import List, Tuple, Optional


def brute_force(dist: List[List[float]]) -> Tuple[float, Optional[List[int]]]:
    """
    Brute force DFS: enumerate all permutations.
    Time: O(n!), Space: O(n)

    Returns:
        (best_cost, best_tour) or (inf, None) if n > 12 (practical limit)
    """
    n = len(dist)
    if n > 12:
        return float('inf'), None

    best = float('inf')
    best_tour = None
    for perm in itertools.permutations(range(1, n)):
        cost = dist[0][perm[0]]
        cost += sum(dist[perm[i]][perm[i + 1]] for i in range(n - 2))
        cost += dist[perm[-1]][0]
        if cost < best:
            best = cost
            best_tour = [0] + list(perm) + [0]
    return best, best_tour


def held_karp(dist: List[List[float]]) -> Tuple[float, Optional[List[int]]]:
    """
    Held-Karp dynamic programming.
    Time: O(n^2 * 2^n), Space: O(n * 2^n)

    Returns:
        (best_cost, None) — tour reconstruction omitted for speed
    """
    n = len(dist)
    if n == 1:
        return 0.0, [0]
    if n > 22:
        return float('inf'), None

    dp = {}
    for i in range(1, n):
        mask = 1 << (i - 1)
        dp[(mask, i)] = dist[0][i]

    for subset_size in range(2, n):
        new_dp = {}
        for (mask, last), cost in dp.items():
            if bin(mask).count('1') != subset_size - 1:
                continue
            for nxt in range(1, n):
                bit = 1 << (nxt - 1)
                if mask & bit:
                    continue
                new_mask = mask | bit
                key = (new_mask, nxt)
                new_cost = cost + dist[last][nxt]
                if key not in new_dp or new_dp[key] > new_cost:
                    new_dp[key] = new_cost
        dp.update(new_dp)

    full_mask = (1 << (n - 1)) - 1
    best = float('inf')
    for (mask, last), cost in dp.items():
        if mask == full_mask:
            total = cost + dist[last][0]
            if total < best:
                best = total
    return best, None


def nearest_neighbor(dist: List[List[float]]) -> Tuple[float, List[int]]:
    """
    Nearest neighbor greedy construction.
    Time: O(n^2), Space: O(n)
    """
    n = len(dist)
    unvisited = set(range(1, n))
    tour = [0]
    current = 0
    total = 0.0
    while unvisited:
        nxt = min(unvisited, key=lambda x: dist[current][x])
        total += dist[current][nxt]
        tour.append(nxt)
        unvisited.remove(nxt)
        current = nxt
    total += dist[current][0]
    return total, tour


def greedy_insertion(dist: List[List[float]]) -> Tuple[float, List[int]]:
    """
    Greedy insertion heuristic.
    Time: O(n^3), Space: O(n)
    """
    n = len(dist)
    tour = [0, 1, 0]
    for k in range(2, n):
        best_cost = float('inf')
        best_pos = 0
        for i in range(len(tour) - 1):
            a, b = tour[i], tour[i + 1]
            cost = dist[a][k] + dist[k][b] - dist[a][b]
            if cost < best_cost:
                best_cost = cost
                best_pos = i + 1
        tour.insert(best_pos, k)
    cost = sum(dist[tour[i]][tour[(i + 1) % len(tour)]]
               for i in range(len(tour) - 1))
    return cost, tour


def two_opt(dist: List[List[float]], tour: List[int],
            max_iterations: int = 1000) -> Tuple[float, List[int]]:
    """
    2-opt local search improvement.
    Time: O(n^2 * iterations), Space: O(n)

    Args:
        dist: distance matrix
        tour: initial tour (modified in place)
        max_iterations: safety limit

    Returns:
        (improved_cost, improved_tour)
    """
    n = len(tour)
    improved = True
    iterations = 0
    while improved and iterations < max_iterations:
        improved = False
        iterations += 1
        for i in range(1, n - 1):
            for j in range(i + 1, n):
                a, b = tour[i - 1], tour[i]
                c, d = tour[j], tour[(j + 1) % n]
                if dist[a][c] + dist[b][d] < dist[a][b] + dist[c][d] - 1e-9:
                    tour[i:j + 1] = reversed(tour[i:j + 1])
                    improved = True
    cost = sum(dist[tour[i]][tour[(i + 1) % n]] for i in range(n))
    return cost, tour
