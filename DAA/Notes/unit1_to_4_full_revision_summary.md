# Design and Analysis of Algorithms: Unit 1–4 Full Syllabus Revision Summary

Master pre-exam reference uniting **Unit 1 (Asymptotics, DSU & Divide and Conquer)**, **Unit 2 (Greedy Method & Dynamic Programming)**, **Unit 3 (Backtracking & Branch and Bound)**, and **Unit 4 (NP-Hard & NP-Complete Problems)**.

- Mock Exam Solved Problems (Unit 1–4): [unit1_to_4_mock_exam_problems.md](../Assignments/unit1_to_4_mock_exam_problems.md)
- Automated Full-Syllabus Verifier: [unit1_to_4_revision_verifier.py](../Programs/unit1_to_4_revision_verifier.py)
- Detailed Unit Sheets: [Unit 1–2 Sheet](unit1_unit2_revision_sheet.md) · [Unit 3–4 Sheet](unit3_unit4_revision_sheet.md)

---

## 1. Algorithmic Paradigm Map (Units 1–4)

```text
Problem ─┬─ Independent subproblems ──────────────────────────► Divide & Conquer (Merge Sort, Quick Sort, Strassen)
         ├─ Greedy choice + optimal substructure ─────────────► Greedy Method (Fractional Knapsack, MST, Dijkstra)
         ├─ Overlapping subproblems + optimal substructure ───► Dynamic Programming (OBST, 0/1 Knapsack, Held-Karp TSP)
         ├─ Constraint satisfaction / all feasible tuples ────► Backtracking (DFS + Bounding: N-Queens, Subset Sum)
         ├─ Global optimum via numeric bounds (hard problems) ► Branch & Bound (LC/FIFO/LIFO: Knapsack, TSP)
         └─ No poly-time solver known ────────────────────────► Complexity Theory (P, NP, NPC, NP-Hard & Reductions)
```

| Unit | Design Paradigm / Topic | Canonical Algorithms / Problems | Time Complexity Highlights |
| :---: | :--- | :--- | :--- |
| **1** | **Asymptotics, DSU & Divide-and-Conquer** | Master Theorem, Union-by-Rank + Path Compression, Binary Search, Merge Sort, Quick Sort, Strassen | DSU $O(\alpha(n))$; Merge $\Theta(n \log n)$; Quick $\Theta(n \log n)$ avg / $\Theta(n^2)$ worst; Strassen $\Theta(n^{2.807})$ |
| **2** | **Greedy Method & Dynamic Programming** | Fractional Knapsack, Job Sequencing, Kruskal/Prim MST, Dijkstra; OBST, 0/1 Knapsack, Held–Karp TSP | Greedy $O(n \log n)$ / $O(E \log V)$; OBST $O(n^3)$ (Knuth $O(n^2)$); 0/1 KP $O(nM)$; TSP DP $O(n^2 2^n)$ |
| **3** | **Backtracking & Branch and Bound** | 8-Queens, Sum of Subsets, $m$-Coloring, Hamiltonian Cycles; LC B&B 0/1 Knapsack & TSP | Exponential worst-case ($O(2^n)$, $O(n!)$) pruned aggressively via $B_k$ / $\hat{c}(x)$ |
| **4** | **NP-Hard & NP-Complete** | P, NP, co-NP, Cook's Theorem (SAT), Clique $\le_p$ VC, 3-Coloring, UHC $\le_p$ TSP, Scheduling, Code Gen | Poly-time reductions $A \le_p B$; 2-SAT/2-Color/$F_2$/Trees $\in$ P vs 3-SAT/3-Color/$F_3$/DAGs NP-Hard |

---

## 2. Master Recurrence & Formula Sheet

| Topic | Formula / Recurrence | Result / Condition |
| :--- | :--- | :--- |
| **Master Theorem** | $T(n) = a\,T(n/b) + f(n)$ ($a \ge 1, b > 1$) | Compare $f(n)$ to $n^{\log_b a}$: Case 1 $\Theta(n^{\log_b a})$, Case 2 $\Theta(n^{\log_b a}\log^{k+1}n)$, Case 3 $\Theta(f(n))$ |
| **Strassen's Multiplication** | $T(n) = 7T(n/2) + \Theta(n^2)$ | $\Theta(n^{\log_2 7}) \approx \Theta(n^{2.807})$ ($7$ products $M_1..M_7$, $18$ adds/subs) |
| **D&C Min-Max** | $T(n) = 2T(n/2) + 2$, $T(2)=1$ | $\lceil 3n/2 \rceil - 2$ comparisons ($25\%$ fewer than $2n-2$) |
| **OBST (DP)** | $W[i,j]=W[i,j-1]+p_j+q_j$; $C[i,j]=W[i,j]+\min_{i<k\le j}(C[i,k-1]+C[k,j])$ | $O(n^3)$ standard; **$O(n^2)$** via Knuth monotonicity $R[i,j-1]\le R[i,j]\le R[i+1,j]$ |
| **0/1 Knapsack (DP)** | $dp[i][w] = \max(dp[i-1][w], p_i + dp[i-1][w-w_i])$ | $O(nM)$ pseudo-polynomial; H&S $S^i$ purges $(P_2, W_2)$ when $W_1 \le W_2, P_1 \ge P_2$ |
| **TSP (Held–Karp DP)** | $g(i, S) = \min_{k \in S}(c_{ik} + g(k, S\setminus\{k\}))$, $g(i,\emptyset)=c_{i1}$ | $O(n^2 2^n)$ time, $O(n 2^n)$ space |
| **Sum of Subsets Pruning** | Left: $s + w_k \le m$; Right: $s + (r - w_k) \ge m$ | Requires weights sorted non-decreasingly |
| **LC B&B TSP Bound** | $\hat{c}(S) = \hat{c}(R) + A[i][j] + r$ | Set row $i = \infty$, col $j = \infty$, and **$B[j][1] = \infty$** before reducing by $r$ |

---

## 3. Cross-Unit Algorithm Contrasts (Same Problem, Different Paradigms!)

### 3.1 Knapsack Across Units 2 & 3
| Variant / Method | Constraint on $x_i$ | Optimal? | Time Complexity | Key Idea |
| :--- | :---: | :---: | :---: | :--- |
| **Greedy Fractional** (Unit 2) | $0 \le x_i \le 1$ | **Yes** (for fractional) | $\Theta(n \log n)$ | Sort by $p_i / w_i$ descending (**fails** on 0/1!) |
| **DP Tabulation** (Unit 2) | $x_i \in \{0, 1\}$ | **Yes** (integer $w_i$) | $O(n M)$ | Subproblem table; **weakly NP-Complete** |
| **DP Merging/Purging $S^i$** (Unit 2) | $x_i \in \{0, 1\}$ | **Yes** (real $w_i$ too) | $O(\min(2^n, nM))$ | Pareto dominance pruning on $(P, W)$ pairs |
| **LC Branch & Bound** (Unit 3) | $x_i \in \{0, 1\}$ | **Yes** | $O(2^n)$ worst-case | Negated fractional relaxation $\hat{c}$ vs integer $u$ |

### 3.2 Traveling Salesperson Problem Across Units 2, 3 & 4
- **Unit 2 (Held–Karp DP):** Exact in $O(n^2 2^n)$ time and $O(n 2^n)$ memory via subset bitmasks.
- **Unit 3 (LC Branch & Bound):** Exact via Reduced Cost Matrix; expands only nodes with $\hat{c} < \text{upper}$ (4 nodes expanded on our 4-city test instance!).
- **Unit 4 (Complexity):** Decision TSP is **NP-Complete** ($\text{UHC} \le_p \text{TSP}$); Optimization TSP is **NP-Hard**.

---

## 4. Polynomial vs. NP-Hard Boundary Cheat Sheet (Unit 4)

| Domain | Solvable in Polynomial Time ($\in \text{P}$) | NP-Hard / NP-Complete |
| :--- | :--- | :--- |
| **Satisfiability** | **2-SAT** ($O(V+E)$ via SCC) | **3-SAT** & General SAT (Cook's Theorem) |
| **Graph Coloring** | **2-Coloring** / Bipartite ($O(V+E)$ BFS) | **3-Coloring** (even planar graphs) |
| **Cycles & Paths** | **Eulerian Circuit** ($O(V+E)$) | **Hamiltonian Cycle** (DHC / UHC) & **TSP** |
| **Shortest Paths / MST** | **Dijkstra** ($w \ge 0$), **Bellman-Ford** (no neg cycle), **Prim/Kruskal** | **Longest Simple Path** |
| **Flow Shop Scheduling** | **$F_2 \parallel C_{\max}$** ($2$ machines, Johnson's Algo $O(n\log n)$) | **$F_3 \parallel C_{\max}$** ($m \ge 3$), **$J_2 \parallel C_{\max}$**, **$P_2 \parallel C_{\max}$** |
| **Code Generation** | **Expression Trees** (Sethi–Ullman $O(n)$) | **Expression DAGs** & $k \ge 3$ Register Allocation |

---

## 5. Top 8 Exam Traps to Avoid

1. **Master Theorem Regularity & Gaps:** Always verify $a f(n/b) \le c f(n)$ in Case 3, and remember $f(n) = n / \log n$ is a non-polynomial gap (solve with Recursion Tree $\to \Theta(n \log \log n)$).
2. **Quick Sort Worst-Case Space vs Time:** Worst-case time is $\Theta(n^2)$ on sorted inputs with fixed end pivot; stack space can still be bounded to $O(\log n)$ if you recurse on the smaller half first.
3. **Dijkstra on Negative Edges:** Dijkstra can output **wrong** shortest paths on graphs with negative edges even if there are no negative cycles — use Bellman–Ford!
4. **OBST Index Convention:** $W[i, j]$ covers keys $a_{i+1} \dots a_j$ AND dummy nodes $d_i \dots d_j$, so $W[i, i] = q_i$ and $C[i, i] = 0$.
5. **0/1 Knapsack Greedy Trap:** Ratio sorting solves *Fractional* Knapsack, NOT 0/1 Knapsack.
6. **LC B&B TSP Subtour Prevention:** When branching $i \to j$ from city `1`, ALWAYS set $B[j][1] = \infty$ (not just row $i$ and col $j$) to block premature subtours.
7. **NP-Completeness Reduction Direction:** To prove $B$ is NP-Hard, reduce **Known Hard $A \le_p B$**, NEVER $B \le_p A$.
8. **NP-Hard $\neq$ NP-Complete:** Undecidable problems (Halting) and Optimization problems (Opt-TSP) are **NP-Hard** but **NOT in NP**, hence NOT NP-Complete.
