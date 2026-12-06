# Design and Analysis of Algorithms: Unit 3 — Backtracking & Branch and Bound

Related links: [Unit 4 Notes (NP-Hard & NP-Complete)](./unit4_np_hard_np_complete.md) | [Backtracking Demo Program](../Programs/unit3_backtracking_demo.py) | [Branch & Bound Demo Program](../Programs/unit3_branch_and_bound_demo.py)

---

## Syllabus Topics Covered

1. **Backtracking:** [General Method](#1-backtracking-general-method) · [The 8-Queens Problem](#2-the-8-queens-problem) · [Sum of Subsets](#3-sum-of-subsets-problem) · [Graph Colouring](#4-graph-colouring-m-colorability) · [Hamiltonian Cycles](#5-hamiltonian-cycles)
2. **Branch and Bound:** [The Method (FIFO, LIFO, LC)](#6-branch-and-bound-the-method) · [0/1 Knapsack Problem](#7-01-knapsack-problem-using-branch-and-bound) · [Traveling Salesperson Problem (TSP)](#8-traveling-salesperson-problem-tsp) · [Efficiency Considerations](#9-efficiency-considerations)

---

# Part A: Backtracking

## 1. Backtracking: General Method

**Backtracking** is a systematic, depth-first state-space search strategy used to solve constraint satisfaction and combinatorial problems where the solution can be expressed as an $n$-tuple:

$$X = (x_1, x_2, \dots, x_n)$$

where each $x_i$ is chosen from some finite domain $S_i$. Instead of generating all $|S_1| \times |S_2| \times \dots \times |S_n|$ candidates first and filtering them, backtracking builds the tuple **one component at a time** and **prunes** partial tuples $(x_1, \dots, x_k)$ as soon as a bounding function detects they cannot lead to a valid (or optimal) solution.

### Key Terminology
- **Explicit Constraints:** Rules that restrict each $x_i$ to values from a given set $S_i$ (e.g., $x_i \in \{0, 1\}$ for 0/1 Knapsack or $x_i \in \{1, \dots, 8\}$ for 8-Queens). Explicit constraints define the **solution space**.
- **Implicit Constraints:** Rules that determine which tuples in the solution space actually satisfy the criterion function (e.g., no two queens attack each other, or $\sum w_i x_i = m$).
- **State-Space Tree:** A tree representation of the solution space where:
  - **Root** = empty tuple `()`.
  - **Edges at level $k$** = choices for $x_k$.
  - **Problem State** = each node in the tree.
  - **Solution State** = node whose root-to-node path satisfies explicit constraints (tuple of length $n$ or variable length).
  - **Answer State** = solution state that also satisfies all implicit constraints.
- **Node Classification during Search:**
  - **Live Node:** A generated node whose children have not all been generated yet.
  - **E-Node (Expansion Node):** The live node currently being expanded.
  - **Dead Node:** A generated node that is either not to be expanded further (killed by a **bounding function**) or already has all its children generated.

```mermaid
flowchart TD
    R["Root () — E-node"] --> A["(x1 = 1) Live"]
    R --> B["(x1 = 2) Pruned by Bounding Function (Dead)"]
    A --> C["(x1=1, x2=1) Answer State"]
    A --> D["(x1=1, x2=2) Dead (No valid extension)"]
```

### Fixed-Tuple vs. Variable-Tuple Formulation
1. **Fixed-Tuple Formulation:** Solution vector always has fixed length $n$, e.g., $X = (x_1, \dots, x_n)$ where $x_i \in \{0, 1\}$ (Sum of Subsets fixed formulation) or $x_i \in \{1, \dots, n\}$ (8-Queens).
2. **Variable-Tuple Formulation:** Solution vector has variable length $(x_1, \dots, x_k)$ storing the **indices** of chosen items (e.g., $x_1 < x_2 < \dots < x_k$ in Subset Sum).

### General Backtracking Algorithm (Recursive & Iterative)

Let $T(x_1, \dots, x_{k-1})$ be the set of possible values for $x_k$ satisfying explicit constraints, and $B_k(x_1, \dots, x_k)$ be the **bounding function** (returns `true` if the partial vector can still lead to an answer).

```text
Algorithm Backtrack(k):
// Enters with x[1..k-1] already assigned
for each x[k] in T(x[1], ..., x[k-1]) do
    if B_k(x[1], ..., x[k]) = true then
        if (x[1], ..., x[k]) is a path to an answer node then
            write(x[1..k])
        if k < n then
            Backtrack(k + 1)
```

Iterative equivalent (`IBacktrack(n)`):

```text
Algorithm IBacktrack(n):
k <- 1
while k != 0 do
    if there remains an untried x[k] in T(x[1..k-1]) such that B_k(x[1..k]) is true then
        if (x[1..k]) is an answer node then write(x[1..k])
        k <- k + 1       // Advance deeper (DFS)
    else
        k <- k - 1       // Backtrack to previous level
```

### Efficiency Factors in Backtracking
1. **Tight Bounding Functions:** Stronger $B_k$ kills non-promising branches closer to the root.
2. **Variable Ordering (Minimum Remaining Values / Smallest $T$ First):** Branching on the most constrained variable early reduces the upper-level branching factor.
3. **Tree Size Estimation (Knuth's Random Sampling):** Estimate total nodes in an irregular state-space tree by tracing random root-to-leaf paths and computing $m_1 + m_1 m_2 + m_1 m_2 m_3 + \dots$ where $m_i$ is the valid branching factor at level $i$.

---

## 2. The 8-Queens Problem

### Problem Statement
Place $n = 8$ queens on an $8 \times 8$ chessboard so that **no two queens attack each other** — i.e., no two queens share the same **row**, **column**, or **diagonal**.

### Formulation
- Because each row must contain exactly one queen, represent a solution as an 8-tuple:
  $$X = (x_1, x_2, \dots, x_8), \quad x_i \in \{1, 2, \dots, 8\}$$
  where $x_i$ is the **column number** of the queen placed in **row $i$**.
- **Explicit constraints:** $S_i = \{1, 2, \dots, 8\}$ ($8^8 = 16,777,216$ tuples).
- **Implicit constraints:**
  1. **Different columns:** $x_i \neq x_j$ for all $i \neq j$ (reduces space to $8! = 40,320$ permutations).
  2. **Different diagonals:** Two queens at $(i, x_i)$ and $(j, x_j)$ share a diagonal iff the slope is $\pm 1$:
     $$|i - j| = |x_i - x_j|$$
     Hence we require $|i - j| \neq |x_i - x_j|$ for all $i \neq j$.

### Algorithm (`Place` and `NQueens`)

```text
Algorithm Place(k, i):
// Returns true if a queen can be placed in row k, column i
for j <- 1 to k - 1 do
    if (x[j] = i)                    // Same column
       or (abs(x[j] - i) = abs(j - k)) // Same major or minor diagonal
    then
        return false
return true

Algorithm NQueens(k, n):
for i <- 1 to n do
    if Place(k, i) then
        x[k] <- i
        if k = n then
            write(x[1..n])
        else
            NQueens(k + 1, n)
```

### Worked Example: 4-Queens State-Space Tree (Solution `x = [2, 4, 1, 3]`)

```text
Level 0:                  root
                /       |       |       \
Level 1:     x1=1     x1=2     x1=3     x1=4
             / |       |  \
Level 2:   3   4      x2=4  (1,2,3 killed: col/diag)
           |   |       |
Level 3:   2   X     x3=1   (2,3,4 killed)
           |           |
Level 4:   X         x4=3  --> SOLUTION (2, 4, 1, 3)!
```
Tracing `x1 = 1` first fails (`[1, 3, ...]` dead at row 4; `[1, 4, 2, ...]` dead at row 4), so the algorithm backtracks to `x1 = 2`, finds `(2, 4, 1, 3)`, and continues to find the second solution `(3, 1, 4, 2)`.

- **For 8-Queens:** There are **92 total solutions** (and **12 fundamental solutions** up to rotations and reflections). One classic solution is `(1, 5, 8, 6, 3, 7, 2, 4)`.
- **Complexity:**
  - **Time:** $O(n!)$ worst-case upper bound (number of permutations checked with diagonal pruning is far smaller in practice, e.g., for $n=8$ only ~2,056 nodes visited out of $8^8$).
  - **Space:** $O(n)$ for the array `x[1..n]` and recursion stack (or $O(n)$ with bitmasks/boolean arrays for `col`, `diag1`, `diag2` making `Place` $O(1)$).

---

## 3. Sum of Subsets Problem

### Problem Statement
Given $n$ distinct positive integers (weights) $W = \{w_1, w_2, \dots, w_n\}$ and a target sum $m$, find **all subsets** of $W$ whose elements sum to $m$.

### Fixed-Tuple Formulation & Bounding Functions
Assume weights are sorted in **non-decreasing order**: $w_1 \le w_2 \le \dots \le w_n$.
Let $x_i \in \{0, 1\}$ denote whether $w_i$ is excluded ($0$) or included ($1$).

At level $k$, let:
- $s = \sum_{j=1}^{k-1} w_j x_j$ (sum of weights chosen so far)
- $r = \sum_{j=k}^{n} w_j$ (sum of remaining weights)

**Two Bounding Conditions** kill non-promising nodes immediately:
1. **Exceeds target (upper bound):** Adding $w_k$ overshoots $m$ (and since weights are sorted, adding any later $w_j \ge w_k$ would also overshoot $m$):
   $$s + w_k > m \implies \text{prune both left } (x_k = 1) \text{ and right } (x_k = 0) \text{ if } s < m$$
2. **Insufficient remaining weight (lower bound):** Even if all remaining weights from $k+1$ to $n$ are included, we cannot reach $m$:
   $$s + r - w_k < m \implies \text{prune right branch } (x_k = 0)$$

### Algorithm (`SumOfSub`)

```text
Algorithm SumOfSub(s, k, r):
// Initial call: SumOfSub(0, 1, sum(w[1..n])) where w[1] <= m and sum(w) >= m
x[k] <- 1                    // Generate left child (include w[k])
if s + w[k] = m then
    write(x[1..k])           // Subset found! (Remaining x[k+1..n] are 0)
else if s + w[k] + w[k+1] <= m then
    SumOfSub(s + w[k], k + 1, r - w[k])

// Generate right child (exclude w[k]) only if remaining sum can still reach m
if (s + r - w[k] >= m) and (s + w[k+1] <= m) then
    x[k] <- 0
    SumOfSub(s, k + 1, r - w[k])
```

### Worked Example
Given $W = \{5, 10, 12, 13, 15, 18\}$, $n = 6$, $m = 30$. Total sum $r = 73$.

```text
                   (s=0, k=1, r=73)
                  /                \
        x1=1 (5, 2, 68)           x1=0 (0, 2, 68)
         /          \               /          \
   x2=1 (15,3,58)  x2=0 (5,3,58)  x2=1 (10,3,58) ...
    /      \           |            /       \
 x3=1(27) x3=0(15)   x3=1(17)   x3=1(22)   x3=0(10)
  |        |           |          |          |
 (X)     x4=1(28)   x4=1(30)*   (22+13>30) x4=1(23)->X
           |                      x4=0(22)
         x5=0->x6=1               x5=0->...
           |
        [1,1,0,0,1,0]? No: 5+10+15=30*!
```
**Valid Subsets Found:**
1. $\{5, 10, 15\} \rightarrow X = (1, 1, 0, 0, 1, 0)$
2. $\{5, 12, 13\} \rightarrow X = (1, 0, 1, 1, 0, 0)$
3. $\{12, 18\} \rightarrow X = (0, 0, 1, 0, 0, 1)$

- **Complexity:** Worst-case time **$O(2^n)$** (exponential, since Subset Sum is NP-Complete), space **$O(n)$** for recursion stack and `x[]`.

---

## 4. Graph Colouring ($m$-Colorability)

### Problem Statement
Given an undirected graph $G = (V, E)$ with $n = |V|$ vertices and $m$ colors $\{1, 2, \dots, m\}$, assign a color $x_k \in \{1, \dots, m\}$ to each vertex $k$ such that **no two adjacent vertices share the same color**:
$$\forall (u, v) \in E, \quad x_u \neq x_v$$

- **Chromatic Number ($\chi(G)$):** The **minimum** number of colors $m$ required to properly color $G$.
  - Tree / Bipartite graph (with $|E| \ge 1$): $\chi(G) = 2$
  - Odd cycle $C_{2k+1}$: $\chi(G) = 3$
  - Complete graph $K_n$: $\chi(G) = n$
  - Any planar graph: $\chi(G) \le 4$ (Four-Color Theorem)

### Algorithm (`mColoring` and `NextValue`)

```text
Algorithm NextValue(k):
// Finds the next valid color in 1..m for vertex k given x[1..k-1]
repeat
    x[k] <- (x[k] + 1) mod (m + 1)    // Try next color; wraps to 0 when exhausted
    if x[k] = 0 then return
    for j <- 1 to n do
        if (G[k][j] != 0) and (x[k] = x[j]) then
            break                      // Conflict with adjacent vertex j
    if j = n + 1 then return           // Valid color found!
until false

Algorithm mColoring(k):
repeat
    NextValue(k)
    if x[k] = 0 then return            // No valid color left; backtrack
    if k = n then
        write(x[1..n])                 // Complete valid coloring
    else
        mColoring(k + 1)
until false
```

### Worked Example
Consider a 4-vertex graph with edges: `(1,2), (2,3), (3,4), (4,1), (1,3)` and $m = 3$ colors (`1=R, 2=G, 3=B`):
1. `x[1] = 1` (R)
2. `x[2] = 2` (G — cannot be 1 since `(1,2)` exists)
3. `x[3] = 3` (B — cannot be 1 or 2 since `(1,3)` and `(2,3)` exist)
4. `x[4] = 2` (G — cannot be 1 or 3 since `(4,1)` and `(3,4)` exist)
- Solution: `(1, 2, 3, 2)`. Since vertices `{1, 2, 3}` form a triangle ($K_3$), $\chi(G) = 3$.

- **Complexity:**
  - The state-space tree has $1 + m + m^2 + \dots + m^n$ internal/leaf nodes.
  - Each `NextValue(k)` checks up to $n$ neighbors $\implies$ Total worst-case time **$O(n \cdot m^n)$**.
  - Space: **$O(n)$** (plus $O(n^2)$ for adjacency matrix).

---

## 5. Hamiltonian Cycles

### Problem Statement
Given a connected graph $G = (V, E)$ with $n$ vertices, a **Hamiltonian Cycle** is a closed simple path that visits **every vertex exactly once** and returns to the starting vertex:
$$(x_1, x_2, \dots, x_n, x_1), \quad x_1 = 1$$

> **Hamiltonian Cycle vs. Eulerian Circuit:**
> - **Eulerian Circuit:** Visits every **edge** exactly once (solvable in $O(V + E)$ linear time; exists iff graph is connected and every vertex has even degree).
> - **Hamiltonian Cycle:** Visits every **vertex** exactly once (**NP-Complete**; no known polynomial-time necessary & sufficient condition).

### Formulation & Constraints
Fix $x_1 = 1$ (since any cycle can start at vertex 1, eliminating $n$ rotational duplicates). For each position $k \in \{2, \dots, n\}$, choose $x_k \in \{2, \dots, n\}$ satisfying:
1. **Edge exists from predecessor:** $(x_{k-1}, x_k) \in E$ (i.e., `G[x[k-1]][x[k]] != 0`).
2. **Vertex not visited yet:** $x_k \neq x_j$ for all $1 \le j < k$.
3. **Closure at the end:** When $k = n$, edge $(x_n, x_1)$ must also exist in $E$ (`G[x[n]][1] != 0`).

### Algorithm (`Hamiltonian` and `NextValue`)

```text
Algorithm NextValue(k):
repeat
    x[k] <- (x[k] + 1) mod (n + 1)
    if x[k] = 0 then return
    if G[x[k-1]][x[k]] != 0 then       // Edge exists
        for j <- 1 to k - 1 do
            if x[j] = x[k] then break  // Already visited
        if j = k then                  // Distinct vertex
            if (k < n) or ((k = n) and G[x[n]][x[1]] != 0) then
                return
until false

Algorithm Hamiltonian(k):
repeat
    NextValue(k)
    if x[k] = 0 then return
    if k = n then
        write(x[1..n], x[1])
    else
        Hamiltonian(k + 1)
until false
```

### Worked Example
Graph with 5 vertices (`1..5`) and edges: `(1,2), (1,3), (1,5), (2,3), (2,4), (2,5), (3,4), (4,5)`:
- Start `x[1] = 1` -> `x[2] = 2` -> `x[3] = 3` -> `x[4] = 4` -> `x[5] = 5`.
- Check closure: `(5, 1)` exists! Valid cycle: **`1 -> 2 -> 3 -> 4 -> 5 -> 1`**.
- Another path `1 -> 2 -> 4 -> 3 -> ...`: at `k=5`, neighbor `5` is not adjacent to `3`, so `NextValue(5)` returns `0` and **backtracks** to `k=4`.

- **Complexity:** Worst-case time **$O(n!)$** (actually $O((n-1)!)$ with $x_1 = 1$ fixed), space **$O(n)$**.

---

# Part B: Branch and Bound

## 6. Branch and Bound: The Method

**Branch and Bound (B&B)** is a general state-space search method primarily used for **combinatorial optimization problems** (minimization or maximization). Like backtracking, it constructs a state-space tree and uses bounding functions to prune dead branches. **Unlike backtracking**, B&B is **not restricted to DFS** — it expands all children of an E-node (branching) and uses a **cost bound** at every node to decide which live node to explore next and which subtrees can never beat the best solution found so far.

### Three Search Strategies in Branch and Bound

| Strategy | Live-Node Data Structure | Selection Rule for Next E-Node | Characteristics |
| :--- | :--- | :--- | :--- |
| **FIFO B&B** | Queue (First-In, First-Out) | Oldest live node (level-order / BFS) | Explores level by level; can hold many nodes in memory |
| **LIFO B&B** | Stack (Last-In, First-Out) | Most recently generated live node (DFS-like) | Lower memory footprint; finds a first feasible solution quickly |
| **Least-Cost (LC) B&B** | Min-Heap / Priority Queue | Live node with **minimum estimated cost $\hat{c}(x)$** | Intelligently steers directly toward optimal answer; minimizes total nodes expanded |

### Least-Cost (LC) Search Mechanics
For a minimization problem, every node $x$ in the state-space tree has:
- **$c(x)$:** True minimum cost of any answer node in the subtree rooted at $x$ (unknown until solved).
- **$\hat{c}(x)$ (Lower Bound / Ranking Function):** An easily computable **optimistic estimate** such that $\hat{c}(x) \le c(x)$:
  $$\hat{c}(x) = f(h(x)) + \hat{g}(x)$$
  where $f(h(x))$ is the cost incurred from root to $x$, and $\hat{g}(x)$ is an optimistic lower-bound estimate of remaining cost from $x$ to an answer node.
- **Upper Bound (`upper` / `best_cost`):** Cost of the best feasible solution found so far (initially $\infty$).
- **Pruning Rule:** Whenever a live node $x$ satisfies $\hat{c}(x) \ge \text{upper}$ (or $> \text{upper}$ if all solutions desired), **$x$ is killed** because no descendant of $x$ can beat `upper`.

### Backtracking vs. Branch and Bound

| Feature | Backtracking | Branch and Bound |
| :--- | :--- | :--- |
| **Primary Goal** | Find **all** (or any) feasible solutions (decision/constraint problems) | Find the **optimal** (minimum/maximum) solution |
| **Traversal Order** | Strictly **DFS** (LIFO via recursion/stack) | **BFS (FIFO)**, **DFS (LIFO)**, or **Best-First (LC)** |
| **Node Expansion** | Generates one child at a time and immediately descends | Expands **all** children of the current E-node before choosing the next E-node |
| **Bounding Function** | Checks feasibility / constraint satisfaction | Computes **numeric lower/upper bounds** to prune suboptimal subtrees |
| **Space Complexity** | $O(\text{depth}) = O(n)$ | Up to $O(b^d)$ in worst case (stores live nodes in queue/heap) |

---

## 7. 0/1 Knapsack Problem using Branch and Bound

### Problem Statement & Minimization Conversion
Given $n$ items with profits $p_1, \dots, p_n$ and weights $w_1, \dots, w_n$, and capacity $M$, maximize $\sum_{i=1}^n p_i x_i$ subject to $\sum_{i=1}^n w_i x_i \le M$ and $x_i \in \{0, 1\}$.

To fit the standard **minimization** LC B&B framework, **negate the objective**:
$$\text{Minimize } -\sum_{i=1}^n p_i x_i$$

Sort items in **non-increasing order of profit-to-weight ratio**:
$$\frac{p_1}{w_1} \ge \frac{p_2}{w_2} \ge \dots \ge \frac{p_n}{w_n}$$

### Upper Bound ($u$) and Lower-Bound Cost ($\hat{c}$) at Node $x$ (at level $k$)
Let `curr_weight` and `curr_profit` be the weight and profit accumulated along the path from root to $x$:
1. **Infeasibility Check:** If `curr_weight > M`, set $\hat{c}(x) = u(x) = +\infty$ (kill node immediately).
2. **Upper Bound $u(x)$ (Integer Greedy — valid feasible upper bound on negated profit):**
   Pack remaining items $i = k \dots n$ greedily **without fractions** (0/1). Then $u(x) = -\text{integer\_profit}$. Since it represents an actual feasible 0/1 solution, `upper = min(upper, u(x))`.
3. **Lower Bound $\hat{c}(x)$ (Fractional Relaxation — optimistic bound):**
   Pack remaining items greedily **allowing a fraction** of the first item that overflows $M$. Since fractional packing can never be worse than 0/1 packing:
   $$\hat{c}(x) = -\text{fractional\_profit} \le u(x)$$

### Complete Worked Example (LC Branch & Bound)
Let $n = 4$, $M = 15$, already sorted by $p_i / w_i$:
- Item 1: $p_1 = 10, w_1 = 2$ ($p/w = 5.0$)
- Item 2: $p_2 = 10, w_2 = 4$ ($p/w = 2.5$)
- Item 3: $p_3 = 12, w_3 = 6$ ($p/w = 2.0$)
- Item 4: $p_4 = 18, w_4 = 9$ ($p/w = 2.0$)

#### Step-by-Step Execution
1. **Node 1 (Root, nothing decided):**
   - `curr_w = 0, curr_p = 0`.
   - Integer greedy: items 1+2+3 = weight $2+4+6=12 \le 15$, profit $10+10+12=32 \implies u(1) = -32$.
   - Fractional greedy: add $3/9$ of item 4 ($18 \times \frac{3}{9} = 6$) $\implies \hat{c}(1) = -(32 + 6) = -38$.
   - Global `upper = -32`. Expand Node 1.

2. **Children of Node 1 (Decision on Item 1: $w_1=2, p_1=10$):**
   - **Node 2 ($x_1 = 1$):** `w=2, p=10`. Same greedy items 2+3 (+3/9 of 4) $\implies u(2) = -32, \hat{c}(2) = -38$.
   - **Node 3 ($x_1 = 0$):** `w=0, p=0`. Greedy from item 2: items 2+3 ($w=10, p=22$) + $5/9$ of item 4 ($10$) $\implies u(3) = -22, \hat{c}(3) = -32$.
   - Compare live nodes: $\hat{c}(3) = -32 \ge \text{upper} (-32)$, so **Node 3 is killed**! Expand Node 2 ($\hat{c} = -38$).

3. **Children of Node 2 (Decision on Item 2: $w_2=4, p_2=10$):**
   - **Node 4 ($x_2 = 1$):** `w=6, p=20`. Add item 3 (`w=12, p=32`) + $3/9$ of item 4 $\implies u(4) = -32, \hat{c}(4) = -38$.
   - **Node 5 ($x_2 = 0$):** `w=2, p=10`. Add item 3 (`w=8, p=22`) + $7/9$ of item 4 ($14$) $\implies u(5) = -22, \hat{c}(5) = -36$.
   - Expand Node 4 ($\hat{c} = -38$, lowest).

4. **Children of Node 4 (Decision on Item 3: $w_3=6, p_3=12$):**
   - **Node 6 ($x_3 = 1$):** `w=12, p=32`. Item 4 (`w=9`) doesn't fit ($12+9=21>15$), $3/9$ fits $\implies u(6) = -32, \hat{c}(6) = -38$.
   - **Node 7 ($x_3 = 0$):** `w=6, p=20`. Item 4 (`w=9`) **fits completely** ($6+9=15$)! $\implies u(7) = -38, \hat{c}(7) = -38$.
   - **Update global `upper = min(-32, -38) = -38`!**
   - Now check live nodes: Node 5 has $\hat{c}(5) = -36 > -38$ (**killed!**). Node 6 and Node 7 both have $\hat{c} = -38$.

5. **Expand Node 6 ($x_4$ decision):**
   - $x_4 = 1$: `w = 21 > 15` (infeasible, killed).
   - $x_4 = 0$: leaf with `w = 12, p = 32` ($\hat{c} = -32 > -38$, suboptimal).
6. **Expand Node 7 ($x_4$ decision):**
   - $x_4 = 1$: leaf **`(1, 1, 0, 1)`** with `w = 2 + 4 + 9 = 15`, **profit = `10 + 10 + 18 = 38`**!

**Optimal Solution:** $X = (1, 1, 0, 1)$, Maximum Profit = **$38$**, Weight = $15$.

---

## 8. Traveling Salesperson Problem (TSP)

### Problem Statement
Given a directed weighted graph $G = (V, E)$ with $n$ cities and cost matrix $C[i][j]$ ($C[i][i] = \infty$), find a **minimum-cost tour** that visits every city **exactly once** and returns to the starting city (city 1).

### LC Branch & Bound via Reduced Cost Matrix
A matrix is **reduced** if every row and every column has at least one `0` (or all entries in that row/column are $\infty$).
- Subtracting a constant $r_i$ from row $i$ reduces every tour passing through city $i$ by exactly $r_i$.
- Subtracting a constant $c_j$ from column $j$ reduces every tour entering city $j$ by exactly $c_j$.
- Therefore, the **total reduction cost** at the root gives an exact, valid **lower bound** on every possible tour!

#### Transition Rule when Traveling from City $i$ to City $j$ (Edge $(i, j)$)
Given parent node $R$ with reduced matrix $A$ and lower bound $\hat{c}(R)$:
1. Copy $A$ to child matrix $B$.
2. Set **entire row $i$** in $B$ to $\infty$ (cannot leave city $i$ again).
3. Set **entire column $j$** in $B$ to $\infty$ (cannot enter city $j$ again).
4. Set **$B[j][1] = \infty$** (for non-last edge) — prevents premature **subtours** back to start city 1 before visiting all $n$ cities.
5. **Reduce** $B$ (subtract row minimums then column minimums) to get reduction sum $r$.
6. Child lower bound:
   $$\hat{c}(S) = \hat{c}(R) + A[i][j] + r$$

### Complete Worked Example (4 Cities)

Cost matrix $C$:

$$C = \begin{pmatrix}
\infty & 10 & 15 & 20 \\
5 & \infty & 9 & 10 \\
6 & 13 & \infty & 12 \\
8 & 8 & 9 & \infty
\end{pmatrix}$$

#### Step 1: Root Reduction (Node 1, at City 1)
- Row minimums: Row 1 = `10`, Row 2 = `5`, Row 3 = `6`, Row 4 = `8` (sum = $10 + 5 + 6 + 8 = 29$).
  After row reduction:
  $$\begin{pmatrix}
  \infty & 0 & 5 & 10 \\
  0 & \infty & 4 & 5 \\
  0 & 7 & \infty & 6 \\
  0 & 0 & 1 & \infty
  \end{pmatrix}$$
- Column minimums: Col 1 = `0`, Col 2 = `0`, Col 3 = `1`, Col 4 = `5` (sum = $0 + 0 + 1 + 5 = 6$).
  After column reduction (Matrix $A_1$):
  $$A_1 = \begin{pmatrix}
  \infty & 0 & 4 & 5 \\
  0 & \infty & 3 & 0 \\
  0 & 7 & \infty & 1 \\
  0 & 0 & 0 & \infty
  \end{pmatrix}, \quad \hat{c}(1) = 29 + 6 = \mathbf{35}$$

#### Step 2: Expand Node 1 (Choices from City 1: `2`, `3`, `4`)
- **Node 2 ($1 \to 2$):** $A_1[1][2] = 0$. Set Row 1 = $\infty$, Col 2 = $\infty$, $B[2][1] = \infty$:
  $$\begin{pmatrix}
  \infty & \infty & \infty & \infty \\
  \infty & \infty & 3 & 0 \\
  0 & \infty & \infty & 1 \\
  0 & \infty & 0 & \infty
  \end{pmatrix}$$
  All remaining rows & columns already have a `0`, so reduction $r = 0$.
  $\hat{c}(2) = 35 + 0 + 0 = \mathbf{35}$.

- **Node 3 ($1 \to 3$):** $A_1[1][3] = 4$. Set Row 1 = $\infty$, Col 3 = $\infty$, $B[3][1] = \infty$:
  Row 3 has min `1` (Col 4), Col 2 has min `0` (Row 4), Col 4 becomes all zeros in Row 2/3, etc. Let's check:
  Row 2: `[0, inf, inf, 0]`, Row 3: `[inf, 7, inf, 1]` -> row min = `1` -> `[inf, 6, inf, 0]`; Row 4: `[0, 0, inf, inf]`. Reduction $r = 1$.
  $\hat{c}(3) = 35 + 4 + 1 = \mathbf{40}$.

- **Node 4 ($1 \to 4$):** $A_1[1][4] = 5$. Set Row 1 = $\infty$, Col 4 = $\infty$, $B[4][1] = \infty$:
  Row 2: `[0, inf, 3, inf]`, Row 3: `[0, 7, inf, inf]`, Row 4: `[inf, 0, 0, inf]`. Reduction $r = 0$.
  $\hat{c}(4) = 35 + 5 + 0 = \mathbf{40}$.

#### Step 3: Expand Node 2 (Lowest bound $\hat{c}(2) = 35$; at City 2, choices: `3`, `4`)
- **Node 5 ($1 \to 2 \to 3$):** $A_2[2][3] = 3$. Set Row 2 = $\infty$, Col 3 = $\infty$, $B[3][1] = \infty$:
  Row 3: `[inf, inf, inf, 1]` (row min `1`), Row 4: `[0, inf, inf, inf]` (row min `0`). Cols already covered $\implies r = 1$.
  $\hat{c}(5) = 35 + 3 + 1 = \mathbf{39}$.

- **Node 6 ($1 \to 2 \to 4$):** $A_2[2][4] = 0$. Set Row 2 = $\infty$, Col 4 = $\infty$, $B[4][1] = \infty$:
  Row 3: `[0, inf, inf, inf]`, Row 4: `[inf, inf, 0, inf]`. Reduction $r = 0$.
  $\hat{c}(6) = 35 + 0 + 0 = \mathbf{35}$.

#### Step 4: Expand Node 6 (Lowest bound $\hat{c}(6) = 35$; only City `3` remains)
- **Node 7 ($1 \to 2 \to 4 \to 3 \to 1$):** $A_6[4][3] = 0$. Matrix becomes all $\infty$, $r = 0$.
  $\hat{c}(7) = 35 + 0 + 0 = \mathbf{35}$. Set **`upper = 35`**.
- **Check Remaining Live Nodes:**
  - Node 5: $\hat{c}(5) = 39 \ge 35$ (**pruned!**)
  - Node 3: $\hat{c}(3) = 40 \ge 35$ (**pruned!**)
  - Node 4: $\hat{c}(4) = 40 \ge 35$ (**pruned!**)

**Optimal Tour:** **`1 -> 2 -> 4 -> 3 -> 1`**
**Verify Cost from Original Matrix:** $10 + 10 + 9 + 6 = \mathbf{35}$.

---

## 9. Efficiency Considerations

Why does Branch and Bound perform dramatically differently across problem instances? Several key factors govern its practical speed and memory usage:

1. **Tightness of the Lower Bound ($\hat{c}$):**
   - If $\hat{c}(x)$ is **too loose** (much smaller than true $c(x)$), few nodes satisfy $\hat{c}(x) \ge \text{upper}$, causing B&B to degenerate into near-exhaustive search.
   - If $\hat{c}(x)$ is **too expensive to compute**, per-node time outweighs the savings from pruning fewer nodes.
   - *Design sweet spot:* Fast polynomial-time relaxations (like fractional knapsack $O(n)$ or reduced cost matrix $O(n^2)$) that closely approximate true optimal cost.

2. **Quality of Initial Upper Bound (`upper`):**
   - Running a fast **heuristic** (e.g., Nearest Neighbor for TSP, Greedy/DP ratio for Knapsack) *before* starting B&B sets a tight initial `upper`, pruning poor branches right from level 1.

3. **Search Strategy Trade-offs:**
   - **LC B&B** minimizes **number of nodes expanded**, but requires a priority queue storing up to exponentially many live nodes ($O(b^d)$ memory), which can exhaust RAM on large instances.
   - **LIFO / DFS B&B** uses only **$O(n)$ or $O(n^2)$ memory** and reaches a leaf quickly (tightening `upper`), making it preferable when memory is constrained.
   - **Hybrid (Best-First + DFS diving):** Explore promising nodes with LC, or periodically dive to find tighter `upper` bounds.

4. **Branching & Dominance Rules:**
   - **Variable/Child Ordering:** Branch on choices most likely to be optimal (or most constrained) first.
   - **Dominance Pruning:** If partial solution $A$ has strictly better/equal state and strictly better cost than $B$, discard $B$ directly without waiting for $\hat{c}(B) \ge \text{upper}$.

5. **Worst-Case Complexity:**
   - Because 0/1 Knapsack and TSP are **NP-Hard**, **no bounding function can guarantee polynomial worst-case time** (unless $\text{P} = \text{NP}$). Worst-case time remains exponential ($O(2^n)$ for Knapsack, $O(n!)$ for TSP), even though average-case pruning makes moderate sizes ($n = 30 \dots 100$) solvable in milliseconds.
