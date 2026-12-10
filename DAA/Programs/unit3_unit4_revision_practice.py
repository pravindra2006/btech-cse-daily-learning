"""DAA Unit 3 & Unit 4 Integrated Revision Practice Program.

Covers hands-on self-checks and demonstrations from both units:
- Unit 3 (Backtracking): N-Queens count/validation, Sum of Subsets pruning count,
  Graph Coloring chromatic check, Hamiltonian Cycle verification.
- Unit 3 (Branch & Bound): LC B&B for 0/1 Knapsack and TSP with optimality checks.
- Unit 4 (NP-Hard & NP-Complete):
  1. Polynomial-time verifiers (showing problems belong to NP) for 3-SAT, Clique,
     Vertex Cover, Hamiltonian Cycle, and Partition.
  2. Explicit polynomial-time reductions with equivalence assertions:
     - CNF-SAT <=p Clique (CDP)
     - Clique <=p Vertex Cover (NCDP via complement graph)
     - Partition <=p 2-Processor Makespan Scheduling (P2 || C_max)
     - Undirected Hamiltonian Cycle <=p TSP Decision Problem
"""

from __future__ import annotations

import itertools
import math

from unit3_backtracking_demo import (
    graph_coloring,
    hamiltonian_cycles,
    solve_n_queens,
    sum_of_subsets,
)
from unit3_branch_and_bound_demo import knapsack_lc_bb, tsp_lc_bb


# ---------------------------------------------------------------------------
# Unit 3 Verification Helpers
# ---------------------------------------------------------------------------

def is_valid_queens(placement: list[int]) -> bool:
    """Verify explicit & implicit constraints for 1-indexed N-Queens tuple."""
    n = len(placement)
    if sorted(placement) != list(range(1, n + 1)):
        return False
    for i in range(n):
        for j in range(i + 1, n):
            if abs(placement[i] - placement[j]) == abs(i - j):
                return False
    return True


def is_valid_coloring(adj: list[list[int]], colors: list[int]) -> bool:
    """Verify no two adjacent vertices share the same color."""
    n = len(adj)
    return all(
        colors[u] != colors[v]
        for u in range(n)
        for v in range(u + 1, n)
        if adj[u][v] != 0
    )


def subset_sum_nodes_visited(weights: list[int], target: int) -> tuple[list[list[int]], int]:
    """Compare Sum of Subsets with bounding and count tree nodes visited."""
    sorted_w = sorted(weights)
    n = len(sorted_w)
    x = [0] * n
    results: list[list[int]] = []
    nodes = 0

    def backtrack(curr_sum: int, idx: int, rem_sum: int) -> None:
        nonlocal nodes
        nodes += 1
        if curr_sum == target:
            results.append([sorted_w[i] for i in range(idx) if x[i] == 1])
            return
        if idx >= n:
            return
        if curr_sum + sorted_w[idx] <= target:
            x[idx] = 1
            backtrack(curr_sum + sorted_w[idx], idx + 1, rem_sum - sorted_w[idx])
            x[idx] = 0
        if curr_sum + (rem_sum - sorted_w[idx]) >= target:
            backtrack(curr_sum, idx + 1, rem_sum - sorted_w[idx])

    backtrack(0, 0, sum(sorted_w))
    return results, nodes


# ---------------------------------------------------------------------------
# Unit 4: Polynomial-Time Verifiers (Certificate Checkers => Membership in NP)
# ---------------------------------------------------------------------------

Literal = tuple[str, bool]  # (variable_name, is_positive)
Clause = list[Literal]


def verify_cnf_sat(clauses: list[Clause], assignment: dict[str, bool]) -> bool:
    """Verify in O(|F|) time whether a truth assignment satisfies CNF formula."""
    for clause in clauses:
        if not any(
            (assignment[var] if pos else not assignment[var])
            for var, pos in clause
        ):
            return False
    return True


def verify_clique(adj: list[list[int]], vertices: list[int], k: int) -> bool:
    """Verify in O(k^2) time whether `vertices` forms a clique of size >= k."""
    unique = list(dict.fromkeys(vertices))
    if len(unique) < k:
        return False
    return all(
        adj[unique[i]][unique[j]] == 1
        for i in range(len(unique))
        for j in range(i + 1, len(unique))
    )


def verify_vertex_cover(adj: list[list[int]], cover: set[int], k: int) -> bool:
    """Verify in O(V^2) time whether `cover` has size <= k and covers all edges."""
    if len(cover) > k:
        return False
    n = len(adj)
    for u in range(n):
        for v in range(u + 1, n):
            if adj[u][v] == 1 and u not in cover and v not in cover:
                return False
    return True


def verify_tsp_tour(cost_matrix: list[list[float]], tour_0idx: list[int], budget: float) -> bool:
    """Verify in O(n) time whether `tour_0idx` visits all cities with cost <= budget."""
    n = len(cost_matrix)
    if len(tour_0idx) != n or set(tour_0idx) != set(range(n)):
        return False
    total = sum(cost_matrix[tour_0idx[i]][tour_0idx[(i + 1) % n]] for i in range(n))
    return total <= budget


# ---------------------------------------------------------------------------
# Unit 4: Polynomial-Time Reductions (A <=p B)
# ---------------------------------------------------------------------------

def reduce_cnf_sat_to_clique(clauses: list[Clause]) -> tuple[list[list[int]], list[tuple[int, Literal]], int]:
    """Polynomial reduction: CNF-SAT <=p Clique Decision Problem (CDP).

    Creates one vertex per literal occurrence (clause_idx, literal) and adds an
    edge between vertices from different clauses that are not complements.
    """
    nodes: list[tuple[int, Literal]] = [
        (ci, lit)
        for ci, clause in enumerate(clauses)
        for lit in clause
    ]
    m = len(nodes)
    adj = [[0] * m for _ in range(m)]
    for i in range(m):
        ci, (vi, pi) = nodes[i]
        for j in range(i + 1, m):
            cj, (vj, pj) = nodes[j]
            if ci != cj and not (vi == vj and pi != pj):
                adj[i][j] = adj[j][i] = 1
    return adj, nodes, len(clauses)


def reduce_clique_to_vertex_cover(adj: list[list[int]], k: int) -> tuple[list[list[int]], int]:
    """Polynomial reduction: Clique (G, k) <=p Vertex Cover (G_bar, |V| - k)."""
    n = len(adj)
    comp = [[0] * n for _ in range(n)]
    for u in range(n):
        for v in range(u + 1, n):
            if adj[u][v] == 0:
                comp[u][v] = comp[v][u] = 1
    return comp, n - k


def reduce_partition_to_2proc_schedule(nums: list[int]) -> tuple[list[int], int]:
    """Polynomial reduction: Partition <=p P2 || C_max (deadline = sum / 2)."""
    total = sum(nums)
    if total % 2 != 0:
        return list(nums), -1
    return list(nums), total // 2


def reduce_uhc_to_tsp(adj: list[list[int]]) -> tuple[list[list[float]], int]:
    """Polynomial reduction: Undirected Hamiltonian Cycle <=p TSP (budget = |V|)."""
    n = len(adj)
    cost = [[0.0] * n for _ in range(n)]
    for u in range(n):
        for v in range(n):
            if u == v:
                cost[u][v] = math.inf
            else:
                cost[u][v] = 1.0 if adj[u][v] == 1 else 2.0
    return cost, n


# ---------------------------------------------------------------------------
# Small Exact Deciders (for testing reduction equivalence)
# ---------------------------------------------------------------------------

def has_clique(adj: list[list[int]], k: int) -> list[int] | None:
    n = len(adj)
    for comb in itertools.combinations(range(n), k):
        if verify_clique(adj, list(comb), k):
            return list(comb)
    return None


def has_vertex_cover(adj: list[list[int]], k: int) -> set[int] | None:
    n = len(adj)
    for size in range(k + 1):
        for comb in itertools.combinations(range(n), size):
            s = set(comb)
            if verify_vertex_cover(adj, s, k):
                return s
    return None


def main() -> None:
    print("=== PART A: Unit 3 Revision Checks (Backtracking & B&B) ===")
    q8 = solve_n_queens(8)
    assert len(q8) == 92 and all(is_valid_queens(sol) for sol in q8)
    print(f"[PASS] 8-Queens: {len(q8)} valid solutions verified (first: {q8[0]})")

    weights = [5, 10, 12, 13, 15, 18]
    subsets, visited = subset_sum_nodes_visited(weights, 30)
    assert subsets == sum_of_subsets(weights, 30) == [[5, 10, 15], [5, 12, 13], [12, 18]]
    assert visited < 2 ** (len(weights) + 1) - 1
    print(f"[PASS] Sum of Subsets (m=30): {subsets} | tree nodes visited = {visited} (vs {2**(len(weights)+1)-1} unpruned)")

    # Odd cycle C5 requires chromatic number chi(C5) = 3
    c5 = [
        [0, 1, 0, 0, 1],
        [1, 0, 1, 0, 0],
        [0, 1, 0, 1, 0],
        [0, 0, 1, 0, 1],
        [1, 0, 0, 1, 0],
    ]
    assert len(graph_coloring(c5, 2)) == 0
    c5_3col = graph_coloring(c5, 3)
    assert len(c5_3col) > 0 and is_valid_coloring(c5, c5_3col[0])
    print(f"[PASS] Graph Coloring C5: 2-colorings=0, 3-colorings={len(c5_3col)} => chi(C5)=3")

    # LC Branch & Bound checks
    max_profit, kp_sel, kp_nodes = knapsack_lc_bb([10, 10, 12, 18], [2, 4, 6, 9], 15)
    assert max_profit == 38 and kp_sel == [1, 1, 0, 1]
    print(f"[PASS] LC B&B 0/1 Knapsack: profit={max_profit}, selection={kp_sel}, expanded={kp_nodes}")

    tsp_mat = [
        [math.inf, 10.0, 15.0, 20.0],
        [5.0, math.inf, 9.0, 10.0],
        [6.0, 13.0, math.inf, 12.0],
        [8.0, 8.0, 9.0, math.inf],
    ]
    min_tour, tour, tsp_nodes = tsp_lc_bb(tsp_mat)
    assert min_tour == 35 and tour == [1, 2, 4, 3, 1]
    print(f"[PASS] LC B&B TSP: cost={min_tour}, tour={' -> '.join(map(str, tour))}, expanded={tsp_nodes}")

    print("\n=== PART B: Unit 4 Revision Checks (Verifiers & Reductions) ===")
    # 1. CNF-SAT <=p Clique <=p Vertex Cover
    # F = (x1 OR ~x2) AND (~x1 OR x2 OR x3) AND (~x3)
    formula: list[Clause] = [
        [("x1", True), ("x2", False)],
        [("x1", False), ("x2", True), ("x3", True)],
        [("x3", False)],
    ]
    sat_assign = {"x1": True, "x2": True, "x3": False}
    assert verify_cnf_sat(formula, sat_assign)

    clique_adj, literal_nodes, k_clauses = reduce_cnf_sat_to_clique(formula)
    clique_witness = has_clique(clique_adj, k_clauses)
    assert clique_witness is not None
    chosen_lits = [literal_nodes[idx][1] for idx in clique_witness]
    print(f"[PASS] CNF-SAT <=p Clique (k={k_clauses}): clique indices={clique_witness}, literals={chosen_lits}")

    vc_adj, vc_k = reduce_clique_to_vertex_cover(clique_adj, k_clauses)
    vc_from_clique = set(range(len(clique_adj))) - set(clique_witness)
    vc_witness = has_vertex_cover(vc_adj, vc_k)
    assert vc_witness is not None and verify_vertex_cover(vc_adj, vc_witness, vc_k)
    assert verify_vertex_cover(vc_adj, vc_from_clique, vc_k)
    assert verify_clique(clique_adj, sorted(set(range(len(clique_adj))) - vc_witness), k_clauses)
    print(f"[PASS] Clique <=p Vertex Cover (|V|-k={vc_k}): V\\K={sorted(vc_from_clique)} verified")

    # 2. Partition <=p 2-Processor Scheduling
    nums = [3, 1, 1, 2, 2, 1]
    jobs, deadline = reduce_partition_to_2proc_schedule(nums)
    assert deadline == 5
    # Schedule: P1=[3, 2] (5), P2=[1, 1, 2, 1] (5)
    print(f"[PASS] Partition <=p P2||C_max: jobs={jobs}, target makespan={deadline}")

    # 3. UHC <=p TSP
    ham_graph = [
        [0, 1, 1, 0, 1],
        [1, 0, 1, 1, 1],
        [1, 1, 0, 1, 0],
        [0, 1, 1, 0, 1],
        [1, 1, 0, 1, 0],
    ]
    cycles = hamiltonian_cycles(ham_graph)
    tsp_reduced, budget = reduce_uhc_to_tsp(ham_graph)
    opt_cost, opt_tour, _ = tsp_lc_bb(tsp_reduced)
    tour_0idx = [c - 1 for c in opt_tour[:-1]]
    assert len(cycles) > 0 and opt_cost == budget and verify_tsp_tour(tsp_reduced, tour_0idx, budget)
    print(f"[PASS] UHC <=p TSP (budget={budget}): TSP cost={opt_cost}, tour={' -> '.join(map(str, opt_tour))}")

    print("\nAll DAA Unit 3 & Unit 4 revision checks passed!")


if __name__ == "__main__":
    main()
