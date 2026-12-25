# Design and Analysis of Algorithms: Unit 1 & Unit 2 — Revision Sheet & Exam Q&A

Quick-revision guide consolidating the highest-yield formulas, asymptotic bounds, DSU/Divide-and-Conquer comparisons, Greedy/DP recurrences, and viva/exam questions from **Unit 1** and **Unit 2**.

- Full Unit 1 Notes: [unit1_asymptotic_ds_divide_and_conquer.md](unit1_asymptotic_ds_divide_and_conquer.md)
- Full Unit 2 Notes: [unit2_greedy_dynamic_programming.md](unit2_greedy_dynamic_programming.md)
- Full-Syllabus Unit 1–4 Summary: [unit1_to_4_full_revision_summary.md](unit1_to_4_full_revision_summary.md)
- Unit 1 & Unit 2 Demos: [unit1_divide_and_conquer_demo.py](../Programs/unit1_divide_and_conquer_demo.py) · [unit2_greedy_dp_demo.py](../Programs/unit2_greedy_dp_demo.py)

---

## Part A: Unit 1 Revision (Asymptotics, DSU & Divide and Conquer)

### 1. Asymptotic Notations & Master Theorem
- **$O(g)$:** Upper bound ($f \le c g$); **$\Omega(g)$:** Lower bound ($f \ge c g$); **$\Theta(g)$:** Tight bound ($O \cap \Omega$); **$o(g)$ / $\omega(g)$:** Strict bounds ($\lim f/g = 0$ or $\infty$).
- **Master Theorem for $T(n) = a\,T(n/b) + f(n)$ ($a \ge 1, b > 1$):** Compare $f(n)$ with $n^{\log_b a}$:
  1. $f(n) = O(n^{\log_b a - \varepsilon}) \implies T(n) = \Theta(n^{\log_b a})$.
  2. $f(n) = \Theta(n^{\log_b a} \log^k n)\ (k \ge 0) \implies T(n) = \Theta(n^{\log_b a} \log^{k+1} n)$.
  3. $f(n) = \Omega(n^{\log_b a + \varepsilon})$ + regularity $a f(n/b) \le c f(n) \implies T(n) = \Theta(f(n))$.

### 2. Disjoint Set Union (DSU)
- **Union by Rank/Size:** Attach shallower/smaller tree under taller/larger root $\implies$ max height $\le \lfloor \log_2 n \rfloor$.
- **Path Compression (`CollapsingFind`):** Redirect every node along the `Find` path directly to the root.
- **Combined Amortized Time:** $O(\alpha(n))$ per operation ($\alpha(n) \le 4$ practically constant).

### 3. Divide and Conquer Algorithms — Complexities & Properties

| Algorithm | Recurrence | Best | Average | Worst | Space | Key Note |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **Binary Search** | $T(n/2) + \Theta(1)$ | $\Theta(1)$ | $\Theta(\log n)$ | $\Theta(\log n)$ | $O(1)$ iter / $O(\log n)$ rec | Sorted array required |
| **Merge Sort** | $2T(n/2) + \Theta(n)$ | $\Theta(n \log n)$ | $\Theta(n \log n)$ | $\Theta(n \log n)$ | $O(n)$ | **Stable**, external sort |
| **Quick Sort** | $2T(n/2)+\Theta(n)$ / $T(n-1)+\Theta(n)$ | $\Theta(n \log n)$ | $\Theta(n \log n)$ | **$\Theta(n^2)$** | $O(\log n)$ avg | **In-place**, unstable |
| **Min-Max (D&C)** | $2T(n/2) + 2$ | $\Theta(n)$ | $\Theta(n)$ | $\Theta(n)$ | $O(\log n)$ | $\lceil 3n/2 \rceil - 2$ comparisons |
| **Strassen Matrix** | $7T(n/2) + \Theta(n^2)$ | $\Theta(n^{2.807})$ | $\Theta(n^{2.807})$ | $\Theta(n^{2.807})$ | $O(n^2)$ | 7 products, 18 adds/subs |

---

## Part B: Unit 2 Revision (Greedy Method & Dynamic Programming)

### 1. Greedy Algorithms Summary

| Problem | Greedy Selection Rule | Time Complexity | Critical Limitation / Note |
| :--- | :--- | :---: | :--- |
| **Fractional Knapsack** | Highest $p_i / w_i$ ratio first | $\Theta(n \log n)$ | Optimal for fractional; **FAILS** for 0/1 Knapsack |
| **Job Sequencing** | Highest $p_i$ first, latest free slot $\le d_i$ | $O(n^2)$ naive / **$O(n \log n)$ DSU** | Unit-time jobs assumed |
| **Kruskal's MST** | Lightest edge not forming a cycle (DSU) | $O(E \log E)$ | Best for **sparse** graphs; forest $\to$ tree |
| **Prim's MST** | Lightest edge from tree $T$ to $V \setminus T$ | $O(V^2)$ / $O((V+E)\log V)$ | Best for **dense** graphs; single growing tree |
| **Dijkstra SSSP** | Unvisited vertex with min `dist[u]` | $O(V^2)$ / $O((V+E)\log V)$ | **FAILS on negative edges** (use Bellman-Ford $O(VE)$) |

### 2. Dynamic Programming Algorithms Summary

| Problem | State / Recurrence | Time | Space | Key Exam Checkpoint |
| :--- | :--- | :---: | :---: | :--- |
| **OBST** | $W[i,j]=W[i,j-1]+p_j+q_j$; $C[i,j] = W[i,j] + \min_{i < k \le j}(C[i,k-1]+C[k,j])$ | $O(n^3)$ / **$O(n^2)$ Knuth** | $O(n^2)$ | Minimize expected cost over $p_1..p_n$ & $q_0..q_n$ |
| **0/1 Knapsack** | $dp[i][w] = \max(dp[i-1][w],\ p_i + dp[i-1][w-w_i])$ | $O(n M)$ (pseudo-poly) | $O(n M)$ / $O(M)$ | H&S Merging/Purging $S^i$: purge $(P_2, W_2)$ if $W_1 \le W_2, P_1 \ge P_2$ |
| **TSP (Held–Karp)** | $g(i, S) = \min_{k \in S}(c_{ik} + g(k, S \setminus \{k\}))$, $g(i, \emptyset) = c_{i1}$ | $O(n^2 2^n)$ | $O(n 2^n)$ | Beats $O(n!)$ brute force, still exponential |

---

## High-Yield Exam & Viva Q&A

1. **Why is Quick Sort faster in practice than Merge Sort despite having $O(n^2)$ worst case?**
   Quick Sort is **in-place** ($O(\log n)$ stack, zero $O(n)$ array allocations), has superior **CPU cache locality** (sequential memory scans during partition), and smaller inner-loop constants. Randomized pivot or median-of-three makes $O(n^2)$ practically negligible.
2. **How does Strassen reduce $O(n^3)$ matrix multiplication to $O(n^{2.807})$?**
   By algebraically rearranging the $2 \times 2$ block product so only **7** recursive $(n/2)\times(n/2)$ multiplications are computed instead of $8$ (replacing 1 multiplication with extra additions/subtractions, which cost $O(n^2)$ rather than $O(n^3)$).
3. **Why does Dijkstra fail with negative edge weights while Prim's MST still works on negative edges?**
   Prim's MST only compares **individual edge weights** crossing the cut $(T, V \setminus T)$ — adding a constant to all weights leaves the MST unchanged. Dijkstra compares **cumulative path sums** assuming a finalized shortest path cannot be shortened later by subsequent edges, which breaks if a negative edge follows.
4. **Why is $O(n W)$ for 0/1 Knapsack called *pseudo-polynomial* rather than true polynomial?**
   Because $W$ (capacity) is represented in binary using $b = \lceil \log_2 W \rceil$ bits, so $W = 2^b$ is **exponential** in the input's bit-length!
5. **What is the difference between Greedy Method and Dynamic Programming?**
   Greedy makes one irrevocable locally optimal decision and solves a single remaining subproblem (fast, $O(n \log n)$, but works only when Greedy Choice Property holds). DP computes solutions to all overlapping subproblems bottom-up/memoized and selects the best combination (broader applicability, e.g., 0/1 Knapsack, OBST, TSP).
