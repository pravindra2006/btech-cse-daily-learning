# Design and Analysis of Algorithms: Unit 1–4 Mock Exam Solved Problems

Fresh worked solutions spanning all four units of `PCC-CSE-307G`, verified end-to-end by [unit1_to_4_revision_verifier.py](../Programs/unit1_to_4_revision_verifier.py).

- Master Reference: [unit1_to_4_full_revision_summary.md](../Notes/unit1_to_4_full_revision_summary.md)
- Unit 3–4 Detailed Traces: [unit3_unit4_revision_problems.md](unit3_unit4_revision_problems.md)

---

## Problem 1 (Unit 1): Recurrences, Master Theorem & Disjoint Set Union

**Part A (Master Theorem):** Solve the following recurrences:
1. $T_1(n) = 7T(n/2) + n^2$ (Strassen's Matrix Multiplication):
   - $a = 7, b = 2 \implies n^{\log_2 7} \approx n^{2.8074}$. Since $n^2 = O(n^{2.8074 - \varepsilon})$, **Case 1** gives **$T_1(n) = \Theta(n^{\log_2 7})$**.
2. $T_2(n) = 4T(n/2) + n^2 \log n$:
   - $n^{\log_2 4} = n^2$, and $f(n) = \Theta(n^2 \log^1 n)$ matches **Case 2** ($k = 1$) $\implies$ **$T_2(n) = \Theta(n^2 \log^2 n)$**.
3. $T_3(n) = 2T(n/2) + n^3$:
   - $n^{\log_2 2} = n$, $n^3 = \Omega(n^{1 + 2})$, and regularity $2(n/2)^3 = n^3 / 4 \le c \cdot n^3$ holds with $c = 1/4 < 1$ $\implies$ **Case 3** gives **$T_3(n) = \Theta(n^3)$**.

**Part B (DSU with Union by Rank & Path Compression):**
On elements $\{0..6\}$, execute `Union(0,1)`, `Union(1,2)`, `Union(3,4)`, `Union(4,5)`, `Union(2,5)`, then `Find(5)`:
- After unions: tree 1 root `0` (`rank=1`, children `1, 2`); tree 2 root `3` (`rank=1`, children `4, 5`).
- `Union(2, 5)` merges roots `0` and `3` (equal rank $1 \implies$ `parent[3] = 0`, `rank[0] = 2`).
- Calling `Find(5)` traverses $5 \to 3 \to 0$ and compresses `parent[5] = 0` directly!

**Part C (Strassen $2 \times 2$ Check):**
For $A = \begin{bmatrix} 1 & 3 \\ 7 & 5 \end{bmatrix}$ and $B = \begin{bmatrix} 6 & 8 \\ 4 & 2 \end{bmatrix}$:
- $M_1 = (1+5)(6+2) = 48$, $M_2 = (7+5)(6) = 72$, $M_3 = 1(8-2) = 6$, $M_4 = 5(4-6) = -10$, $M_5 = (1+3)(2) = 8$, $M_6 = (7-1)(6+8) = 84$, $M_7 = (3-5)(4+2) = -12$.
- $C_{11} = 48 - 10 - 8 - 12 = \mathbf{18}$, $C_{12} = 6 + 8 = \mathbf{14}$, $C_{21} = 72 - 10 = \mathbf{62}$, $C_{22} = 48 + 6 - 72 + 84 = \mathbf{66}$.
- Matches standard multiplication $\begin{bmatrix} 18 & 14 \\ 62 & 66 \end{bmatrix}$!

---

## Problem 2 (Unit 2 — Greedy): Job Sequencing, MST & Dijkstra

**Part A (Job Sequencing with Deadlines):**
Jobs: `J1(d=2, p=100)`, `J2(d=1, p=19)`, `J3(d=2, p=27)`, `J4(d=1, p=25)`, `J5(d=3, p=15)`.
- Profit order: `J1(100) -> J3(27) -> J4(25) -> J2(19) -> J5(15)`.
- Slot allocation: `J1` in slot `2`; `J3` in slot `1`; `J4` & `J2` rejected (`t=1` full); `J5` in slot `3`.
- **Optimal Sequence:** `[J3, J1, J5]`, **Total Profit:** $27 + 100 + 15 = \mathbf{142}$.

**Part B (Kruskal & Prim MST):**
5-vertex graph with undirected edges `(0,1,4), (0,2,1), (1,2,2), (1,3,5), (2,3,8), (2,4,10), (3,4,2)`:
- **Kruskal sorted edges:** `(0,2,1)` $\checkmark$, `(1,2,2)` $\checkmark$, `(3,4,2)` $\checkmark$, `(0,1,4)` *(cycle 0-1-2, skip)*, `(1,3,5)` $\checkmark$ ($4 = V-1$ edges reached).
- **Minimum Spanning Tree Weight:** $1 + 2 + 2 + 5 = \mathbf{10}$.

**Part C (Dijkstra SSSP from Source `0`):**
Directed edges: `(0,1,10), (0,4,5), (1,2,1), (1,4,2), (2,3,4), (3,0,7), (3,2,6), (4,1,3), (4,2,9), (4,3,2)`.

| Popped Vertex $u$ | `dist[0]` | `dist[1]` | `dist[2]` | `dist[3]` | `dist[4]` |
| :---: | :---: | :---: | :---: | :---: | :---: |
| Init | `0` | $\infty$ | $\infty$ | $\infty$ | $\infty$ |
| `0` (`d=0`) | **0** | `10` | $\infty$ | $\infty$ | `5` |
| `4` (`d=5`) | 0 | `8` *(5+3)* | `14` *(5+9)* | `7` *(5+2)* | **5** |
| `3` (`d=7`) | 0 | `8` | `13` *(7+6)* | **7** | 5 |
| `1` (`d=8`) | 0 | **8** | `9` *(8+1)* | 7 | 5 |
| `2` (`d=9`) | 0 | 8 | **9** | 7 | 5 |

**Final Shortest Distances:** `[0, 8, 9, 7, 5]`.

---

## Problem 3 (Unit 2 — DP): OBST, 0/1 Knapsack & Held–Karp TSP

1. **OBST ($n = 4$):** Keys $(10, 20, 30, 40)$, $p = (3, 3, 1, 1)$, $q = (2, 3, 1, 1, 1)$:
   - $W[0,4] = 16$, $C[0,4] = \mathbf{32}$, Root $R[0,4] = 2$ (key `20`, with left child `10` and right subtree `30 -> 40`).
2. **0/1 Knapsack ($M = 15$, $p = (10, 10, 12, 18)$, $w = (2, 4, 6, 9)$):**
   - Horowitz–Sahni dominance sets yield $S^4 = [(0,0), (10,2), (20,6), (22,8), (28,11), (32,12), (38,15)]$.
   - **Optimal Profit:** $\mathbf{38}$ with selection $(1, 1, 0, 1)$ (exact match with Unit 3 LC B&B!).
3. **TSP Held–Karp DP:** For the 4-city cost matrix in [unit3_unit4_revision_problems.md](unit3_unit4_revision_problems.md):
   - $g(2, \{3,4\}) = 25$, $g(3, \{2,4\}) = 25$, $g(4, \{2,3\}) = 23$.
   - $g(1, \{2,3,4\}) = \min(10+25,\ 15+25,\ 20+23) = \mathbf{35}$ along tour `1 -> 2 -> 4 -> 3 -> 1`.

---

## Problem 4 (Unit 3 & Unit 4): Backtracking, B&B & NP-Completeness Reduction

1. **Unit 3 Consistency Check:**
   - 4-Queens yields $2$ solutions: `(2, 4, 1, 3)` and `(3, 1, 4, 2)`; 8-Queens yields $92$ solutions.
   - Sum of Subsets for $W=(5,10,12,13,15,18), m=30$ visits **46** nodes (vs 127 unpruned) and finds `{5,10,15}`, `{5,12,13}`, `{12,18}`.
   - LC Branch & Bound gives **38** on 0/1 Knapsack and **35** on 4-city TSP (identical to Unit 2 DP!).
2. **Unit 4 Reduction Chain ($\text{3-SAT} \le_p \text{Clique} \le_p \text{Vertex Cover}$):**
   - For $F = (x_1 \lor \neg x_2) \land (\neg x_1 \lor x_2 \lor x_3) \land (\neg x_3)$ ($k = 3$ clauses):
     - Satisfying assignment `(x1=T, x2=T, x3=F)` selects one literal per clause (`x1`, `x2`, `~x3`), forming a **3-clique** in the literal-compatibility graph of $6$ vertices.
     - In the complement graph $\bar{G}$, the remaining $|V| - k = 6 - 3 = \mathbf{3}$ vertices form a **minimum Vertex Cover**!
   - **Rule Reminder:** Always prove (1) $B \in \text{NP}$ (poly-time certificate verifier) and (2) $A \le_p B$ (**known hard $\to$ new problem**).
