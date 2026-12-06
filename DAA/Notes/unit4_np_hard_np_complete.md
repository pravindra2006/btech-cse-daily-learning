# Design and Analysis of Algorithms: Unit 4 — NP-Hard and NP-Complete Problems

Related links: [Unit 3 Notes (Backtracking & Branch and Bound)](./unit3_backtracking_branch_and_bound.md) | [Backtracking Demo Program](../Programs/unit3_backtracking_demo.py) | [Branch & Bound Demo Program](../Programs/unit3_branch_and_bound_demo.py)

---

## Syllabus Topics Covered

1. [Basic Concepts (P, NP, NP-Hard, NP-Complete & Reductions)](#1-basic-concepts)
2. [Cook's Theorem (Cook–Levin Theorem)](#2-cooks-theorem)
3. [NP-Hard Graph Problems](#3-np-hard-graph-problems)
4. [NP-Hard Scheduling Problems](#4-np-hard-scheduling-problems)
5. [NP-Hard Code Generation Problems](#5-np-hard-code-generation-problems)
6. [Some Simplified NP-Hard Problems](#6-some-simplified-np-hard-problems)

---

## 1. Basic Concepts

### 1.1 Tractable vs. Intractable Problems
- **Tractable Problem:** Solvable by a deterministic algorithm in **polynomial time** $O(n^k)$ for some constant $k$ (e.g., Sorting $O(n \log n)$, Dijkstra $O(E \log V)$, Matrix Chain Multiplication $O(n^3)$).
- **Intractable Problem:** No polynomial-time deterministic algorithm is known; best known algorithms take **exponential** or super-polynomial time ($O(2^n), O(n!)$), e.g., Traveling Salesperson, 0/1 Knapsack (in input bit-length), Graph Coloring.

### 1.2 Decision Problems vs. Optimization Problems
Complexity classes **P**, **NP**, and **NP-Complete** are formally defined for **Decision Problems** (problems whose output is strictly **`YES`** or **`NO`**).
- Every **Optimization Problem** can be converted into a **Decision Problem** by adding a threshold parameter $k$:
  - *Optimization:* "Find the minimum number of colors $\chi(G)$ to color graph $G$."
  - *Decision:* "Can graph $G$ be properly colored using at most $k$ colors?" (`YES` / `NO`).
- If the decision problem is hard, the optimization problem is at least as hard (because solving optimization immediately answers the decision query $\text{opt} \le k$).

### 1.3 Deterministic vs. Non-Deterministic Algorithms
- **Deterministic Algorithm:** Every operation has a **unique**, well-defined next step (ordinary sequential computer / Deterministic Turing Machine).
- **Non-Deterministic Algorithm:** Executes in two conceptual stages using three special primitives:
  1. `Choice(S)`: Arbitrarily selects an element from set $S$ (in $O(1)$ time, "magically" guessing the right choice if one exists).
  2. `Failure()`: Signals an unsuccessful computation path.
  3. `Success()`: Signals a successful termination (`YES` answer).

> **Example — Non-Deterministic Search for $x$ in array $A[1..n]$:**
> ```text
> Algorithm NSearch(A, n, x):
> j <- Choice(1..n)
> if A[j] = x then
>     write(j)
>     Success()
> else
>     Failure()
> ```
> **Time Complexity:** $O(1)$ non-deterministic time! (Whereas deterministic verification takes $O(n)$).

### 1.4 Complexity Classes: P, NP, NP-Hard, and NP-Complete

| Class | Full Name & Formal Definition | Key Property | Examples |
| :--- | :--- | :--- | :--- |
| **P** | **Polynomial Time:** Decision problems solvable by a **deterministic** algorithm in $O(n^k)$ time | Fast to **solve** | Binary Search, MST, Shortest Path, 2-SAT, Eulerian Circuit |
| **NP** | **Non-deterministic Polynomial Time:** Decision problems solvable by a **non-deterministic** algorithm in $O(n^k)$ time (equivalently: a `YES` certificate can be **verified** deterministically in polynomial time) | Fast to **verify** a given solution | SAT, 3-SAT, Clique, Vertex Cover, Hamiltonian Cycle, Subset Sum |
| **co-NP** | Complement of NP: Decision problems where a **`NO`** instance has a polynomial-time verifiable certificate | Complements of NP problems | TAUTOLOGY, Unsatisfiability (UNSAT) |
| **NP-Hard** | Problem $H$ such that **every problem $L \in \text{NP}$ reduces to $H$** in polynomial time ($L \le_p H$ or $L \le_T H$). **$H$ need NOT be in NP** (need not even be a decision problem or decidable!) | At least as hard as the hardest problems in NP | Optimization TSP, 0/1 Knapsack Opt, **Halting Problem** (undecidable!) |
| **NP-Complete (NPC)** | Decision problem $C$ such that: (1) **$C \in \text{NP}$**, and (2) **$C$ is NP-Hard** | The **hardest problems inside NP** | SAT, 3-SAT, Clique, Vertex Cover, Hamiltonian Cycle, Graph 3-Coloring, Partition |

```mermaid
flowchart LR
    subgraph Assume["Assuming P != NP"]
        P["P (Solvable in Poly-time)"]
        NP["NP (Verifiable in Poly-time)"]
        NPC["NP-Complete (NP ∩ NP-Hard)"]
        NPH["NP-Hard (Includes Optimization & Undecidable Problems)"]
    end
    P -.->|"P ⊆ NP"| NP
    NPC -.->|"NPC ⊆ NP"| NP
    NPC -.->|"NPC ⊆ NP-Hard"| NPH
```

- **Fundamental Open Question ($\text{P} \stackrel{?}{=} \text{NP}$):**
  - Clearly $\text{P} \subseteq \text{NP}$ (every deterministically solvable problem can ignore `Choice` and verify itself).
  - If **any single NP-Complete problem** is ever solved in deterministic polynomial time, then **$\text{P} = \text{NP}$** (every problem in NP becomes solvable in polynomial time!).

### 1.5 Polynomial-Time Reductions ($\le_p$)
A decision problem $L_1$ is **polynomial-time reducible** to $L_2$ (written $L_1 \le_p L_2$) if there exists a polynomial-time computable function $f$ such that for every input $x$:
$$x \in L_1 \iff f(x) \in L_2$$

- **Turing Reduction ($L_1 \propto L_2$ / $L_1 \le_T L_2$):** $L_1$ can be solved in polynomial time using an **oracle (subroutine)** for $L_2$ (used by Horowitz & Sahni for general NP-hard reductions including optimization problems).
- **Transitivity:** If $L_1 \le_p L_2$ and $L_2 \le_p L_3$, then **$L_1 \le_p L_3$**.
- **How to Prove a Problem $B$ is NP-Complete:**
  1. Show **$B \in \text{NP}$** (guess a certificate in `Choice` and verify it in polynomial time).
  2. Pick a known NP-Complete problem $A$ and construct a polynomial-time reduction **$A \le_p B$** (note the direction: reduce **known hard problem $\to$ new problem**!).

---

## 2. Cook's Theorem

### Statement (Cook–Levin Theorem, 1971)
**Boolean Satisfiability (SAT) is NP-Complete:**
$$\text{SAT} \in \text{P} \iff \text{P} = \text{NP}$$

### Problem Definition: SAT
Given a Boolean formula $F(x_1, x_2, \dots, x_n)$ in Conjunctive Normal Form (CNF) — a conjunction ($\land$) of clauses, where each clause is a disjunction ($\lor$) of literals ($x_i$ or $\bar{x}_i$) — does there exist a truth assignment making $F = \text{TRUE}$?

### Why Cook's Theorem Matters
Before Stephen Cook (and independently Leonid Levin), proving a problem NP-Hard required showing *every* problem in NP reduced to it directly. Cook proved SAT is the **universal root** of NP-Completeness, enabling the entire reduction chain:

$$\text{Any } L \in \text{NP} \xrightarrow{\text{Cook}} \text{SAT} \le_p \text{3-SAT} \le_p \text{Clique} \le_p \text{Vertex Cover} \le_p \text{Hamiltonian Cycle} \le_p \text{TSP}$$

### Proof Idea (Encoding an Arbitrary NDTM into CNF)
1. **Part 1 ($\text{SAT} \in \text{NP}$):**
   Non-deterministically guess truth values `Choice({TRUE, FALSE})` for $x_1, \dots, x_n$, then evaluate all clauses in $O(|F|)$ deterministic time. Hence $\text{SAT} \in \text{NP}$.

2. **Part 2 (SAT is NP-Hard — Every $L \in \text{NP}$ reduces to SAT):**
   Let $L \in \text{NP}$. By definition, there exists a Non-Deterministic Turing Machine (NDTM) $M$ that decides $x \in L$ in at most $p(n)$ steps ($n = |x|$, $p$ is a polynomial).
   - Over $p(n)$ steps, $M$ can visit at most $p(n)$ tape cells.
   - Represent the entire computation of $M$ on input $x$ as a **$p(n) \times p(n)$ tableau** (grid of tape cells across time steps $t = 0, 1, \dots, p(n)$).
   - Define Boolean variables $Q_{t, q}$ (machine is in state $q$ at time $t$), $H_{t, i}$ (tape head is at cell $i$ at time $t$), and $S_{t, i, \sigma}$ (cell $i$ holds symbol $\sigma$ at time $t$).
   - Construct a polynomial-size CNF formula $\Phi = \Phi_{\text{cell}} \land \Phi_{\text{start}} \land \Phi_{\text{move}} \land \Phi_{\text{accept}}$ enforcing:
     1. **Cell clauses ($\Phi_{\text{cell}}$):** Every cell contains exactly one symbol at every step $t$; head is at one position; machine is in one state.
     2. **Start clauses ($\Phi_{\text{start}}$):** Row $t=0$ encodes initial state $q_0$, head at cell $1$, and input string $x$ on the tape.
     3. **Move / Transition clauses ($\Phi_{\text{move}}$):** Every $2 \times 3$ window between row $t$ and row $t+1$ obeys a valid transition rule $\delta$ of $M$.
     4. **Accepting clauses ($\Phi_{\text{accept}}$):** At least one row contains the accepting state $q_{\text{accept}}$.
   - **Equivalence:** $M$ accepts $x$ in $\le p(n)$ steps $\iff$ a valid accepting tableau exists $\iff \Phi$ is satisfiable.
   - **Reduction Time:** $O(p(n)^2 \log p(n))$ or $O(p(n)^3)$ — strictly **polynomial** in $n$. Therefore $L \le_p \text{SAT}$ for all $L \in \text{NP}$.

---

## 3. NP-Hard Graph Problems

Horowitz & Sahni establish NP-Completeness / NP-Hardness for fundamental graph problems via a classic reduction chain starting from **CNF-SAT / 3-SAT**:

```mermaid
flowchart LR
    SAT["SAT / 3-SAT"] --> CDP["Clique Decision Problem (CDP)"]
    CDP --> NCDP["Node Cover (Vertex Cover) Decision Problem"]
    SAT --> CNDP["Chromatic Number (3-Coloring)"]
    SAT --> DHC["Directed Hamiltonian Cycle (DHC)"]
    DHC --> UHC["Undirected Hamiltonian Cycle (UHC)"]
    UHC --> TSP["Traveling Salesperson Decision Problem (TSP)"]
```

### 3.1 Clique Decision Problem (CDP) & Max Clique
- **Definition:** A **clique** in an undirected graph $G = (V, E)$ is a complete subgraph (every pair of vertices in the subset is connected by an edge).
  - **CDP:** Does $G$ contain a clique of size $\ge k$? (**NP-Complete**).
  - **Max Clique (Optimization):** Find the largest clique in $G$ (**NP-Hard**).
- **Reduction ($\text{CNF-SAT} \le_p \text{CDP}$):**
  Given CNF formula $F = C_1 \land C_2 \land \dots \land C_k$ with $k$ clauses:
  1. For every literal $l_{i, r}$ in clause $C_i$, create a vertex $v_{i, r}$.
  2. Add an edge between $v_{i, r}$ and $v_{j, s}$ iff:
     - They belong to **different clauses** ($i \neq j$), AND
     - They are **not complementary literals** ($l_{i, r} \neq \overline{l_{j, s}}$, i.e., compatible).
  3. **Result:** $F$ is satisfiable $\iff$ we can pick one compatible literal per clause $\iff G$ has a **clique of size $k$**.

### 3.2 Node Cover (Vertex Cover) Decision Problem (NCDP)
- **Definition:** A **node cover (vertex cover)** of $G = (V, E)$ is a subset $S \subseteq V$ such that every edge $(u, v) \in E$ has at least one endpoint in $S$.
  - **NCDP:** Does $G$ have a node cover of size $\le k$? (**NP-Complete**).
- **Reduction ($\text{CDP} \le_p \text{NCDP}$):**
  Given $(G, k)$ for Clique, construct the **complement graph** $\bar{G} = (V, \bar{E})$ where $(u, v) \in \bar{E} \iff (u, v) \notin E$ ($u \neq v$).
  - Key Lemma: $K \subseteq V$ is a **clique** of size $k$ in $G$ $\iff$ $K$ is an **independent set** in $\bar{G}$ $\iff$ **$V - K$ is a vertex cover of size $|V| - k$ in $\bar{G}$**.
  - Hence $(G, k) \in \text{CDP} \iff (\bar{G}, |V| - k) \in \text{NCDP}$.

### 3.3 Chromatic Number Decision Problem (CNDP)
- **Definition:** Can graph $G = (V, E)$ be colored with at most $k$ colors so no adjacent vertices share a color?
  - $k = 2$: Solvable in $O(V + E)$ via BFS/DFS (Bipartite check $\in \text{P}$).
  - **$k \ge 3$ (3-Coloring / CNDP):** **NP-Complete** (proven by reducing 3-SAT $\le_p$ 3-Coloring using a triangle palette `{True, False, Base}` and OR-gadget subgraphs for each clause).

### 3.4 Hamiltonian Cycle (DHC / UHC) & Traveling Salesperson Problem (TSP)
- **Directed Hamiltonian Cycle (DHC):** Does directed graph $G$ have a simple cycle visiting all $|V|$ vertices? (**NP-Complete**, reduced from 3-SAT using variable-choice gadgets and clause-verification gadgets).
- **Undirected Hamiltonian Cycle (UHC):** Reduce $\text{DHC} \le_p \text{UHC}$ by splitting each directed vertex $v$ into a 3-vertex path `v_in - v_mid - v_out`.
- **Traveling Salesperson Decision Problem (TSP):** Given complete weighted graph $G$ with edge costs and budget $B$, is there a tour of total cost $\le B$?
  - **Reduction ($\text{UHC} \le_p \text{TSP}$):** Given $G = (V, E)$, create complete graph $K_{|V|}$ with edge weights:
    $$w(u, v) = \begin{cases} 1 & \text{if } (u, v) \in E \\ 2 & \text{if } (u, v) \notin E \end{cases}$$
    Set budget $B = |V|$. A tour of cost $\le |V|$ exists iff every edge in the tour has weight $1$, i.e., iff $G$ has a Hamiltonian cycle!

---

## 4. NP-Hard Scheduling Problems

Many real-world CPU/task scheduling problems become NP-Hard as soon as arbitrary processing times, multiple machines, or general precedence constraints are introduced.

### 4.1 Scheduling Identical Processors ($P \parallel C_{\max}$)
- **Problem:** Given $m$ identical processors $P_1, \dots, P_m$ and $n$ independent jobs with processing times $t_1, t_2, \dots, t_n$, assign jobs to processors (non-preemptive) to **minimize the finish time (makespan)** $C_{\max}$.
- **NP-Hardness Proof (even for $m = 2$ processors!):**
  Reduce **Partition** $\le_p$ **2-Processor Makespan Scheduling**:
  - Given Partition instance $A = \{a_1, \dots, a_n\}$ with sum $S = \sum a_i$:
    Create $n$ jobs with times $t_i = a_i$ on $m = 2$ processors, with deadline/makespan target $D = S / 2$.
  - Both processors finish by time $S / 2$ $\iff$ each processor receives total load **exactly $S/2$** $\iff$ $A$ can be partitioned into two equal-sum subsets!
  - Since Partition is NP-Complete, Scheduling Identical Processors is **NP-Hard** (even for just 2 processors!).

### 4.2 Flow Shop Scheduling ($F_m \parallel C_{\max}$)
- **Model:** $n$ jobs must each pass through $m$ machines in the **exact same machine order** $M_1 \to M_2 \to \dots \to M_m$, where job $i$ takes time $t_{i, j}$ on machine $M_j$.
- **Complexity:**
  - $m = 2$ machines ($F_2 \parallel C_{\max}$): Solvable in **$O(n \log n)$** polynomial time via **Johnson's Algorithm**.
  - **$m \ge 3$ machines ($F_3 \parallel C_{\max}$):** **NP-Hard** (by reduction from Partition / 3-Partition).

### 4.3 Job Shop Scheduling ($J_m \parallel C_{\max}$)
- **Model:** Each job $i$ has its **own arbitrary sequence** of machine operations (unlike Flow Shop).
- **Complexity:** Already **NP-Hard** for **$m = 2$** machines with $\ge 3$ operations per job, and strongly NP-Hard in general.

### 4.4 Scheduling with Deadlines, Profits & Precedence Constraints
- **Unit-time jobs with deadlines & profits ($1 \mid p_j = 1 \mid \sum w_j U_j$):** Polynomial time $O(n \log n)$ via Greedy Disjoint-Set (studied in Greedy Unit 2).
- **Arbitrary processing times with deadlines & profits ($1 \mid \mid \sum w_j U_j$):** **NP-Hard** (reduces from 0/1 Knapsack / Subset Sum).
- **Unit-time jobs with arbitrary precedence DAG on $m$ processors ($P \mid \text{prec}, p_j = 1 \mid C_{\max}$):** **NP-Hard** when $m$ is part of the input (reduces from Clique).

---

## 5. NP-Hard Code Generation Problems

Compiler back-ends convert intermediate representation (IR) expressions into optimal machine instructions using finite CPU registers.

### 5.1 Expression Trees vs. Expression DAGs (Common Subexpressions)
- **Tree Expressions (No Common Subexpressions):**
  If an arithmetic expression is a binary tree (every subexpression used once), the **Sethi–Ullman Algorithm (1970)** computes the exact minimum number of registers and optimal instruction sequence in **$O(n)$ linear time**.
- **DAG Expressions (With Common Subexpressions):**
  Real programs reuse subexpressions (e.g., `t1 = a + b; x = t1 * c; y = t1 - d;`), forming a **Directed Acyclic Graph (DAG)**.
  When optimizing a DAG on a machine with $k$ registers (or minimizing registers / `STORE` spills):
  **Optimal Code Generation for DAGs is NP-Hard** (Bruno & Sethi, 1976; Aho, Johnson & Ullman).

### 5.2 Why Code Generation with Common Subexpressions is NP-Hard
1. **Evaluation Order Interdependence:** Recomputing a common subexpression vs. keeping its value alive in a register across multiple consumers trades off CPU instructions against register pressure.
2. **Register Allocation / Minimum Spill Problem:**
   Given a DAG $D$ and $k$ registers, deciding whether $D$ can be evaluated using **no `STORE` instructions (0 spills)** or minimum total instruction cost is **NP-Complete**, proven by polynomial-time reduction from **3-SAT** or **Feedback Vertex Set / Vertex Cover**.
   - **Reduction Sketch (from 3-SAT):** Each Boolean variable $x_i$ is modeled by a shared subexpression pair $(x_i, \bar{x}_i)$ whose evaluation order forces one to stay in a register while the other is recomputed/spilled; clause gadgets force at least one literal per clause to remain valid without exceeding $k$ register slots.
3. **Register Allocation via Graph Coloring (Chaitin's Algorithm):**
   Live ranges of program variables form an **Interference Graph** (edge between $u, v$ iff both variables are live simultaneously). Assigning $k$ CPU registers without spilling is **equivalent to $k$-Coloring the interference graph** — which is **NP-Complete** for $k \ge 3$!
4. **Instruction Scheduling on Pipelined / Parallel Processors:**
   Ordering basic-block DAG instructions to minimize total clock cycles under functional-unit and latency constraints is also **NP-Hard**.

> **Practical Compiler Takeaway:** Because optimal DAG code generation and graph-coloring register allocation are NP-Hard, compilers like GCC and LLVM use **polynomial-time heuristics** (e.g., list scheduling, Chaitin–Briggs greedy graph coloring with spill-cost heuristics, linear scan register allocation).

---

## 6. Some Simplified NP-Hard Problems

Often, restricting a hard problem's parameters makes it easy (in P)—yet surprisingly small restrictions remain **NP-Complete / NP-Hard**! These "simplified" problems are invaluable as cleaner starting points for NP-completeness reductions.

### 6.1 Key Simplified NP-Hard Problems & Polynomial Boundaries

| Problem | Simplified NP-Hard Version | Easy (Polynomial-Time) Counterpart |
| :--- | :--- | :--- |
| **Boolean Satisfiability** | **3-SAT** (every clause has $\le 3$ literals) | **2-SAT** (every clause has $\le 2$ literals $\implies O(V+E)$ via SCC!) |
| **Graph Coloring** | **3-Coloring** (even on **planar** graphs with max degree 4!) | **2-Coloring** (Bipartite check $\implies O(V+E)$ via BFS) |
| **Matching** | **3-Dimensional Matching (3DM)** (triples from $X \times Y \times Z$) | **2D Bipartite Matching** (pairs from $X \times Y \implies O(\sqrt{V}E)$) |
| **Partition / Subset Sum** | **Partition** (split integers into 2 equal sums) & **Subset Sum** | **Unary-encoded** weights (Pseudo-polynomial DP $O(n \cdot S)$) |
| **SAT on Planar Graphs** | **Planar 3-SAT** (variable-clause graph is planar) | **Planar Max-Cut** ($O(n^{3/2} \log n)$) |
| **Vertex Cover** | **Planar Vertex Cover** (even on cubic/degree-3 planar graphs) | **Vertex Cover on Trees / Bipartite Graphs** (König's theorem $\in \text{P}$) |
| **Integer Programming** | **0/1 Integer Linear Programming (0/1 ILP)** | **Linear Programming (LP)** over $\mathbb{R}$ (Interior-point / Ellipsoid $\in \text{P}$) |
| **Set Selection** | **Exact Cover / Minimum Set Cover** | **Set Cover with sets of size $\le 2$** (reduces to Edge Cover $\in \text{P}$) |

### 6.2 Classic Examples Explained

1. **3-SAT (Satisfiability with $\le 3$ Literals/Clause):**
   - **Reduction ($\text{SAT} \le_p \text{3-SAT}$):**
     - Clause of length 1: $(a) \to (a \lor y_1 \lor y_2) \land (a \lor y_1 \lor \bar{y}_2) \land (a \lor \bar{y}_1 \lor y_2) \land (a \lor \bar{y}_1 \lor \bar{y}_2)$.
     - Clause of length 2: $(a \lor b) \to (a \lor b \lor y) \land (a \lor b \lor \bar{y})$.
     - Clause of length $k \ge 4$: $(l_1 \lor l_2 \lor \dots \lor l_k)$ split using $k-3$ fresh variables $z_1, \dots, z_{k-3}$:
       $$(l_1 \lor l_2 \lor z_1) \land (\bar{z}_1 \lor l_3 \lor z_2) \land \dots \land (\bar{z}_{k-3} \lor l_{k-1} \lor l_k)$$
   - Because 3-SAT is strictly simpler than general SAT yet still NP-Complete, almost all modern reductions start from 3-SAT.

2. **Partition Problem:**
   - Given positive integers $S = \{a_1, \dots, a_n\}$, is there $I \subseteq \{1..n\}$ such that $\sum_{i \in I} a_i = \sum_{j \notin I} a_j$?
   - **Pseudo-polynomial note:** Partition has an $O(n \cdot \sum a_i)$ DP algorithm, which is **weakly NP-Complete** (exponential in the **bit-length** $\log(\sum a_i)$ of the input, not in numeric value).

3. **Halting Problem (NP-Hard, NOT NP-Complete):**
   - Given Turing machine $M$ and input $w$, does $M$ halt on $w$?
   - Any problem $L \in \text{NP}$ can be Turing-reduced to the Halting Problem (construct a machine that loops over all certificates and halts iff a valid certificate exists; ask the Halting oracle).
   - Thus Halting is **NP-Hard**, yet **undecidable** (so $\notin \text{NP}$ and hence **not NP-Complete**). This is the textbook proof that $\text{NPC} \subsetneq \text{NP-Hard}$!

---

## Quick Exam Revision Summary

| Concept | Key Fact to Remember |
| :--- | :--- |
| **$\text{P} \subseteq \text{NP}$** | Every problem solvable in poly-time is also verifiable in poly-time |
| **Cook's Theorem** | SAT is NP-Complete; proved via polynomial-size NDTM tableau $\to$ CNF formula |
| **Direction of Reduction** | To prove $B$ is NP-Hard, reduce **Known NP-Hard $A \le_p B$** (NEVER $B \le_p A$!) |
| **NP-Hard $\neq$ NP-Complete** | NP-Complete = $\text{NP} \cap \text{NP-Hard}$; Halting & Optimization TSP are NP-Hard but not in NP |
| **Weakly vs Strongly NP-Hard** | Partition/0-1 Knapsack allow pseudo-poly DP; TSP/3-SAT/Clique remain hard even with small numbers |
