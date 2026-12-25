"""DAA Unit 1: Asymptotics, Disjoint Set Union & Divide-and-Conquer Demos.

Covers core Unit 1 algorithms from PCC-CSE-307G & LC-CSE-325G:
1. Iterative and Recursive Binary Search
2. Merge Sort & Quick Sort (with Divide-and-Conquer comparison)
3. Divide-and-Conquer Min-Max (uses <= floor(3n/2) - 2 comparisons)
4. Strassen's Matrix Multiplication (7 recursive sub-products, O(n^2.807))
5. Disjoint Set Union (Union by Rank + Path Compression / Collapsing Find)
"""

from __future__ import annotations


# ---------------------------------------------------------------------------
# 1. Iterative & Recursive Binary Search
# ---------------------------------------------------------------------------

def binary_search_iterative(arr: list[int], target: int) -> int:
    """Return index of target in sorted arr, or -1 if absent. O(log n) time, O(1) space."""
    low, high = 0, len(arr) - 1
    while low <= high:
        mid = low + (high - low) // 2
        if arr[mid] == target:
            return mid
        if arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


def binary_search_recursive(arr: list[int], target: int, low: int = 0, high: int | None = None) -> int:
    """Recursive Binary Search. T(n) = T(n/2) + O(1) => Theta(log n) time & stack space."""
    if high is None:
        high = len(arr) - 1
    if low > high:
        return -1
    mid = low + (high - low) // 2
    if arr[mid] == target:
        return mid
    if arr[mid] < target:
        return binary_search_recursive(arr, target, mid + 1, high)
    return binary_search_recursive(arr, target, low, mid - 1)


# ---------------------------------------------------------------------------
# 2. Merge Sort & Quick Sort
# ---------------------------------------------------------------------------

def merge_sort(arr: list[int]) -> list[int]:
    """Stable Divide-and-Conquer sort. T(n) = 2T(n/2) + Theta(n) => Theta(n log n)."""
    if len(arr) <= 1:
        return arr.copy()
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    merged: list[int] = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


def quick_sort_inplace(arr: list[int], low: int = 0, high: int | None = None) -> None:
    """In-place Lomuto Quick Sort. Average Theta(n log n), Worst Theta(n^2)."""
    if high is None:
        high = len(arr) - 1
    if low >= high:
        return
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    pivot_idx = i + 1
    arr[pivot_idx], arr[high] = arr[high], arr[pivot_idx]
    quick_sort_inplace(arr, low, pivot_idx - 1)
    quick_sort_inplace(arr, pivot_idx + 1, high)


# ---------------------------------------------------------------------------
# 3. Divide-and-Conquer Min-Max
# ---------------------------------------------------------------------------

def min_max_dc(arr: list[int], low: int = 0, high: int | None = None) -> tuple[int, int, int]:
    """Return (min_val, max_val, comparisons_used) using Divide & Conquer."""
    if high is None:
        high = len(arr) - 1
    if low == high:
        return arr[low], arr[low], 0
    if high == low + 1:
        if arr[low] < arr[high]:
            return arr[low], arr[high], 1
        return arr[high], arr[low], 1
    mid = (low + high) // 2
    min1, max1, c1 = min_max_dc(arr, low, mid)
    min2, max2, c2 = min_max_dc(arr, mid + 1, high)
    return min(min1, min2), max(max1, max2), c1 + c2 + 2


# ---------------------------------------------------------------------------
# 4. Strassen's Matrix Multiplication (Power-of-2 Square Matrices)
# ---------------------------------------------------------------------------

Matrix = list[list[int]]


def _mat_add(a: Matrix, b: Matrix) -> Matrix:
    n = len(a)
    return [[a[i][j] + b[i][j] for j in range(n)] for i in range(n)]


def _mat_sub(a: Matrix, b: Matrix) -> Matrix:
    n = len(a)
    return [[a[i][j] - b[i][j] for j in range(n)] for i in range(n)]


def mat_mul_standard(a: Matrix, b: Matrix) -> Matrix:
    n = len(a)
    res = [[0] * n for _ in range(n)]
    for i in range(n):
        for k in range(n):
            aik = a[i][k]
            for j in range(n):
                res[i][j] += aik * b[k][j]
    return res


def strassen_multiply(a: Matrix, b: Matrix) -> Matrix:
    """Multiply two n x n matrices (n power of 2) via Strassen's 7 products."""
    n = len(a)
    if n == 1:
        return [[a[0][0] * b[0][0]]]
    if n & (n - 1) != 0:
        raise ValueError("Matrix dimension must be a power of 2 for direct Strassen demo.")

    half = n // 2
    a11 = [row[:half] for row in a[:half]]
    a12 = [row[half:] for row in a[:half]]
    a21 = [row[:half] for row in a[half:]]
    a22 = [row[half:] for row in a[half:]]

    b11 = [row[:half] for row in b[:half]]
    b12 = [row[half:] for row in b[:half]]
    b21 = [row[:half] for row in b[half:]]
    b22 = [row[half:] for row in b[half:]]

    # 7 recursive multiplications (Horowitz & Sahni / CLRS notation)
    m1 = strassen_multiply(_mat_add(a11, a22), _mat_add(b11, b22))
    m2 = strassen_multiply(_mat_add(a21, a22), b11)
    m3 = strassen_multiply(a11, _mat_sub(b12, b22))
    m4 = strassen_multiply(a22, _mat_sub(b21, b11))
    m5 = strassen_multiply(_mat_add(a11, a12), b22)
    m6 = strassen_multiply(_mat_sub(a21, a11), _mat_add(b11, b12))
    m7 = strassen_multiply(_mat_sub(a12, a22), _mat_add(b21, b22))

    c11 = _mat_add(_mat_sub(_mat_add(m1, m4), m5), m7)
    c12 = _mat_add(m3, m5)
    c21 = _mat_add(m2, m4)
    c22 = _mat_add(_mat_sub(_mat_add(m1, m3), m2), m6)

    result: Matrix = []
    for i in range(half):
        result.append(c11[i] + c12[i])
    for i in range(half):
        result.append(c21[i] + c22[i])
    return result


# ---------------------------------------------------------------------------
# 5. Disjoint Set Union (Union by Rank + Path Compression)
# ---------------------------------------------------------------------------

class DisjointSet:
    """Disjoint Set Union supporting Union by Rank and Collapsing Find."""

    def __init__(self, n: int) -> None:
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x: int) -> int:
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])  # Path compression
        return self.parent[x]

    def union(self, x: int, y: int) -> bool:
        rx, ry = self.find(x), self.find(y)
        if rx == ry:
            return False
        if self.rank[rx] < self.rank[ry]:
            self.parent[rx] = ry
        elif self.rank[rx] > self.rank[ry]:
            self.parent[ry] = rx
        else:
            self.parent[ry] = rx
            self.rank[rx] += 1
        return True


def main() -> None:
    print("=== 1. Binary Search (Iterative & Recursive) ===")
    sorted_nums = [4, 9, 13, 21, 34, 42, 55, 68]
    assert binary_search_iterative(sorted_nums, 42) == 5
    assert binary_search_recursive(sorted_nums, 42) == 5
    assert binary_search_iterative(sorted_nums, 50) == -1
    print(f"Array={sorted_nums} -> index(42)=5, index(50)=-1")

    print("\n=== 2. Merge Sort & Quick Sort ===")
    sample = [38, 27, 43, 3, 9, 82, 10]
    ms = merge_sort(sample)
    qs = sample.copy()
    quick_sort_inplace(qs)
    assert ms == qs == sorted(sample)
    print(f"Input={sample} -> Sorted={ms}")

    print("\n=== 3. Divide-and-Conquer Min-Max ===")
    mn, mx, comps = min_max_dc([22, 13, -5, -8, 15, 60, 17, 31, 47])
    assert (mn, mx) == (-8, 60) and comps <= (3 * 9) // 2 - 2 + 2
    print(f"Min={mn}, Max={mx}, Comparisons={comps} (vs naive 2*(n-1)={2*(9-1)})")

    print("\n=== 4. Strassen's 4x4 Matrix Multiplication ===")
    mat_a = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 1, 2, 3], [4, 5, 6, 7]]
    mat_b = [[2, 0, 1, 3], [1, 2, 0, 4], [3, 1, 2, 0], [0, 4, 1, 2]]
    expected = mat_mul_standard(mat_a, mat_b)
    strassen = strassen_multiply(mat_a, mat_b)
    assert strassen == expected
    print(f"4x4 Strassen == Standard O(n^3): row0={strassen[0]}")

    print("\n=== 5. Disjoint Set Union (Union by Rank + Path Compression) ===")
    dsu = DisjointSet(7)
    for u, v in [(0, 1), (1, 2), (3, 4), (4, 5), (2, 5)]:
        dsu.union(u, v)
    assert dsu.find(0) == dsu.find(5)
    assert dsu.find(0) != dsu.find(6)
    print(f"find(0)==find(5)={dsu.find(0)}, parent_after_compression={dsu.parent}")


if __name__ == "__main__":
    main()
