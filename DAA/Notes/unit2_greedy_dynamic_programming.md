# Design and Analysis of Algorithms: Unit 2 — Greedy Method & Dynamic Programming

Related links: [Unit 1 Notes (Asymptotics & D&C)](./unit1_asymptotic_ds_divide_and_conquer.md) | [Unit 1–2 Revision Sheet](./unit1_unit2_revision_sheet.md) | [Full Unit 1–4 Summary](./unit1_to_4_full_revision_summary.md) | [Unit 2 Demo Program](../Programs/unit2_greedy_dp_demo.py)

---

## Syllabus Topics Covered

1. **Greedy Method:** [General Method](#1-greedy-method-general-framework) · [Fractional Knapsack](#2-fractional-knapsack-problem) · [Job Sequencing with Deadlines](#3-job-sequencing-with-deadlines) · [Minimum Cost Spanning Trees (Prim & Kruskal)](#4-minimum-cost-spanning-trees-mst) · [Single-Source Shortest Paths (Dijkstra)](#5-single-source-shortest-paths-dijkstras-algorithm)
2. **Dynamic Programming:** [General Method & Principle of Optimality](#6-dynamic-programming-general-method) · [Optimal Binary Search Trees (OBST)](#7-optimal-binary-search-trees-obst) · [0/1 Knapsack Problem](#8-01-knapsack-problem) · [Traveling Salesperson Problem (TSP)](#9-traveling-salesperson-problem-tsp)

---

# Part A: The Greedy Method

## 1. Greedy Method: General Framework

The **Greedy Method** solves optimization problems stage-by-stage by making the **locally optimal choice** at each step according to a fixed selection criterion, without ever reconsidering past choices.

```text
Algorithm Greedy(a, n):
solution <- empty
for i <- 1 to n do
    x <- Select(a)
    if Feasible(solution, x) then
        solution <- Union(solution, x)
return solution
```

### When Does Greedy Guarantee Global Optimality?
Two structural properties must hold:
1. **Greedy Choice Property:** A globally optimal solution can be arrived at by making a locally optimal (greedy) choice first (typically proved by an **exchange argument**).
2. **Optimal Substructure:** After committing the greedy choice, the remaining subproblem's optimal solution combines with the choice to yield a global optimum.

---

## 2. Fractional Knapsack Problem

### Problem Statement
Given $n$ items with profits $(p_1, \dots, p_n)$, weights $(w_1, \dots, w_n)$, and knapsack capacity $M$, choose fractions $0 \le x_i \le 1$ to:
$$\max \sum_{i=1}^n p_i x_i \quad \text{subject to} \quad \sum_{i=1}^n w_i x_i \le M$$

### Greedy Strategy (Three Natural Heuristics — Only One Is Optimal!)
1. Largest profit $p_i$ first — **Suboptimal** (heavy low-density item wastes capacity).
2. Smallest weight $w_i$ first — **Suboptimal** (light worthless items fill capacity).
3. **Largest profit-to-weight ratio $p_i / w_i$ first** — **ALWAYS Optimal** for Fractional Knapsack!

### Worked Example
Capacity $M = 50$, items $(p, w) = [(60, 10), (100, 20), (120, 30)]$:
- Ratios $p_i / w_i = (6.0, 5.0, 4.0)$ (already sorted).
- Take item 1 ($x_1 = 1$, $w=10$, $p=60$), remaining $M=40$.
- Take item 2 ($x_2 = 1$, $w=20$, $p=100$), remaining $M=20$.
- Take $20/30 = \frac{2}{3}$ of item 3 ($x_3 = 2/3$, $p = 80$), knapsack full.
- **Maximum Profit:** $60 + 100 + 80 = \mathbf{240}$.

- **Complexity:** $\Theta(n \log n)$ for sorting by $p_i / w_i$ + $\Theta(n)$ linear scan.
- **Crucial Trap:** Greedy **FAILS** for **0/1 Knapsack** ($x_i \in \{0, 1\}$), e.g., $M = 50$ with $(60, 10), (100, 20), (120, 30)$ gives greedy $60+100=160$, whereas optimal 0/1 takes items 2 & 3 for $100+120=220$!

---

## 3. Job Sequencing with Deadlines

### Problem Statement
Given $n$ jobs where each job $i$ takes **1 unit of time**, has deadline $d_i \ge 1$, and earns profit $p_i > 0$ only if completed by time $d_i$, find a feasible subset of jobs maximizing total profit.

### Algorithm (`JS` — Greedy Slot Assignment)
1. Sort jobs in descending order of profit $p_i$.
2. For each job in sorted order, schedule it in the **latest free unit time slot** $t \in [\min(d_i, d_{\max}), \dots, 1]$ (leaving earlier slots open for tighter-deadline jobs).
3. If no slot $\ge 1$ is free, reject the job.

### Worked Example
Jobs: `J1(d=2, p=100)`, `J2(d=1, p=19)`, `J3(d=2, p=27)`, `J4(d=1, p=25)`, `J5(d=3, p=15)`.
Sort by profit: `J1(100, d=2)`, `J3(27, d=2)`, `J4(25, d=1)`, `J2(19, d=1)`, `J5(15, d=3)`.
- `J1`: assign slot `[1..2]` (`t=2`).
- `J3`: `t=2` busy $\to$ assign `[0..1]` (`t=1`).
- `J4`: `t=1` busy $\to$ reject.
- `J2`: `t=1` busy $\to$ reject.
- `J5`: assign `[2..3]` (`t=3`).
- **Schedule:** `[J3, J1, J5]`, **Total Profit:** $27 + 100 + 15 = \mathbf{142}$.

### Complexity
- **Naive Slot Scan:** $O(n^2)$ (each of $n$ jobs scans up to $n$ slots).
- **Fast Disjoint-Set Union (`FJS`):** Maintain DSU over slots $0..\min(n, d_{\max})$ where merging slot $t$ with $t-1$ points future queries directly to the latest free slot $\implies \mathbf{O(n \log n)}$ (dominated by sorting, DSU takes $O(n\,\alpha(n))$).

---

## 4. Minimum Cost Spanning Trees (MST)

A **Spanning Tree** of a connected undirected weighted graph $G = (V, E)$ is an acyclic subgraph connecting all $|V|$ vertices using exactly $|V| - 1$ edges with minimum total weight.

- **Cut Property (Why Greedy Works):** For any partition $(S, V \setminus S)$ of $V$, the minimum-weight edge crossing the cut MUST belong to some MST.

### 4.1 Kruskal's Algorithm (Edge-Centric + DSU)
1. Sort all $|E|$ edges by non-decreasing weight.
2. Initialize a Disjoint Set Union (each vertex in its own component).
3. Iterate through edges $(u, v)$: if `Find(u) != Find(v)`, add edge to MST and `Union(u, v)` (otherwise skip to avoid a cycle). Stop after $|V| - 1$ edges.
- **Time Complexity:** $O(E \log E) = O(E \log V)$ (sorting edges dominates DSU).
- **Best For:** **Sparse graphs** ($E \ll V^2$) or pre-sorted edge lists.

### 4.2 Prim's Algorithm (Vertex-Centric + Priority Queue)
1. Start from an arbitrary root vertex `s` (`key[s] = 0`, all others $\infty$).
2. Repeatedly extract the unvisited vertex $u$ with minimum edge weight connecting it to the growing tree `T`.
3. Relax neighbors $v \notin T$: if $w(u, v) < \text{key}[v]$, update $\text{key}[v] = w(u, v)$ and parent.
- **Time Complexity:**
  - Adjacency Matrix / Linear scan: **$O(V^2)$** (best for **dense graphs**, $E \approx V^2$).
  - Binary Min-Heap + Adjacency List: **$O((V + E) \log V)$**.
  - Fibonacci Heap: **$O(E + V \log V)$**.

| Aspect | Kruskal's Algorithm | Prim's Algorithm |
| :--- | :--- | :--- |
| **Strategy** | Global min edge not forming a cycle (forest $\to$ tree) | Local min edge out of single growing tree |
| **Data Structure** | Edge Sort + **Disjoint Set Union** | Adjacency List + **Min-Heap** (or Matrix) |
| **Intermediate State** | May be a **disconnected forest** | Always a **single connected tree** |
| **Preferred Graph Density** | **Sparse** ($O(E \log E)$) | **Dense** ($O(V^2)$ array / $O(E \log V)$ heap) |

---

## 5. Single-Source Shortest Paths (Dijkstra's Algorithm)

Given a directed/undirected graph with **non-negative edge weights** ($w(u, v) \ge 0$) and source vertex $s$, find the shortest path distance `dist[v]` from $s$ to every $v \in V$.

### Core Invariant & Algorithm
Maintain tentative upper bounds `dist[v]` (`dist[s] = 0`, others $\infty$) and a finalized set $S$:
1. Extract $u \notin S$ with minimum `dist[u]` and add $u$ to $S$.
2. For each outgoing edge $(u, v)$ with weight $w(u, v)$:
   $$\text{if } \text{dist}[u] + w(u, v) < \text{dist}[v] \implies \text{dist}[v] \leftarrow \text{dist}[u] + w(u, v)$$

### Complexity
- **Adjacency Matrix:** $O(V^2)$.
- **Binary Min-Heap + Adjacency List:** $O((V + E) \log V)$.

### Critical Limitation: Negative Edge Weights
Dijkstra **assumes path length never decreases when adding an edge** ($w \ge 0$), so once $u$ is popped from the min-heap its distance is declared final. If a negative edge exists, a longer-so-far path could later take the negative edge and beat an already-finalized vertex!
- **Negative edges (no negative cycles):** Use **Bellman–Ford** in $O(V E)$ (also detects negative-weight cycles).

---

# Part B: Dynamic Programming

## 6. Dynamic Programming: General Method

**Dynamic Programming (DP)** solves optimization problems by breaking them into **overlapping subproblems**, solving each subproblem once, and storing its answer in a table (**Bottom-Up Tabulation** or **Top-Down Memoization**).

- **Principle of Optimality (Bellman):** In an optimal sequence of decisions, whatever the initial state and first decision are, the remaining decisions must constitute an optimal policy with regard to the state resulting from the first decision.
- **Two Prerequisites:** (1) **Optimal Substructure**, (2) **Overlapping Subproblems** (unlike Divide & Conquer, whose subproblems are disjoint!).

| Dimension | Divide & Conquer | Greedy Method | Dynamic Programming |
| :--- | :--- | :--- | :--- |
| **Subproblems** | **Disjoint** | One subproblem remains | **Overlapping** (reused via table) |
| **Choice Rule** | No choice needed | Local best choice **without** checking subproblems | Evaluates **all** choices, picks best using subproblem answers |
| **Backtracking / Reconsideration** | Never | Never | Implicitly compares all paths bottom-up |

---

## 7. Optimal Binary Search Trees (OBST)

### Problem Statement
Given $n$ sorted keys $a_1 < a_2 < \dots < a_n$ with:
- Successful search weights/probabilities $p_1, \dots, p_n$ (for finding $a_i$), and
- Unsuccessful search weights/probabilities $q_0, q_1, \dots, q_n$ (for dummy interval $E_i$ between $a_i$ and $a_{i+1}$),

construct a BST minimizing the **expected search cost**:
$$\text{Cost}(T) = \sum_{i=1}^n p_i \cdot (\text{depth}(a_i) + 1) + \sum_{i=0}^n q_i \cdot \text{depth}(E_i)$$

### DP Recurrence ($0 \le i \le j \le n$ for subtree over keys $a_{i+1} \dots a_j$ and dummies $E_i \dots E_j$)
1. **Weight Sum $W[i, j]$:**
   $$W[i, i] = q_i, \qquad W[i, j] = W[i, j-1] + p_j + q_j$$
2. **Minimum Cost $C[i, j]$ and Root $R[i, j]$:**
   $$C[i, i] = 0, \qquad R[i, i] = 0$$
   $$C[i, j] = W[i, j] + \min_{i < k \le j} \big( C[i, k-1] + C[k, j] \big)$$
   $$R[i, j] = \text{the } k \text{ minimizing } C[i, k-1] + C[k, j]$$

### Classic Worked Example (Horowitz & Sahni, $n = 4$)
Keys $(a_1, a_2, a_3, a_4) = (10, 20, 30, 40)$, $p = (3, 3, 1, 1)$, $q = (2, 3, 1, 1, 1)$.

| Length $(j-i)$ | $(i, j)$ | $W[i, j]$ | $C[i, j]$ | Root $R[i, j]$ |
| :---: | :---: | :---: | :---: | :---: |
| **0** | $(0,0), (1,1), (2,2), (3,3), (4,4)$ | $2, 3, 1, 1, 1$ | $0, 0, 0, 0, 0$ | $0$ |
| **1** | $(0,1), (1,2), (2,3), (3,4)$ | $8, 7, 3, 3$ | $8, 7, 3, 3$ | $1, 2, 3, 4$ |
| **2** | $(0,2), (1,3), (2,4)$ | $12, 9, 5$ | $19, 12, 8$ | $1, 2, 3$ |
| **3** | $(0,3), (1,4)$ | $14, 11$ | $25, 19$ | $2, 2$ |
| **4** | $(0,4)$ | **$16$** | **$32$** | **$2$ (`key = 20`)** |

- Root is $a_2 = 20$ (`R[0,4] = 2`), left subtree $(0, 1) \implies a_1 = 10$ (`R[0,1] = 1`), right subtree $(2, 4) \implies a_3 = 30$ (`R[2,4] = 3`) with right child $a_4 = 40$ (`R[3,4] = 4`).
- **Minimum Weighted Cost:** $C[0, 4] = \mathbf{32}$.

### Complexity
- **Standard DP:** $O(n^3)$ time, $O(n^2)$ space.
- **Knuth's Optimization:** Because roots satisfy the monotonicity property $R[i, j-1] \le R[i, j] \le R[i+1, j]$, searching only that range reduces time to **$O(n^2)$**!

---

## 8. 0/1 Knapsack Problem

### Problem Statement
Given $n$ items $(p_i, w_i)$ and capacity $M$, maximize $\sum p_i x_i$ with $\sum w_i x_i \le M$ and **$x_i \in \{0, 1\}$** (items cannot be split).

### Method 1: 2D DP Tabulation (Integer Weights)
Let $dp[i][w]$ be the maximum profit using items $1..i$ within capacity $w$:
$$dp[0][w] = 0, \qquad dp[i][w] = \begin{cases} dp[i-1][w] & \text{if } w_i > w \\ \max\!\big(dp[i-1][w],\ p_i + dp[i-1][w - w_i]\big) & \text{if } w_i \le w \end{cases}$$
- **Time:** $O(n M)$ (**pseudo-polynomial**, exponential in $\log M$ bit-length!); **Space:** $O(n M)$ (or $O(M)$ with reverse-loop 1D array when only max value is needed).

### Method 2: Horowitz & Sahni Merging & Purging ($S^i$ Sets — Handles Real/Large Weights!)
Represent feasible states after considering items $1..i$ as non-dominated pairs $(P, W)$ in $S^i$ sorted by increasing weight & profit:
1. Initialize $S^0 = \{(0, 0)\}$.
2. Compute $S_1^{i-1} = \{(P + p_i, W + w_i) \mid (P, W) \in S^{i-1},\ W + w_i \le M\}$.
3. Merge $S^{i-1}$ and $S_1^{i-1}$ into $S^i$, **purging dominated pairs**: if $(P_1, W_1)$ and $(P_2, W_2)$ satisfy $W_1 \le W_2$ and $P_1 \ge P_2$, discard $(P_2, W_2)$!

**Worked Example ($n=4, M=15, p=(10,10,12,18), w=(2,4,6,9)$):**
- $S^0 = [(0,0)]$
- $S^1 = [(0,0), (10,2)]$
- $S^2 = [(0,0), (10,2), (20,6)]$ *(note $(10,4)$ purged by $(10,2)$)*
- $S^3 = [(0,0), (10,2), (20,6), (22,8), (32,12)]$ *(note $(12,6)$ purged by $(20,6)$)*
- $S^4 = [(0,0), (10,2), (20,6), (22,8), (28,11), (32,12), (38,15)]$
- **Maximum Profit:** Last pair $(38, 15) \implies \mathbf{38}$, selected items $X = (1, 1, 0, 1)$ (matches Unit 3 LC Branch & Bound!).
- **Worst-Case Time:** $O(\min(2^n, n M))$.

---

## 9. Traveling Salesperson Problem (TSP)

### Problem Statement
Given a complete weighted directed graph of $n$ cities with cost matrix $c_{ij}$, find a minimum-cost tour starting at city `1`, visiting every other city **exactly once**, and returning to city `1`.

### Held–Karp Dynamic Programming Recurrence
Let $g(i, S)$ denote the minimum cost of a path starting at city $i$, visiting every city in subset $S \subseteq \{2, \dots, n\}$ once, and ending back at city `1`:
$$g(i, \emptyset) = c_{i1}$$
$$g(i, S) = \min_{k \in S} \big\{ c_{ik} + g(k, S \setminus \{k\}) \big\}$$
Optimal tour cost starting at `1` is $g(1, \{2, 3, \dots, n\})$.

### Worked 4-City Trace (Same Instance as Unit 3 LC B&B)
$$
C = \begin{bmatrix}
\infty & 10 & 15 & 20 \\
5 & \infty & 9 & 10 \\
6 & 13 & \infty & 12 \\
8 & 8 & 9 & \infty
\end{bmatrix}
$$
1. **$|S| = 0$ (Base cases to city `1`):**
   $g(2, \emptyset) = 5,\quad g(3, \emptyset) = 6,\quad g(4, \emptyset) = 8$.
2. **$|S| = 1$:**
   - $g(2, \{3\}) = c_{23} + g(3, \emptyset) = 9 + 6 = 15$; $\quad g(2, \{4\}) = 10 + 8 = 18$.
   - $g(3, \{2\}) = 13 + 5 = 18$; $\quad g(3, \{4\}) = 12 + 8 = 20$.
   - $g(4, \{2\}) = 8 + 5 = 13$; $\quad g(4, \{3\}) = 9 + 6 = 15$.
3. **$|S| = 2$:**
   - $g(2, \{3, 4\}) = \min(9 + g(3, \{4\}),\ 10 + g(4, \{3\})) = \min(9 + 20,\ 10 + 15) = \mathbf{25}$ (next: `4`).
   - $g(3, \{2, 4\}) = \min(13 + g(2, \{4\}),\ 12 + g(4, \{2\})) = \min(13 + 18,\ 12 + 13) = \mathbf{25}$ (next: `4`).
   - $g(4, \{2, 3\}) = \min(8 + g(2, \{3\}),\ 9 + g(3, \{2\})) = \min(8 + 15,\ 9 + 18) = \mathbf{23}$ (next: `2`).
4. **$|S| = 3$ (Full Tour from City `1`):**
   $$g(1, \{2, 3, 4\}) = \min\begin{cases} c_{12} + g(2, \{3, 4\}) = 10 + 25 = \mathbf{35} \\ c_{13} + g(3, \{2, 4\}) = 15 + 25 = 40 \\ c_{14} + g(4, \{2, 3\}) = 20 + 23 = 43 \end{cases} = \mathbf{35}$$
   Follow optimal decisions: `1 -> 2 -> 4 -> 3 -> 1` ($10 + 10 + 9 + 6 = \mathbf{35}$).

### Complexity
- **Subproblems:** $n \cdot 2^{n-1}$ states `(i, S)`, each taking $O(n)$ transitions $\implies$ **Time: $O(n^2 2^n)$**, **Space: $O(n 2^n)$** (drastically faster than brute force $O(n!)$, though still exponential since TSP is NP-Hard!).
