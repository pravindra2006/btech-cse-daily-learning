"""DAA Unit 3: Branch and Bound Algorithms Demo.

Demonstrates Least-Cost (LC) Branch and Bound for:
1. 0/1 Knapsack Problem (Fractional relaxation lower bound on negated profit)
2. Traveling Salesperson Problem (Reduced Cost Matrix method)
"""

from __future__ import annotations

import heapq
import math
from dataclasses import dataclass, field

INF = math.inf


@dataclass(order=True)
class KnapsackNode:
    lower_bound: float
    level: int = field(compare=False)
    profit: int = field(compare=False)
    weight: int = field(compare=False)
    taken: tuple[int, ...] = field(compare=False)


def knapsack_lc_bb(profits: list[int], weights: list[int], capacity: int) -> tuple[int, list[int], int]:
    """Solve 0/1 Knapsack using Least-Cost Branch & Bound.

    Returns (max_profit, selection_vector_in_original_order, nodes_expanded).
    """
    n = len(profits)
    items = sorted(
        [(profits[i], weights[i], i) for i in range(n)],
        key=lambda item: item[0] / item[1],
        reverse=True,
    )

    def bounds(level: int, curr_profit: int, curr_weight: int) -> tuple[float, float]:
        """Return (fractional_lower_bound, integer_upper_bound) on negated profit."""
        if curr_weight > capacity:
            return INF, INF
        w = curr_weight
        int_p = curr_profit
        frac_p = float(curr_profit)
        i = level
        while i < n and w + items[i][1] <= capacity:
            w += items[i][1]
            int_p += items[i][0]
            frac_p += items[i][0]
            i += 1
        if i < n and w < capacity:
            frac_p += (capacity - w) * (items[i][0] / items[i][1])
        return -frac_p, -float(int_p)

    root_lb, root_ub = bounds(0, 0, 0)
    best_upper = root_ub
    best_taken: tuple[int, ...] = (0,) * n
    pq: list[KnapsackNode] = [KnapsackNode(root_lb, 0, 0, 0, ())]
    expanded = 0

    while pq:
        node = heapq.heappop(pq)
        if node.lower_bound > best_upper:
            continue
        expanded += 1
        if node.level == n:
            if -node.profit <= best_upper:
                best_upper = float(-node.profit)
                best_taken = node.taken
            continue

        item_p, item_w, _ = items[node.level]
        # Branch 1: include item
        inc_w = node.weight + item_w
        inc_p = node.profit + item_p
        if inc_w <= capacity:
            lb, ub = bounds(node.level + 1, inc_p, inc_w)
            if ub <= best_upper:
                best_upper = ub
                if node.level + 1 == n:
                    best_taken = node.taken + (1,)
            if lb <= best_upper:
                heapq.heappush(pq, KnapsackNode(lb, node.level + 1, inc_p, inc_w, node.taken + (1,)))

        # Branch 2: exclude item
        lb_exc, ub_exc = bounds(node.level + 1, node.profit, node.weight)
        if ub_exc <= best_upper:
            best_upper = ub_exc
            if node.level + 1 == n:
                best_taken = node.taken + (0,)
        if lb_exc <= best_upper:
            heapq.heappush(pq, KnapsackNode(lb_exc, node.level + 1, node.profit, node.weight, node.taken + (0,)))

    # Map selection back to original item indices
    selection = [0] * n
    for sorted_idx, bit in enumerate(best_taken):
        selection[items[sorted_idx][2]] = bit

    return int(-best_upper), selection, expanded


def reduce_matrix(matrix: list[list[float]]) -> tuple[list[list[float]], float]:
    """Perform row and column reduction; return (reduced_matrix, reduction_cost)."""
    n = len(matrix)
    mat = [row.copy() for row in matrix]
    cost = 0.0

    for i in range(n):
        row_min = min(mat[i])
        if 0 < row_min < INF:
            cost += row_min
            for j in range(n):
                if mat[i][j] < INF:
                    mat[i][j] -= row_min

    for j in range(n):
        col_min = min(mat[i][j] for i in range(n))
        if 0 < col_min < INF:
            cost += col_min
            for i in range(n):
                if mat[i][j] < INF:
                    mat[i][j] -= col_min

    return mat, cost


@dataclass(order=True)
class TspNode:
    bound: float
    path: tuple[int, ...] = field(compare=False)
    matrix: list[list[float]] = field(compare=False)


def tsp_lc_bb(cost_matrix: list[list[float]]) -> tuple[int, list[int], int]:
    """Solve Asymmetric/Symmetric TSP using LC Branch & Bound (1-indexed tour)."""
    n = len(cost_matrix)
    root_mat, root_bound = reduce_matrix(cost_matrix)
    pq: list[TspNode] = [TspNode(root_bound, (0,), root_mat)]
    best_cost = INF
    best_path: tuple[int, ...] = ()
    expanded = 0

    while pq:
        node = heapq.heappop(pq)
        if node.bound >= best_cost:
            continue
        expanded += 1
        curr = node.path[-1]

        if len(node.path) == n:
            if cost_matrix[curr][0] < INF:
                total = sum(
                    cost_matrix[node.path[k]][node.path[k + 1]] for k in range(n - 1)
                ) + cost_matrix[curr][0]
                if total < best_cost:
                    best_cost = total
                    best_path = node.path
            continue

        for nxt in range(n):
            if nxt in node.path or node.matrix[curr][nxt] == INF:
                continue

            child_mat = [row.copy() for row in node.matrix]
            for k in range(n):
                child_mat[curr][k] = INF
                child_mat[k][nxt] = INF
            child_mat[nxt][0] = INF  # Prevent premature subtour back to start

            reduced, red_cost = reduce_matrix(child_mat)
            child_bound = node.bound + node.matrix[curr][nxt] + red_cost
            if child_bound < best_cost:
                heapq.heappush(pq, TspNode(child_bound, node.path + (nxt,), reduced))

    tour = [city + 1 for city in best_path] + [1]
    return int(best_cost), tour, expanded


def main() -> None:
    print("=== 1. 0/1 Knapsack (LC Branch & Bound) ===")
    profits = [10, 10, 12, 18]
    weights = [2, 4, 6, 9]
    capacity = 15
    max_profit, selection, kp_nodes = knapsack_lc_bb(profits, weights, capacity)
    print(f"Profits = {profits}, Weights = {weights}, Capacity = {capacity}")
    print(f"Optimal Profit = {max_profit}, Selection = {selection}, Nodes Expanded = {kp_nodes}")

    print("\n=== 2. Traveling Salesperson Problem (LC Branch & Bound) ===")
    tsp_matrix = [
        [INF, 10.0, 15.0, 20.0],
        [5.0, INF, 9.0, 10.0],
        [6.0, 13.0, INF, 12.0],
        [8.0, 8.0, 9.0, INF],
    ]
    min_cost, tour, tsp_nodes = tsp_lc_bb(tsp_matrix)
    print(f"Optimal Tour = {' -> '.join(map(str, tour))}")
    print(f"Minimum Tour Cost = {min_cost}, Nodes Expanded = {tsp_nodes}")


if __name__ == "__main__":
    main()
