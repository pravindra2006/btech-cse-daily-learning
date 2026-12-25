"""DAA Unit 2: Greedy Method & Dynamic Programming Demos.

Covers core Unit 2 algorithms from PCC-CSE-307G & LC-CSE-325G:
Greedy Method:
1. Fractional Knapsack
2. Job Sequencing with Deadlines (slot-based + Disjoint Set Union)
3. Minimum Cost Spanning Tree (Kruskal's & Prim's algorithms)
4. Single-Source Shortest Paths (Dijkstra's algorithm)

Dynamic Programming:
5. Optimal Binary Search Tree (OBST: W, C, R tables + root selection)
6. 0/1 Knapsack (2D DP table + Horowitz-Sahni Merging/Purging S^i method)
7. Traveling Salesperson Problem (Held-Karp Bitmask DP)
"""

from __future__ import annotations

import heapq
import math

from unit1_divide_and_conquer_demo import DisjointSet

INF = math.inf


# ---------------------------------------------------------------------------
# Part A: Greedy Method
# ---------------------------------------------------------------------------

def fractional_knapsack(profits: list[int], weights: list[int], capacity: int) -> tuple[float, list[tuple[int, float]]]:
    """Solve Fractional Knapsack in O(n log n) by descending profit/weight ratio."""
    items = sorted(
        [(profits[i] / weights[i], profits[i], weights[i], i) for i in range(len(profits))],
        reverse=True,
    )
    rem = float(capacity)
    total_profit = 0.0
    fractions: list[tuple[int, float]] = []
    for ratio, p, w, idx in items:
        if rem <= 0:
            break
        take = min(1.0, rem / w)
        total_profit += p * take
        rem -= w * take
        fractions.append((idx, take))
    return total_profit, fractions


def job_sequencing_deadlines(jobs: list[tuple[str, int, int]]) -> tuple[int, list[str]]:
    """Greedy Job Sequencing with Deadlines: jobs = [(id, deadline, profit), ...]."""
    sorted_jobs = sorted(jobs, key=lambda j: j[2], reverse=True)
    max_d = max((d for _, d, _ in jobs), default=0)
    slots: list[str | None] = [None] * (max_d + 1)
    total_profit = 0
    for job_id, deadline, profit in sorted_jobs:
        for t in range(min(deadline, max_d), 0, -1):
            if slots[t] is None:
                slots[t] = job_id
                total_profit += profit
                break
    return total_profit, [s for s in slots[1:] if s is not None]


def job_sequencing_dsu(jobs: list[tuple[str, int, int]]) -> tuple[int, list[tuple[int, str]]]:
    """Fast O(n log n) Job Sequencing using Disjoint Set slot collapsing."""
    sorted_jobs = sorted(jobs, key=lambda j: j[2], reverse=True)
    max_d = max((d for _, d, _ in jobs), default=0)
    parent = list(range(max_d + 1))

    def find_slot(s: int) -> int:
        if parent[s] != s:
            parent[s] = find_slot(parent[s])
        return parent[s]

    total_profit = 0
    scheduled: list[tuple[int, str]] = []
    for job_id, deadline, profit in sorted_jobs:
        avail = find_slot(min(deadline, max_d))
        if avail > 0:
            parent[avail] = find_slot(avail - 1)
            total_profit += profit
            scheduled.append((avail, job_id))
    scheduled.sort()
    return total_profit, scheduled


def kruskal_mst(num_vertices: int, edges: list[tuple[int, int, int]]) -> tuple[int, list[tuple[int, int, int]]]:
    """Kruskal's MST using Disjoint Set Union. edges = [(u, v, weight), ...]."""
    dsu = DisjointSet(num_vertices)
    mst_edges: list[tuple[int, int, int]] = []
    total_weight = 0
    for u, v, w in sorted(edges, key=lambda e: e[2]):
        if dsu.union(u, v):
            mst_edges.append((u, v, w))
            total_weight += w
            if len(mst_edges) == num_vertices - 1:
                break
    return total_weight, mst_edges


def prim_mst(num_vertices: int, edges: list[tuple[int, int, int]], start: int = 0) -> tuple[int, list[tuple[int, int, int]]]:
    """Prim's MST using a min-heap priority queue."""
    adj: list[list[tuple[int, int]]] = [[] for _ in range(num_vertices)]
    for u, v, w in edges:
        adj[u].append((v, w))
        adj[v].append((u, w))

    visited = [False] * num_vertices
    pq: list[tuple[int, int, int]] = [(0, start, -1)]
    mst_edges: list[tuple[int, int, int]] = []
    total_weight = 0

    while pq and len(mst_edges) < num_vertices - 1:
        w, u, parent = heapq.heappop(pq)
        if visited[u]:
            continue
        visited[u] = True
        if parent != -1:
            mst_edges.append((parent, u, w))
            total_weight += w
        for nxt, edge_w in adj[u]:
            if not visited[nxt]:
                heapq.heappush(pq, (edge_w, nxt, u))
    return total_weight, mst_edges


def dijkstra_sssp(num_vertices: int, directed_edges: list[tuple[int, int, int]], src: int) -> list[float]:
    """Single-Source Shortest Paths for non-negative edge weights."""
    adj: list[list[tuple[int, int]]] = [[] for _ in range(num_vertices)]
    for u, v, w in directed_edges:
        adj[u].append((v, w))
    dist = [INF] * num_vertices
    dist[src] = 0.0
    pq: list[tuple[float, int]] = [(0.0, src)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]:
            continue
        for v, w in adj[u]:
            if d + w < dist[v]:
                dist[v] = d + w
                heapq.heappush(pq, (dist[v], v))
    return dist


# ---------------------------------------------------------------------------
# Part B: Dynamic Programming
# ---------------------------------------------------------------------------

def optimal_bst(keys: list[int], p: list[int], q: list[int]) -> tuple[int, list[list[int]], list[list[int]], list[list[int]]]:
    """Compute OBST tables W, C, R (1-indexed keys[0..n-1], q[0..n]).

    Note: p[0..n-1] are frequencies for keys a_1..a_n; q[0..n] are unsuccessful
    frequencies for d_0..d_n. Using integer frequencies avoids floating rounding.
    """
    n = len(keys)
    w = [[0] * (n + 1) for _ in range(n + 1)]
    c = [[0] * (n + 1) for _ in range(n + 1)]
    r = [[0] * (n + 1) for _ in range(n + 1)]

    for i in range(n + 1):
        w[i][i] = q[i]
        c[i][i] = 0
        r[i][i] = 0

    for length in range(1, n + 1):
        for i in range(0, n - length + 1):
            j = i + length
            w[i][j] = w[i][j - 1] + p[j - 1] + q[j]
            best_cost = None
            best_root = -1
            for k in range(i + 1, j + 1):
                cand = c[i][k - 1] + c[k][j] + w[i][j]
                if best_cost is None or cand < best_cost:
                    best_cost = cand
                    best_root = k
            assert best_cost is not None
            c[i][j] = best_cost
            r[i][j] = best_root

    return c[0][n], w, c, r


def knapsack_01_dp(profits: list[int], weights: list[int], capacity: int) -> tuple[int, list[int]]:
    """0/1 Knapsack bottom-up DP in O(n * capacity) with item reconstruction."""
    n = len(profits)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        pi, wi = profits[i - 1], weights[i - 1]
        for w in range(capacity + 1):
            dp[i][w] = dp[i - 1][w]
            if wi <= w and dp[i - 1][w - wi] + pi > dp[i][w]:
                dp[i][w] = dp[i - 1][w - wi] + pi

    sel = [0] * n
    w = capacity
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            sel[i - 1] = 1
            w -= weights[i - 1]
    return dp[n][capacity], sel


def knapsack_01_merging_purging(profits: list[int], weights: list[int], capacity: int) -> tuple[int, list[list[tuple[int, int]]]]:
    """Horowitz & Sahni S^i merging/purging dominance method for 0/1 Knapsack."""
    s_sets: list[list[tuple[int, int]]] = [[(0, 0)]]
    for p, w in zip(profits, weights):
        prev = s_sets[-1]
        s_shifted = [(cp + p, cw + w) for cp, cw in prev if cw + w <= capacity]
        # Merge sorted by weight ascending (then profit descending on ties)
        combined = sorted(prev + s_shifted, key=lambda pair: (pair[1], -pair[0]))
        purged: list[tuple[int, int]] = []
        max_p_so_far = -1
        for cp, cw in combined:
            if cp > max_p_so_far:
                purged.append((cp, cw))
                max_p_so_far = cp
        s_sets.append(purged)
    return s_sets[-1][-1][0], s_sets


def tsp_held_karp_dp(cost: list[list[float]]) -> tuple[int, list[int]]:
    """Solve TSP via Held-Karp Bitmask DP in O(n^2 * 2^n), returning 1-indexed tour."""
    n = len(cost)
    full_mask = (1 << n) - 1
    # dp[(mask, last)] = min cost from city 0 visiting cities in `mask` ending at `last`
    dp: dict[tuple[int, int], float] = {(1, 0): 0.0}
    parent: dict[tuple[int, int], int] = {}

    for mask in range(1, full_mask + 1):
        if not (mask & 1):
            continue
        for u in range(n):
            if not (mask & (1 << u)) or (mask, u) not in dp:
                continue
            cur_cost = dp[(mask, u)]
            for v in range(1, n):
                if mask & (1 << v) or math.isinf(cost[u][v]):
                    continue
                nxt_mask = mask | (1 << v)
                cand = cur_cost + cost[u][v]
                if cand < dp.get((nxt_mask, v), INF):
                    dp[(nxt_mask, v)] = cand
                    parent[(nxt_mask, v)] = u

    best_cost = INF
    last_city = -1
    for u in range(1, n):
        if (full_mask, u) in dp and not math.isinf(cost[u][0]):
            total = dp[(full_mask, u)] + cost[u][0]
            if total < best_cost:
                best_cost = total
                last_city = u

    tour_rev = [0]
    mask = full_mask
    curr = last_city
    while curr != 0:
        tour_rev.append(curr)
        prev = parent[(mask, curr)]
        mask ^= 1 << curr
        curr = prev
    tour_rev.append(0)
    tour_1idx = [c + 1 for c in reversed(tour_rev)]
    return int(best_cost), tour_1idx


def main() -> None:
    print("=== Unit 2A: Greedy Demos ===")
    frac_p, frac_sel = fractional_knapsack([60, 100, 120], [10, 20, 30], 50)
    assert math.isclose(frac_p, 240.0)
    print(f"Fractional Knapsack profit={frac_p}, picks={frac_sel}")

    jobs = [("J1", 2, 100), ("J2", 1, 19), ("J3", 2, 27), ("J4", 1, 25), ("J5", 3, 15)]
    j_prof, j_order = job_sequencing_deadlines(jobs)
    j_prof_dsu, _ = job_sequencing_dsu(jobs)
    assert j_prof == j_prof_dsu == 142 and j_order == ["J3", "J1", "J5"]
    print(f"Job Sequencing profit={j_prof}, schedule={j_order}")

    mst_edges = [(0, 1, 4), (0, 2, 1), (1, 2, 2), (1, 3, 5), (2, 3, 8), (2, 4, 10), (3, 4, 2)]
    kw, _ = kruskal_mst(5, mst_edges)
    pw, _ = prim_mst(5, mst_edges)
    assert kw == pw == 10
    print(f"MST Weight: Kruskal={kw}, Prim={pw}")

    dists = dijkstra_sssp(5, [(0, 1, 10), (0, 4, 5), (1, 2, 1), (1, 4, 2), (2, 3, 4), (3, 0, 7), (3, 2, 6), (4, 1, 3), (4, 2, 9), (4, 3, 2)], 0)
    assert dists == [0.0, 8.0, 9.0, 7.0, 5.0]
    print(f"Dijkstra distances from 0: {dists}")

    print("\n=== Unit 2B: Dynamic Programming Demos ===")
    # Classic Horowitz & Sahni n=4 OBST: keys (10, 20, 30, 40), p=(3,3,1,1), q=(2,3,1,1,1)
    obst_cost, W, C, R = optimal_bst([10, 20, 30, 40], [3, 3, 1, 1], [2, 3, 1, 1, 1])
    assert obst_cost == 32 and R[0][4] == 2
    print(f"OBST cost={obst_cost}, root index={R[0][4]}, W[0][4]={W[0][4]}")

    kp_dp, kp_sel = knapsack_01_dp([10, 10, 12, 18], [2, 4, 6, 9], 15)
    kp_hs, s_sets = knapsack_01_merging_purging([10, 10, 12, 18], [2, 4, 6, 9], 15)
    assert kp_dp == kp_hs == 38 and kp_sel == [1, 1, 0, 1]
    print(f"0/1 Knapsack DP={kp_dp}, H&S S^4={s_sets[-1]}, sel={kp_sel}")

    tsp_mat = [
        [INF, 10.0, 15.0, 20.0],
        [5.0, INF, 9.0, 10.0],
        [6.0, 13.0, INF, 12.0],
        [8.0, 8.0, 9.0, INF],
    ]
    tsp_cost, tsp_tour = tsp_held_karp_dp(tsp_mat)
    assert tsp_cost == 35 and tsp_tour == [1, 2, 4, 3, 1]
    print(f"Held-Karp TSP cost={tsp_cost}, tour={' -> '.join(map(str, tsp_tour))}")


if __name__ == "__main__":
    main()
