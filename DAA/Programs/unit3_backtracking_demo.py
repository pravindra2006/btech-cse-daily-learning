"""DAA Unit 3: Backtracking Algorithms Demo.

Demonstrates the four core backtracking problems covered in Unit 3:
1. N-Queens (4-Queens & 8-Queens)
2. Sum of Subsets
3. m-Coloring (Graph Colouring)
4. Hamiltonian Cycles
"""

from __future__ import annotations


def solve_n_queens(n: int) -> list[list[int]]:
    """Return all 1-indexed column placements for n non-attacking queens."""
    board = [0] * n
    solutions: list[list[int]] = []

    def can_place(row: int, col: int) -> bool:
        for prev_row in range(row):
            if board[prev_row] == col or abs(board[prev_row] - col) == abs(prev_row - row):
                return False
        return True

    def backtrack(row: int) -> None:
        if row == n:
            solutions.append([c + 1 for c in board])
            return
        for col in range(n):
            if can_place(row, col):
                board[row] = col
                backtrack(row + 1)

    backtrack(0)
    return solutions


def print_chessboard(solution: list[int]) -> None:
    """Pretty-print an N-Queens solution (1-indexed columns)."""
    n = len(solution)
    for col in solution:
        row_cells = ["Q" if j == col else "." for j in range(1, n + 1)]
        print("    " + " ".join(row_cells))


def sum_of_subsets(weights: list[int], target: int) -> list[list[int]]:
    """Find all subsets of sorted weights summing to target using bounding."""
    sorted_w = sorted(weights)
    n = len(sorted_w)
    x = [0] * n
    results: list[list[int]] = []

    def backtrack(curr_sum: int, idx: int, rem_sum: int) -> None:
        if curr_sum == target:
            results.append([sorted_w[i] for i in range(idx) if x[i] == 1])
            return
        if idx >= n:
            return

        # Left branch: include sorted_w[idx] if it does not overshoot target
        if curr_sum + sorted_w[idx] <= target:
            x[idx] = 1
            backtrack(curr_sum + sorted_w[idx], idx + 1, rem_sum - sorted_w[idx])
            x[idx] = 0

        # Right branch: exclude sorted_w[idx] if remaining items can still reach target
        if curr_sum + (rem_sum - sorted_w[idx]) >= target:
            backtrack(curr_sum, idx + 1, rem_sum - sorted_w[idx])

    backtrack(0, 0, sum(sorted_w))
    return results


def graph_coloring(adj: list[list[int]], num_colors: int) -> list[list[int]]:
    """Find all valid m-colorings of an undirected graph."""
    n = len(adj)
    colors = [0] * n
    solutions: list[list[int]] = []

    def is_safe(vertex: int, color: int) -> bool:
        return all(not (adj[vertex][nbr] and colors[nbr] == color) for nbr in range(n))

    def backtrack(vertex: int) -> None:
        if vertex == n:
            solutions.append(colors.copy())
            return
        for color in range(1, num_colors + 1):
            if is_safe(vertex, color):
                colors[vertex] = color
                backtrack(vertex + 1)
                colors[vertex] = 0

    backtrack(0)
    return solutions


def hamiltonian_cycles(adj: list[list[int]]) -> list[list[int]]:
    """Find all Hamiltonian cycles starting and ending at vertex 1 (1-indexed)."""
    n = len(adj)
    path = [0] * n
    visited = [False] * n
    cycles: list[list[int]] = []

    path[0] = 0
    visited[0] = True

    def backtrack(pos: int) -> None:
        if pos == n:
            if adj[path[n - 1]][path[0]] == 1:
                cycles.append([v + 1 for v in path] + [1])
            return
        for v in range(1, n):
            if not visited[v] and adj[path[pos - 1]][v] == 1:
                visited[v] = True
                path[pos] = v
                backtrack(pos + 1)
                visited[v] = False

    backtrack(1)
    return cycles


def main() -> None:
    print("=== 1. N-Queens Problem ===")
    q4 = solve_n_queens(4)
    q8 = solve_n_queens(8)
    print(f"4-Queens total solutions: {len(q4)} -> {q4}")
    print(f"8-Queens total solutions: {len(q8)} (first: {q8[0]})")
    print_chessboard(q8[0])

    print("\n=== 2. Sum of Subsets ===")
    weights = [5, 10, 12, 13, 15, 18]
    target = 30
    subsets = sum_of_subsets(weights, target)
    print(f"Weights = {weights}, Target = {target}")
    for sub in subsets:
        print(f"  Subset: {sub} (sum={sum(sub)})")

    print("\n=== 3. Graph Colouring (m = 3) ===")
    color_graph = [
        [0, 1, 1, 1],
        [1, 0, 1, 0],
        [1, 1, 0, 1],
        [1, 0, 1, 0],
    ]
    colorings = graph_coloring(color_graph, 3)
    print(f"Total 3-colorings: {len(colorings)}, first valid assignment: {colorings[0]}")

    print("\n=== 4. Hamiltonian Cycles ===")
    ham_graph = [
        [0, 1, 1, 0, 1],
        [1, 0, 1, 1, 1],
        [1, 1, 0, 1, 0],
        [0, 1, 1, 0, 1],
        [1, 1, 0, 1, 0],
    ]
    cycles = hamiltonian_cycles(ham_graph)
    print(f"Total Hamiltonian cycles (start=1): {len(cycles)}")
    for c in cycles:
        print("  " + " -> ".join(map(str, c)))


if __name__ == "__main__":
    main()
