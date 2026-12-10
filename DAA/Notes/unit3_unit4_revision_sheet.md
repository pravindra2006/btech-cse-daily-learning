# Design and Analysis of Algorithms: Unit 3 & Unit 4 — Revision Sheet & Exam Q&A

Quick-revision guide consolidating the highest-yield concepts, bounding formulas, reduction chains, comparison tables, and viva/exam questions from **Unit 3** and **Unit 4**.

- Full Unit 3 Notes: [unit3_backtracking_branch_and_bound.md](unit3_backtracking_branch_and_bound.md)
- Full Unit 4 Notes: [unit4_np_hard_np_complete.md](unit4_np_hard_np_complete.md)
- Unit 3 Demos: [unit3_backtracking_demo.py](../Programs/unit3_backtracking_demo.py), [unit3_branch_and_bound_demo.py](../Programs/unit3_branch_and_bound_demo.py)
- Integrated Revision Practice Program: [unit3_unit4_revision_practice.py](../Programs/unit3_unit4_revision_practice.py)

---

## Part A: Unit 3 Revision (Backtracking & Branch and Bound)

### 1. Backtracking General Method & Terminology
- **Core Idea:** Build candidate solution tuple $X = (x_1, x_2, \dots, x_n)$ one component at a time in **DFS** order and prune partial tuples $(x_1, \dots, x_k)$ immediately when a **bounding function** $B_k$ fails.
- **Constraints:**
  - **Explicit Constraints:** Restrict each $x_i$ to a finite domain $S_i$ (defines the **solution space**).
  - **Implicit Constraints:** Rules determining which tuples satisfy the criterion function (defines **answer states**).
- **State-Space Tree Nodes:**
  - **Live Node:** Generated node whose children are not all generated yet.
  - **E-Node:** Current live node being expanded.
  - **Dead Node:** Node killed by $B_k$ or whose children have all been explored.
- **Fixed-Tuple vs. Variable-Tuple:** Fixed has length $n$ (e.g., $x_i \in \{0,1\}$); Variable stores indices $(x_1, \dots, x_k)$ of variable length.

### 2. Core Backtracking Problems — Formulas & Complexity

| Problem | Tuple $X = (x_1, \dots, x_n)$ | Key Bounding / Implicit Rule | Worst-Case Time | Space |
| :--- | :--- | :--- | :--- | :--- |
| **8-Queens / N-Queens** | $x_i \in \{1..n\}$ (column in row $i$) | $x_j \neq x_k$ (col) and $\|x_j - x_k\| \neq \|j - k\|$ (diagonal). For $n=8$: **92** solutions (**12** fundamental). | $O(n!)$ | $O(n)$ |
| **Sum of Subsets** | $x_i \in \{0, 1\}$ (sorted $w_1 \le \dots \le w_n$) | Left ($x_k=1$): $s + w_k \le m$; Right ($x_k=0$): $s + r - w_k \ge m$ (where $s=\sum_{1}^{k-1} w_j x_j$, $r=\sum_{k}^{n} w_j$). | $O(2^n)$ | $O(n)$ |
| **Graph $m$-Coloring** | $x_k \in \{1..m\}$ (color of vertex $k$) | $\forall j$ with $G[k][j] \neq 0$: $x_k \neq x_j$. Chromatic number $\chi(G)$: bipartite $=2$, odd cycle $=3$, $K_n=n$, planar $\le 4$. | $O(n \cdot m^n)$ | $O(n)$ |
| **Hamiltonian Cycles** | $x_1 = 1$, $x_k \in \{2..n\}$ | Edge $(x_{k-1}, x_k) \in E$, $x_k$ unvisited, and at $k=n$: edge $(x_n, x_1) \in E$. | $O(n!)$ | $O(n)$ |

> **Hamiltonian Cycle vs. Eulerian Circuit:**
> - **Eulerian Circuit:** Visits every **edge** once $\rightarrow$ **in P**, $O(V + E)$ (connected + even degree for all vertices).
> - **Hamiltonian Cycle:** Visits every **vertex** once $\rightarrow$ **NP-Complete**.

### 3. Branch and Bound (B&B) — Strategies & Bounds
- **Purpose:** Primarily for **optimization** problems; expands all children of the E-node and prunes using numeric bounds (`c_hat(x) >= upper` for minimization).
- **Three Search Strategies:**
  - **FIFO B&B (Queue):** Level-order (BFS); explores level by level, high memory.
  - **LIFO B&B (Stack):** Depth-first; low memory, reaches a feasible leaf quickly.
  - **Least-Cost / LC B&B (Min-Heap):** Expands live node with minimum lower bound $\hat{c}(x)$; minimizes expanded nodes.

| Feature | Backtracking | Branch and Bound |
| :--- | :--- | :--- |
| **Goal** | All / any feasible solution | Optimal solution (min or max) |
| **Traversal** | Strictly DFS | FIFO (BFS), LIFO (DFS), or LC (Best-First) |
| **Pruning** | Feasibility check $B_k$ | Numeric cost bound $\hat{c}(x) \ge \text{upper}$ |
| **Memory** | $O(n)$ | Up to $O(b^d)$ for FIFO/LC |

### 4. LC B&B Key Problems & Worked Checkpoints
1. **0/1 Knapsack (Minimization Form):**
   - Negate objective ($\text{min } -\sum p_i x_i$) and sort items by $p_i / w_i$ descending.
   - **Upper Bound $u(x)$:** Integer 0/1 greedy profit (negated) $\rightarrow$ valid feasible solution updates global `upper`.
   - **Lower Bound $\hat{c}(x)$:** Fractional knapsack greedy profit (negated) $\rightarrow$ optimistic bound ($\hat{c}(x) \le u(x)$).
   - *Classic instance ($n=4, M=15$, $(p, w) = [(10,2), (10,4), (12,6), (18,9)]$):* Optimal $X = (1, 1, 0, 1)$, profit = **$38$**, weight = $15$.
2. **Traveling Salesperson Problem (TSP — Reduced Cost Matrix):**
   - Subtract row minimums then column minimums to ensure every row/col has a `0`; sum of reductions = root lower bound $\hat{c}(1)$.
   - Transition $i \to j$ in matrix $A$: set row $i = \infty$, col $j = \infty$, and $B[j][1] = \infty$ (prevents premature subtour). Reduce $B$ with cost $r$:
     $$\hat{c}(S) = \hat{c}(R) + A[i][j] + r$$
   - *Classic 4-city instance:* Root $\hat{c}(1) = 35$, optimal tour `1 -> 2 -> 4 -> 3 -> 1` with cost **$35$**.
3. **Efficiency Considerations:** Tightness of $\hat{c}$ vs. computation cost, heuristic initial `upper`, LC (fewer nodes, high RAM) vs. LIFO (low RAM), dominance pruning, and exponential worst-case ($O(2^n)$ / $O(n!)$) unless $\text{P}=\text{NP}$.

---

## Part B: Unit 4 Revision (NP-Hard & NP-Complete Problems)

### 1. Complexity Classes & Reductions
- **Tractable (P):** Decision problems solvable deterministically in $O(n^k)$ polynomial time.
- **NP:** Decision problems solvable by a **non-deterministic** algorithm (`Choice`, `Failure`, `Success`) in $O(n^k)$ time $\iff$ a `YES` certificate is **deterministically verifiable** in polynomial time.
- **co-NP:** `NO` instances have polynomial-time verifiable certificates (e.g., UNSAT, TAUTOLOGY).
- **NP-Hard:** Problem $H$ such that every $L \in \text{NP}$ reduces to $H$ in polynomial time ($L \le_p H$ or Turing reduction $L \le_T H$). $H$ **need not be in NP** (includes optimization problems and undecidable problems like the **Halting Problem**).
- **NP-Complete (NPC):** $C \in \text{NP}$ **and** $C$ is NP-Hard.
- **Proving $B$ is NP-Complete (2 Mandatory Steps):**
  1. Show **$B \in \text{NP}$** (give a poly-time verifier).
  2. Pick a known NPC problem $A$ and construct a poly-time reduction **$A \le_p B$** (direction: **known hard $\to$ new problem**).

### 2. Cook's Theorem (Cook–Levin, 1971)
- **Statement:** **SAT is NP-Complete** ($\text{SAT} \in \text{P} \iff \text{P} = \text{NP}$).
- **Proof Outline:**
  1. $\text{SAT} \in \text{NP}$: guess truth assignment and evaluate CNF in $O(|F|)$.
  2. Any $L \in \text{NP}$ has an NDTM $M$ running in $p(n)$ steps. Encode its $p(n) \times p(n)$ computation tableau (variables $Q_{t,q}, H_{t,i}, S_{t,i,\sigma}$) into a poly-size CNF formula $\Phi = \Phi_{\text{cell}} \land \Phi_{\text{start}} \land \Phi_{\text{move}} \land \Phi_{\text{accept}}$ such that $M$ accepts $x \iff \Phi$ is satisfiable.

### 3. Essential Polynomial-Time Reductions to Remember

| Reduction | Construction Idea | Equivalence |
| :--- | :--- | :--- |
| **$\text{SAT} \le_p \text{3-SAT}$** | Pad short clauses (`1`/`2` literals) with dummy vars; chain clauses of length $k \ge 4$ using $k-3$ fresh vars $z_j$. | $F$ satisfiable $\iff$ 3-CNF $F'$ satisfiable |
| **$\text{CNF-SAT} \le_p \text{Clique}$** | Vertex per literal $l_{i,r}$ in clause $C_i$; edge $(v_{i,r}, v_{j,s})$ iff $i \neq j$ and $l_{i,r} \neq \bar{l}_{j,s}$. | $k$-clause $F$ satisfiable $\iff$ Clique of size $k$ |
| **$\text{Clique} \le_p \text{Vertex Cover}$** | Build complement graph $\bar{G}$. $K$ is clique in $G \iff V \setminus K$ is vertex cover in $\bar{G}$. | Clique size $k$ in $G \iff$ Vertex Cover size $\|V\| - k$ in $\bar{G}$ |
| **$\text{3-SAT} \le_p \text{3-Coloring}$** | Palette triangle `{True, False, Base}` + literal pairs + OR-gadgets per clause. | 3-CNF satisfiable $\iff$ $G$ is 3-colorable |
| **$\text{DHC} \le_p \text{UHC}$** | Split each directed vertex $v$ into undirected path `v_in - v_mid - v_out`. | Directed Ham. cycle $\iff$ Undirected Ham. cycle |
| **$\text{UHC} \le_p \text{TSP}$** | Complete graph $K_n$: $w(u,v) = 1$ if $(u,v) \in E$, else $2$; budget $B = \|V\|$. | Ham. cycle in $G \iff$ Tour cost $\le \|V\|$ |
| **$\text{Partition} \le_p P_2 \parallel C_{\max}$** | Jobs $t_i = a_i$ on $m=2$ identical processors; deadline $D = \frac{1}{2}\sum a_i$. | Equal partition $\iff$ Makespan $\le \frac{1}{2}\sum a_i$ |

### 4. Scheduling, Code Generation & Simplified NP-Hard Boundaries

| Domain | Easy ($\in \text{P}$) | Hard (NP-Hard / NPC) |
| :--- | :--- | :--- |
| **Identical Processors** | Preemptive makespan ($P \mid \text{pmtn} \mid C_{\max}$) | Non-preemptive $P_m \parallel C_{\max}$ (even $m = 2$, from Partition) |
| **Flow Shop ($F_m \parallel C_{\max}$)** | **$m = 2$ machines** (Johnson's Algorithm, $O(n \log n)$) | **$m \ge 3$ machines** ($F_3 \parallel C_{\max}$) |
| **Job Shop ($J_m \parallel C_{\max}$)** | Special restricted 2-machine 2-op cases | **$m = 2$ machines** (arbitrary operation orders) |
| **Deadlines & Profits** | Unit-time jobs $p_j = 1$ ($O(n \log n)$ greedy) | Arbitrary processing times (from 0/1 Knapsack) |
| **Code Generation** | **Expression Trees** (Sethi–Ullman, $O(n)$) | **Expression DAGs** (common subexpressions) & **$k \ge 3$ Register Allocation** (Chaitin's graph coloring) |
| **SAT / Coloring / Matching** | **2-SAT** ($O(V+E)$ SCC), **2-Coloring** (BFS), **2D Bipartite Matching** | **3-SAT**, **3-Coloring** (even planar), **3-Dimensional Matching (3DM)** |
| **Linear / Integer Prog.** | **LP** over $\mathbb{R}$ | **0/1 ILP** |

---

## High-Yield Viva / Exam Questions (Quick Answers)

1. **Why must $B[j][1] = \infty$ be set when taking edge $(i, j)$ in LC B&B TSP?**
   To forbid returning directly to the start city `1` prematurely (creating a shorter subtour before all $n$ cities are visited).
2. **Why is the direction of reduction $A \le_p B$ and NOT $B \le_p A$ when proving $B$ is NP-Hard?**
   $A \le_p B$ means "if we had a fast solver for $B$, we could solve the known hard problem $A$ quickly," proving $B$ is **at least as hard as** $A$. Reducing $B \le_p A$ only shows $B$ is *no harder* than $A$ (even trivial problems in P satisfy $B \le_p A$).
3. **Give an example of a problem that is NP-Hard but NOT NP-Complete, and explain why.**
   The **Halting Problem** (undecidable, so $\notin \text{NP}$) or **Optimization TSP** (not a decision problem, so $\notin \text{NP}$). Every $L \in \text{NP}$ reduces to them, making them NP-Hard, but NPC requires membership in $\text{NP}$.
4. **Why is 0/1 Knapsack called *weakly* NP-Complete while TSP / 3-SAT are *strongly* NP-Complete?**
   0/1 Knapsack (and Partition) have a pseudo-polynomial DP algorithm $O(nW)$ (polynomial in the numeric value $W$, exponential in $\log W$ bit-length). Strongly NP-Complete problems remain NP-Complete even if all numbers in the input are bounded by a polynomial in $n$ (unary encoding).
5. **Why is code generation easy for expression trees but NP-Hard for expression DAGs?**
   In a tree, each subexpression has a single parent so optimal evaluation order can be decided independently bottom-up (Sethi–Ullman $O(n)$). In a DAG, shared common subexpressions create interdependent register lifetimes across branches, making minimum-spill evaluation / register allocation equivalent to NP-Hard scheduling and $k$-graph coloring.
