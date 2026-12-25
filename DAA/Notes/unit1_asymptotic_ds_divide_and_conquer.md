# Design and Analysis of Algorithms: Unit 1 — Asymptotics, Data Structures & Divide and Conquer

Related links: [Unit 2 Notes (Greedy & DP)](./unit2_greedy_dynamic_programming.md) | [Unit 1–2 Revision Sheet](./unit1_unit2_revision_sheet.md) | [Full Unit 1–4 Summary](./unit1_to_4_full_revision_summary.md) | [Unit 1 Demo Program](../Programs/unit1_divide_and_conquer_demo.py)

---

## Syllabus Topics Covered

1. **Introduction & Performance Analysis:** [Algorithms & Step/Space Analysis](#1-algorithms-and-performance-analysis) · [Asymptotic Notations & Cases](#2-asymptotic-notation-and-case-analysis) · [Recurrences & Master Theorem](#3-recurrence-relations-and-master-theorem)
2. **Elementary Data Structures & Sets:** [Stacks, Queues, Trees & Graphs](#4-elementary-data-structures) · [Disjoint Set Union (Union-Find)](#5-sets-and-disjoint-set-union)
3. **Divide and Conquer:** [General Method](#6-divide-and-conquer-general-method) · [Binary Search](#7-binary-search) · [Merge Sort, Quick Sort & Other Sorts](#8-merge-sort-quick-sort-and-other-sorting-algorithms) · [Strassen's Matrix Multiplication](#9-strassens-matrix-multiplication)

---

# Part A: Introduction to Algorithms & Asymptotic Analysis

## 1. Algorithms and Performance Analysis

An **algorithm** is a finite, unambiguous step-by-step procedure that transforms legal inputs into desired outputs. Every algorithm must satisfy five classic properties (Horowitz & Sahni):
1. **Input:** Zero or more externally supplied quantities.
2. **Output:** At least one quantity is produced.
3. **Definiteness:** Each instruction is clear and unambiguous.
4. **Finiteness:** Terminates after a finite number of steps on all valid inputs.
5. **Effectiveness:** Every instruction is basic enough to be executed in finite time with pencil and paper.

### 1.1 Space Complexity
The **space complexity** $S(P)$ of a program $P$ is the total memory needed to run it to completion:
$$S(P) = c + S_P(\text{instance characteristics})$$
- **Fixed Part ($c$):** Independent of input size $n$ (instruction space, constants, fixed-size variables, pointers).
- **Variable Part ($S_P$):** Dynamically allocated structures and **recursion stack space** (e.g., Recursive Binary Search uses $O(\log n)$ stack frames, while Iterative Binary Search uses $O(1)$ space).

### 1.2 Time Complexity (A Priori vs. A Posteriori)
- **A Posteriori (Profiling):** Measuring actual wall-clock runtime on specific hardware (depends on CPU, compiler, OS load).
- **A Priori (Asymptotic / Frequency Count):** Counting **elementary operations** (step count) as a function of input size $n$, independent of machine hardware.

---

## 2. Asymptotic Notation and Case Analysis

Asymptotic notations describe the growth rate of $T(n)$ as $n \to \infty$ (ignoring constant factors and lower-order terms). Assume $f(n), g(n) \ge 0$ for large $n$.

| Notation | Formal Definition | Intuition | Usage |
| :--- | :--- | :--- | :--- |
| **Big-Oh ($O$)** | $\exists c > 0, n_0 \ge 1 : f(n) \le c \cdot g(n)\ \forall n \ge n_0$ | **Asymptotic Upper Bound** ($\le$) | Worst-case guarantee |
| **Omega ($\Omega$)** | $\exists c > 0, n_0 \ge 1 : f(n) \ge c \cdot g(n)\ \forall n \ge n_0$ | **Asymptotic Lower Bound** ($\ge$) | Best-case / problem lower bound |
| **Theta ($\Theta$)** | $\exists c_1, c_2 > 0, n_0 : c_1 g(n) \le f(n) \le c_2 g(n)\ \forall n \ge n_0$ | **Tight Asymptotic Bound** ($=$) | Exact growth order ($O \cap \Omega$) |
| **Little-oh ($o$)** | $\lim_{n \to \infty} \dfrac{f(n)}{g(n)} = 0$ | **Strict Upper Bound** ($<$) | Strictly slower growth ($n = o(n^2)$) |
| **Little-omega ($\omega$)** | $\lim_{n \to \infty} \dfrac{f(n)}{g(n)} = \infty$ | **Strict Lower Bound** ($>$) | Strictly faster growth ($n^2 = \omega(n)$) |

### Growth Rate Hierarchy (Slowest $\to$ Fastest)
$$O(1) \prec O(\log \log n) \prec O(\log n) \prec O(\sqrt{n}) \prec O(n) \prec O(n \log n) \prec O(n^2) \prec O(n^3) \prec O(2^n) \prec O(n!) \prec O(n^n)$$

> **Exam Key — Best, Average, and Worst-Case Behavior:**
> - **Worst-Case:** Maximum cost over all inputs of size $n$ (most important guarantee in DAA).
> - **Best-Case:** Minimum cost over all inputs of size $n$ (e.g., target at `mid` in Binary Search $\Theta(1)$; already-sorted array in Insertion Sort $\Theta(n)$).
> - **Average-Case:** Expected cost over a probability distribution of inputs (or randomized choices, e.g., Randomized Quick Sort $\Theta(n \log n)$).
> - **Amortized Complexity:** Average cost per operation over a *worst-case sequence* of operations (e.g., Disjoint Set Union, dynamic array doubling).

---

## 3. Recurrence Relations and Master Theorem

Divide-and-conquer algorithms produce recurrences solved by three main methods:
1. **Substitution Method:** Guess the closed form and prove by mathematical induction.
2. **Recursion Tree Method:** Expand the recurrence into levels, sum work per level, and sum across depth.
3. **Master Theorem:** Directly solves $T(n) = a\,T(n / b) + f(n)$ where $a \ge 1$, $b > 1$, and $n_{\text{crit}} = \log_b a$:

| Case | Condition comparing $f(n)$ vs. $n^{\log_b a}$ | Solution $T(n)$ | Classic Example |
| :---: | :--- | :--- | :--- |
| **Case 1** | $f(n) = O\!\left(n^{\log_b a - \varepsilon}\right)$ for some $\varepsilon > 0$ (leaves dominate) | $\Theta\!\left(n^{\log_b a}\right)$ | Strassen: $7T(n/2) + n^2 \implies \Theta(n^{\log_2 7})$ |
| **Case 2** | $f(n) = \Theta\!\left(n^{\log_b a} \log^k n\right)$ for $k \ge 0$ (balanced across levels) | $\Theta\!\left(n^{\log_b a} \log^{k+1} n\right)$ | Merge Sort: $2T(n/2) + n \implies \Theta(n \log n)$ |
| **Case 3** | $f(n) = \Omega\!\left(n^{\log_b a + \varepsilon}\right)$ **and** regularity $a f(n/b) \le c f(n)$ ($c < 1$) | $\Theta(f(n))$ | $T(n) = 2T(n/2) + n^2 \implies \Theta(n^2)$ |

> **Master Theorem Trap:** $T(n) = 2T(n/2) + n \log n$ falls in the Case 2 extended form ($k = 1 \implies \Theta(n \log^2 n)$), whereas $T(n) = 2T(n/2) + \dfrac{n}{\log n}$ lies in the **non-polynomial gap** between Case 1 and Case 2 and gives $\Theta(n \log \log n)$ via Recursion Tree!

---

# Part B: Elementary Data Structures & Disjoint Set Union

## 4. Elementary Data Structures

| Structure | Access / Discipline | Core Operations & Time | Primary Role in DAA |
| :--- | :--- | :--- | :--- |
| **Stack** | LIFO (`top`) | `push`, `pop`, `peek` — $O(1)$ | Recursion stack, DFS, Backtracking, LIFO B&B |
| **Queue / Priority Queue** | FIFO / Min-Max key | Queue: $O(1)$; Binary Heap: `push`/`pop` $O(\log n)$, `buildHeap` $O(n)$ | BFS, FIFO B&B, Prim/Dijkstra/LC B&B |
| **Tree / Binary Tree** | Hierarchical acyclic | Traversals (Pre/In/Post/Level): $O(n)$; BST ops: $O(h)$ | Decision trees, State-space trees, OBST, Heaps |
| **Graph $G = (V, E)$** | Adj. Matrix vs. Adj. List | Matrix: $O(V^2)$ space, $O(1)$ edge check; List: $O(V+E)$ space, $O(V+E)$ BFS/DFS | MST, Shortest Paths, TSP, Graph Coloring, Reductions |

---

## 5. Sets and Disjoint Set Union

A **Disjoint Set Union (DSU)** / **Union-Find** data structure maintains a partition of $\{1, 2, \dots, n\}$ into disjoint subsets under two operations:
- `Find(x)`: Return the canonical representative (root) of the set containing `x`.
- `Union(x, y)`: Merge the sets containing `x` and `y` if distinct.

### Representation & Two Key Optimizations
Represent each set as an **up-tree** stored in an array `parent[1..n]` (where root `r` has `parent[r] = r` or negative size/rank `-rank`).

1. **Weighted Union / Union by Rank:** Always attach the tree with **smaller rank (height upper bound) or fewer nodes** beneath the larger root.
   - Guarantees maximum tree height $\le \lfloor \log_2 n \rfloor \implies$ `Find` takes $O(\log n)$ worst-case even without path compression.
2. **Collapsing Find / Path Compression:** During `Find(x)`, point every visited node along the path from `x` to the root directly to the root `r`.

```text
Before Find(5): 0 <- 1 <- 3 <- 5
After  Find(5): 0 <- {1, 3, 5}   (flattened directly under root 0!)
```

- **Combined Complexity (Tarjan, 1975):** Over $m$ `Find`/`Union` operations on $n$ elements, total time is $O(m \cdot \alpha(n))$ where $\alpha(n)$ is the **inverse Ackermann function** ($\alpha(n) \le 4$ for all practical $n \le 2^{65536}$), i.e., **effectively $O(1)$ amortized per operation**!
- **Applications in DAA:** Kruskal's MST (`Unit 2`), Fast Job Sequencing with Deadlines (`Unit 2`), Connected Components.

---

# Part C: Divide and Conquer

## 6. Divide and Conquer: General Method

Divide and Conquer solves problem $P$ of size $n$ in three stages:
1. **Divide:** Partition $P$ into $a$ smaller subproblems of the same type (typically size $n / b$).
2. **Conquer:** Solve subproblems recursively; solve directly once size $\le$ base threshold.
3. **Combine:** Merge subproblem solutions into the solution for $P$.

```text
Algorithm DAndC(P):
if Small(P) then return S(P)
else
    Divide P into smaller instances P_1, P_2, ..., P_k  (k >= 1)
    Apply DAndC to each P_i -> y_i
    return Combine(y_1, y_2, ..., y_k)
```

---

## 7. Binary Search

Searches a **sorted** array $A[0..n-1]$ for `key` by comparing `key` against `A[mid]` and discarding half the interval at each step.
- **Recurrence:** $T(n) = T(n/2) + \Theta(1)$ (Master Case 2 with $a=1, b=2, k=0$).
- **Time Complexity:** Best $\Theta(1)$, Average $\Theta(\log n)$, Worst $\Theta(\log n)$.
- **Space Complexity:** Iterative $\Theta(1)$; Recursive $\Theta(\log n)$ stack frames.
- **Comparison-Tree Lower Bound:** Any comparison-based search in $n$ distinct items needs at least $\lceil \log_2(n+1) \rceil$ comparisons in the worst case — Binary Search is **asymptotically optimal**.

---

## 8. Merge Sort, Quick Sort, and Other Sorting Algorithms

### 8.1 Merge Sort
Splits $A[l..r]$ at `mid`, recursively sorts `A[l..mid]` and `A[mid+1..r]`, and **merges** two sorted halves in $\Theta(n)$ time.
- **Recurrence:** $T(n) = 2T(n/2) + \Theta(n) \implies \mathbf{\Theta(n \log n)}$ in **best, average, and worst** cases.
- **Properties:** **Stable**, **not in-place** ($\Theta(n)$ auxiliary array), ideal for **external sorting** and linked lists.

### 8.2 Quick Sort
Selects a **pivot**, **partitions** the array so elements $\le \text{pivot}$ sit left and $> \text{pivot}$ sit right (Lomuto or Hoare partition in $\Theta(n)$), and recursively sorts the two subarrays.
- **Best / Balanced Case:** Pivot splits array evenly $\implies T(n) = 2T(n/2) + \Theta(n) = \mathbf{\Theta(n \log n)}$.
- **Worst Case:** Already sorted / reverse-sorted input with deterministic end pivot ($0$ vs $n-1$ split) $\implies T(n) = T(n-1) + \Theta(n) = \mathbf{\Theta(n^2)}$.
- **Average / Randomized Case:** $\Theta(n \log n)$ expected time (for any constant-ratio split like $9:1$, $T(n) = T(9n/10) + T(n/10) + \Theta(n) = \Theta(n \log n)$!).
- **Space:** $O(\log n)$ average stack ($O(n)$ worst-case stack without tail-call optimization on the smaller partition). **In-place**, **not stable**.

### 8.3 Sorting & Other Divide-and-Conquer Algorithms Comparison

| Algorithm | Paradigm | Best | Average | Worst | Extra Space | Stable? |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **Merge Sort** | Divide & Conquer | $\Theta(n \log n)$ | $\Theta(n \log n)$ | $\Theta(n \log n)$ | $O(n)$ | **Yes** |
| **Quick Sort** | Divide & Conquer | $\Theta(n \log n)$ | $\Theta(n \log n)$ | $\Theta(n^2)$ | $O(\log n)$ avg | No |
| **Heap Sort** | Selection / Binary Heap | $\Theta(n \log n)$ | $\Theta(n \log n)$ | $\Theta(n \log n)$ | **$O(1)$** | No |
| **Insertion Sort** | Incremental | $\Theta(n)$ | $\Theta(n^2)$ | $\Theta(n^2)$ | $O(1)$ | **Yes** |
| **Selection Sort** | Incremental | $\Theta(n^2)$ | $\Theta(n^2)$ | $\Theta(n^2)$ | $O(1)$ | No |
| **Counting / Radix Sort** | Non-Comparison | $\Theta(n + k)$ / $\Theta(d(n+k))$ | $\Theta(n+k)$ | $\Theta(n+k)$ | $O(n+k)$ | **Yes** |

### 8.4 Other Divide-and-Conquer Algorithms
1. **Min-Max Problem (`MaxMin`):** Splits array in half, recursively finds `(min1, max1)` and `(min2, max2)`, merges with $2$ comparisons.
   - Recurrence $T(n) = 2T(n/2) + 2$, $T(2) = 1$, $T(1) = 0 \implies \lceil 3n/2 \rceil - 2$ comparisons (saves $25\%$ over naive $2(n-1)$!).
2. **Order Statistics (Selection of $k$-th Smallest):**
   - **Randomized QuickSelect:** $T(n) = T(n/2) + \Theta(n) \implies \Theta(n)$ expected time, $\Theta(n^2)$ worst-case.
   - **Median-of-Medians (BFPRT):** Divides into groups of $5$ $\implies T(n) \le T(\lceil n/5 \rceil) + T(7n/10 + 6) + \Theta(n) = \mathbf{\Theta(n)}$ deterministic worst-case!
3. **Counting Inversions:** Modified Merge Sort counts pairs $(i < j, A[i] > A[j])$ in $\Theta(n \log n)$.
4. **Karatsuba Integer Multiplication:** Multiplies two $n$-digit numbers using **3** recursive half-size multiplications instead of $4$: $T(n) = 3T(n/2) + \Theta(n) \implies \Theta(n^{\log_2 3}) \approx \Theta(n^{1.585})$.

---

## 9. Strassen's Matrix Multiplication

### Why Standard D&C Matrix Multiplication Fails to Improve on $O(n^3)$
Partitioning two $n \times n$ matrices ($n = 2^k$) into four $(n/2) \times (n/2)$ quadrants gives:
$$C_{11} = A_{11}B_{11} + A_{12}B_{21}, \quad C_{12} = A_{11}B_{12} + A_{12}B_{22}, \quad C_{21} = A_{21}B_{11} + A_{22}B_{21}, \quad C_{22} = A_{21}B_{12} + A_{22}B_{22}$$
This requires **8** recursive matrix multiplications + $4$ additions:
$$T(n) = 8T(n/2) + \Theta(n^2) \implies \Theta(n^{\log_2 8}) = \Theta(n^3)$$

### Strassen's 7-Multiplication Algebraic Identity (1969)
Volker Strassen reduced the 8 multiplications to **7** recursive products ($M_1 \dots M_7$) at the expense of $18$ matrix additions/subtractions:

| Term | Formula | Term | Formula |
| :---: | :--- | :---: | :--- |
| $M_1$ | $(A_{11} + A_{22})(B_{11} + B_{22})$ | $M_5$ | $(A_{11} + A_{12}) B_{22}$ |
| $M_2$ | $(A_{21} + A_{22}) B_{11}$ | $M_6$ | $(A_{21} - A_{11})(B_{11} + B_{12})$ |
| $M_3$ | $A_{11}(B_{12} - B_{22})$ | $M_7$ | $(A_{12} - A_{22})(B_{21} + B_{22})$ |
| $M_4$ | $A_{22}(B_{21} - B_{11})$ | | |

Recombine into $C$:
$$C_{11} = M_1 + M_4 - M_5 + M_7, \qquad C_{12} = M_3 + M_5$$
$$C_{21} = M_2 + M_4, \qquad C_{22} = M_1 - M_2 + M_3 + M_6$$

### Complexity Analysis
$$T(n) = 7T(n/2) + \Theta(n^2)$$
By Master Theorem Case 1 ($a = 7, b = 2$, $n^{\log_2 7} \approx n^{2.8074} \gg n^2$):
$$T(n) = \mathbf{\Theta(n^{\log_2 7}) \approx \Theta(n^{2.807})}$$
- **Practical Note:** Because Strassen has a larger constant factor ($18$ additions/subtractions per level) and extra recursive matrix allocations, implementations switch to standard $O(n^3)$ multiplication below a crossover threshold (e.g., $n \le 64$). Non-power-of-2 matrices are padded with zero rows/columns up to the next power of $2$.
