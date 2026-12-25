"""DAA Unit 1–4 Full-Syllabus Revision Verifier.

End-to-end automated verifier covering every worked problem and cross-paradigm
check across Units 1–4 in DAA/Assignments/unit1_to_4_mock_exam_problems.md:
- Unit 1: Binary Search, Merge/Quick Sort, Min-Max comparisons, Strassen 2x2/4x4,
  and Disjoint Set Union (Union by Rank + Path Compression).
- Unit 2: Fractional Knapsack, Job Sequencing (slot + DSU), Kruskal & Prim MST,
  Dijkstra SSSP, OBST (W/C/R), 0/1 Knapsack (2D DP & H&S S^i), Held-Karp TSP DP.
- Unit 3: 4/8-Queens, Sum of Subsets pruning count, LC B&B 0/1 Knapsack & TSP
  (asserting exact agreement with Unit 2 DP!).
- Unit 4: Poly-time verifiers and reductions (CNF-SAT <=p Clique <=p Vertex Cover,
  Partition <=p P2||Cmax, UHC <=p TSP).
"""

from __future__ import annotations

import math

from unit1_divide_and_conquer_demo import (
    DisjointSet,
    binary_search_iterative,
    binary_search_recursive,
    mat_mul_standard,
    merge_sort,
    min_max_dc,
    quick_sort_inplace,
    strassen_multiply,
)
from unit2_greedy_dp_demo import (
    dijkstra_sssp,
    fractional_knapsack,
    job_sequencing_deadlines,
    job_sequencing_dsu,
    knapsack_01_dp,
    knapsack_01_merging_purging,
    kruskal_mst,
    optimal_bst,
    prim_mst,
    tsp_held_karp_dp,
)
from unit3_backtracking_demo import hamiltonian_cycles, solve_n_queens, sum_of_subsets
from unit3_branch_and_bound_demo import knapsack_lc_bb, tsp_lc_bb
from unit3_unit4_revision_practice import (
    Clause,
    has_clique,
    has_vertex_cover,
    is_valid_queens,
    reduce_clique_to_vertex_cover,
    reduce_cnf_sat_to_clique,
    reduce_partition_to_2proc_schedule,
    reduce_uhc_to_tsp,
    subset_sum_nodes_visited,
    verify_clique,
    verify_cnf_sat,
    verify_tsp_tour,
    verify_vertex_cover,
)


def verify_unit1() -> None:
    arr = [4, 9, 13, 21, 34, 42, 55, 68]
    assert binary_search_iterative(arr, 42) == binary_search_recursive(arr, 42) == 5
    assert binary_search_iterative(arr, 100) == binary_search_recursive(arr, 100) == -1

    unsorted = [38, 27, 43, 3, 9, 82, 10]
    qs = unsorted.copy()
    quick_sort_inplace(qs)
    assert merge_sort(unsorted) == qs == [3, 9, 10, 27, 38, 43, 82]

    mn, mx, comps = min_max_dc([22, 13, -5, -8, 15, 60, 17, 31])
    assert (mn, mx) == (-8, 60) and comps == (3 * 8) // 2 - 2  # exactly 10 comparisons

    a2 = [[1, 3], [7, 5]]
    b2 = [[6, 8], [4, 2]]
    c2 = strassen_multiply(a2, b2)
    assert c2 == mat_mul_standard(a2, b2) == [[18, 14], [62, 66]]

    dsu = DisjointSet(7)
    for u, v in [(0, 1), (1, 2), (3, 4), (4, 5), (2, 5)]:
        dsu.union(u, v)
    root = dsu.find(5)
    assert root == 0 and dsu.parent[5] == 0
    print(f"[Unit 1] Strassen2x2={c2} | MinMaxComps(n=8)={comps} | DSU find(5)={root}, parent[5]={dsu.parent[5]}")


def verify_unit2() -> tuple[int, int]:
    frac_p, _ = fractional_knapsack([60, 100, 120], [10, 20, 30], 50)
    assert math.isclose(frac_p, 240.0)

    jobs = [("J1", 2, 100), ("J2", 1, 19), ("J3", 2, 27), ("J4", 1, 25), ("J5", 3, 15)]
    jp, j_order = job_sequencing_deadlines(jobs)
    jp_dsu, _ = job_sequencing_dsu(jobs)
    assert jp == jp_dsu == 142 and j_order == ["J3", "J1", "J5"]

    mst_edges = [(0, 1, 4), (0, 2, 1), (1, 2, 2), (1, 3, 5), (2, 3, 8), (2, 4, 10), (3, 4, 2)]
    kw, _ = kruskal_mst(5, mst_edges)
    pw, _ = prim_mst(5, mst_edges)
    assert kw == pw == 10

    dists = dijkstra_sssp(
        5,
        [(0, 1, 10), (0, 4, 5), (1, 2, 1), (1, 4, 2), (2, 3, 4), (3, 0, 7), (3, 2, 6), (4, 1, 3), (4, 2, 9), (4, 3, 2)],
        0,
    )
    assert dists == [0.0, 8.0, 9.0, 7.0, 5.0]

    obst_cost, W, C, R = optimal_bst([10, 20, 30, 40], [3, 3, 1, 1], [2, 3, 1, 1, 1])
    assert obst_cost == 32 and W[0][4] == 16 and R[0][4] == 2

    kp_dp, kp_sel = knapsack_01_dp([10, 10, 12, 18], [2, 4, 6, 9], 15)
    kp_hs, s_sets = knapsack_01_merging_purging([10, 10, 12, 18], [2, 4, 6, 9], 15)
    assert kp_dp == kp_hs == 38 and kp_sel == [1, 1, 0, 1]
    assert s_sets[-1] == [(0, 0), (10, 2), (20, 6), (22, 8), (28, 11), (32, 12), (38, 15)]

    tsp_mat = [
        [math.inf, 10.0, 15.0, 20.0],
        [5.0, math.inf, 9.0, 10.0],
        [6.0, 13.0, math.inf, 12.0],
        [8.0, 8.0, 9.0, math.inf],
    ]
    tsp_dp, tsp_tour = tsp_held_karp_dp(tsp_mat)
    assert tsp_dp == 35 and tsp_tour == [1, 2, 4, 3, 1]
    print(f"[Unit 2] JobSeq={jp} | MST={kw} | Dijkstra={list(map(int, dists))} | OBST={obst_cost} | KP_DP={kp_dp} | TSP_DP={tsp_dp}")
    return kp_dp, tsp_dp


def verify_unit3(expected_kp: int, expected_tsp: int) -> None:
    q4 = solve_n_queens(4)
    q8 = solve_n_queens(8)
    assert q4 == [[2, 4, 1, 3], [3, 1, 4, 2]]
    assert len(q8) == 92 and all(is_valid_queens(s) for s in q8)

    subsets, visited = subset_sum_nodes_visited([5, 10, 12, 13, 15, 18], 30)
    assert subsets == sum_of_subsets([5, 10, 12, 13, 15, 18], 30) == [[5, 10, 15], [5, 12, 13], [12, 18]]
    assert visited == 46

    kp_bb, kp_sel, _ = knapsack_lc_bb([10, 10, 12, 18], [2, 4, 6, 9], 15)
    assert kp_bb == expected_kp == 38 and kp_sel == [1, 1, 0, 1]

    tsp_mat = [
        [math.inf, 10.0, 15.0, 20.0],
        [5.0, math.inf, 9.0, 10.0],
        [6.0, 13.0, math.inf, 12.0],
        [8.0, 8.0, 9.0, math.inf],
    ]
    tsp_bb, tsp_tour, _ = tsp_lc_bb(tsp_mat)
    assert tsp_bb == expected_tsp == 35 and tsp_tour == [1, 2, 4, 3, 1]
    print(f"[Unit 3] 4Q={len(q4)}, 8Q={len(q8)} | SubsetNodes={visited} | LC_BB_KP={kp_bb}==DP | LC_BB_TSP={tsp_bb}==DP")


def verify_unit4() -> None:
    formula: list[Clause] = [
        [("x1", True), ("x2", False)],
        [("x1", False), ("x2", True), ("x3", True)],
        [("x3", False)],
    ]
    assert verify_cnf_sat(formula, {"x1": True, "x2": True, "x3": False})

    clique_adj, _, k_clauses = reduce_cnf_sat_to_clique(formula)
    clique_w = has_clique(clique_adj, k_clauses)
    assert clique_w is not None and verify_clique(clique_adj, clique_w, k_clauses)

    vc_adj, vc_k = reduce_clique_to_vertex_cover(clique_adj, k_clauses)
    vc_w = has_vertex_cover(vc_adj, vc_k)
    assert vc_w is not None and verify_vertex_cover(vc_adj, vc_w, vc_k)

    jobs, makespan = reduce_partition_to_2proc_schedule([3, 1, 1, 2, 2, 1])
    assert sum(jobs) == 10 and makespan == 5

    ham_graph = [
        [0, 1, 1, 0, 1],
        [1, 0, 1, 1, 1],
        [1, 1, 0, 1, 0],
        [0, 1, 1, 0, 1],
        [1, 1, 0, 1, 0],
    ]
    assert len(hamiltonian_cycles(ham_graph)) > 0
    tsp_red, budget = reduce_uhc_to_tsp(ham_graph)
    opt_cost, opt_tour, _ = tsp_lc_bb(tsp_red)
    assert opt_cost == budget == 5 and verify_tsp_tour(tsp_red, [c - 1 for c in opt_tour[:-1]], budget)
    print(f"[Unit 4] SAT<=p Clique(k={k_clauses})<=p VC(k={vc_k}) | Partition<=p P2({makespan}) | UHC<=p TSP(cost={opt_cost})")


def main() -> None:
    verify_unit1()
    kp_dp, tsp_dp = verify_unit2()
    verify_unit3(kp_dp, tsp_dp)
    verify_unit4()
    print("\nAll DAA Unit 1-4 full-syllabus verification checks passed.")


if __name__ == "__main__":
    main()
