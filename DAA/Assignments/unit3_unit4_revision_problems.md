# DAA Unit 3 & Unit 4 — Solved Revision Problems & Exam Traces

Step-by-step worked numericals and reduction proofs from the Unit 3 & Unit 4 revision session. All Unit 3 numerical answers match the runnable verifiers in [`../Programs/`](../Programs/).

---

## Problem 1: 4-Queens State-Space Trace (Backtracking)

**Question:** Find all solutions for the 4-Queens problem ($n = 4$) using explicit constraints $x_i \in \{1, 2, 3, 4\}$ and bounding rule $x_j \neq x_k$ and $|x_j - x_k| \neq |j - k|$.

**Trace (1-indexed columns):**
- Try $x_1 = 1$:
  - $x_2 = 1$ (same col), $x_2 = 2$ (diag $|1-2|=|1-2|$) $\rightarrow$ pruned.
  - $x_2 = 3$: $x_3 \in \{1,2,3,4\}$ all conflict with $(1,1)$ or $(2,3)$ $\rightarrow$ dead end.
  - $x_2 = 4$: $x_3 = 2$ is valid $\rightarrow$ $x_4 \in \{1,2,3,4\}$ all conflict $\rightarrow$ dead end.
- Try $x_1 = 2$:
  - $x_2 = 4 \rightarrow x_3 = 1 \rightarrow x_4 = 3$ $\Rightarrow$ **Solution 1: `(2, 4, 1, 3)`**.
- Try $x_1 = 3$ (mirror of $x_1 = 2$):
  - $x_2 = 1 \rightarrow x_3 = 4 \rightarrow x_4 = 2$ $\Rightarrow$ **Solution 2: `(3, 1, 4, 2)`**.
- Try $x_1 = 4$ (mirror of $x_1 = 1$): all branches prune.

**Answer:** 2 distinct solutions: `(2, 4, 1, 3)` and `(3, 1, 4, 2)`.

---

## Problem 2: Sum of Subsets with Bounding Functions

**Question:** Given sorted weights $W = (5, 10, 12, 13, 15, 18)$ and target sum $m = 30$, find all subsets summing to $m$ using `SumOfSub(s, k, r)`.

**Initial State:** $s = 0$, $k = 1$, $r = 5+10+12+13+15+18 = 73$.
- Left child ($x_k = 1$, include $w_k$): valid only if $s + w_k \le 30$.
- Right child ($x_k = 0$, exclude $w_k$): valid only if $s + (r - w_k) \ge 30$.

**Solutions Found:**
1. $x = (1, 1, 0, 0, 1, 0) \Rightarrow \{5, 10, 15\} = 30$
2. $x = (1, 0, 1, 1, 0, 0) \Rightarrow \{5, 12, 13\} = 30$
3. $x = (0, 0, 1, 0, 0, 1) \Rightarrow \{12, 18\} = 30$

**Pruning Impact:** Bounded backtracking visits **46** state-space nodes vs. **127** nodes in an unpruned binary tree ($2^7 - 1$).

---

## Problem 3: 0/1 Knapsack via LC Branch & Bound

**Question:** Maximize profit for $n = 4$, capacity $M = 15$, with:
- $p = (10, 10, 12, 18)$
- $w = (2, 4, 6, 9)$

**Step 1 — Check $p_i / w_i$ order (already descending):**
$$5.0, \quad 2.5, \quad 2.0, \quad 2.0$$
Convert to minimization: $\text{obj} = -\sum p_i x_i$.
- $\hat{c}(x)$: negative fractional greedy profit from node $x$.
- $u(x)$: negative integer 0/1 greedy profit from node $x$.

**Step 2 — Root Node (Node 1):**
- Integer greedy: take items 1, 2, 3 ($w = 2+4+6 = 12 \le 15$, item 4 needs $9 > 3$) $\Rightarrow u(1) = -(10+10+12) = -32$. Global `upper = -32`.
- Fractional greedy: add $3/9$ of item 4 ($6$) $\Rightarrow \hat{c}(1) = -38$.

**Step 3 — Branch on Item 1 ($x_1 = 1$ vs. $x_1 = 0$):**
- $x_1 = 1$: $\hat{c} = -38$, $u = -32$ (live).
- $x_1 = 0$: remaining capacity $15$, items 2,3,4 have weights $4+6+9=19$; fractional takes $2,3$ + $5/9$ of $4 \Rightarrow \hat{c} = -(10+12+10) = -32$. Since $\hat{c} \ge \text{upper}$ ($-32 \ge -32$), **pruned**.

**Step 4 — Branch on Item 2 from $x_1=1$:**
- $x_1=1, x_2=1$ ($w=6$, rem $=9$): fractional takes $3$ + $3/9$ of $4$ ($\hat{c} = -(20+12+6) = -38$), integer $u = -32$.
- $x_1=1, x_2=0$ ($w=2$, rem $=13$): fractional takes $3,4$? ($6+9=15 > 13 \Rightarrow 6 + 7/9 \cdot 18 = 20$), $\hat{c} = -(10+12+14) = -36$, integer $u = -28$.

**Step 5 — Branch on Item 3 from $(1,1)$:**
- $(1,1,1)$: $w = 12$, rem $= 3$, fractional $\hat{c} = -38$? No: $u = -32$ (since item 4 cannot fit, leaf has $c = -32$).
- $(1,1,0)$: $w = 6$, rem $= 9 \rightarrow$ item 4 fits completely ($w = 6+9 = 15$)!
  - $\hat{c} = -38$, $u = -38 \Rightarrow$ update global **`upper = -38`**.

Since all other live nodes have $\hat{c} \ge -38$, search terminates.

**Optimal Solution:** $X = (1, 1, 0, 1)$, weight $= 15$, profit $= \mathbf{38}$.

---

## Problem 4: TSP via LC Branch & Bound (Reduced Cost Matrix)

**Question:** Find the minimum-cost tour starting at city `1` for:

$$
A = \begin{bmatrix}
\infty & 10 & 15 & 20 \\
5 & \infty & 9 & 10 \\
6 & 13 & \infty & 12 \\
8 & 8 & 9 & \infty
\end{bmatrix}
$$

**Step 1 — Root Reduction:**
- Subtract row mins $(10, 5, 6, 8)$ $\rightarrow$ sum $= 29$:
  $$\begin{bmatrix} \infty & 0 & 5 & 10 \\ 0 & \infty & 4 & 5 \\ 0 & 7 & \infty & 6 \\ 0 & 0 & 1 & \infty \end{bmatrix}$$
- Subtract col mins $(0, 0, 1, 5)$ $\rightarrow$ sum $= 6$:
  $$R_1 = \begin{bmatrix} \infty & 0 & 4 & 5 \\ 0 & \infty & 3 & 0 \\ 0 & 7 & \infty & 1 \\ 0 & 0 & 0 & \infty \end{bmatrix}, \quad \hat{c}(1) = 29 + 6 = \mathbf{35}$$

**Step 2 — Expand City `1`:**
- $1 \to 2$: $R_1[1][2] = 0$, set row $1 = \infty$, col $2 = \infty$, $B[2][1] = \infty$; reduction $r = 0 \Rightarrow \hat{c} = 35 + 0 + 0 = \mathbf{35}$.
- $1 \to 3$: $R_1[1][3] = 4$, set row $1 = \infty$, col $3 = \infty$, $B[3][1] = \infty$; row 3 needs $-1 \Rightarrow r = 1 \Rightarrow \hat{c} = 35 + 4 + 1 = 40$.
- $1 \to 4$: $R_1[1][4] = 5$, set row $1 = \infty$, col $4 = \infty$, $B[4][1] = \infty$; reduction $r = 0 \Rightarrow \hat{c} = 35 + 5 + 0 = 40$.

**Step 3 — Expand Least-Cost Node `1 -> 2` ($\hat{c} = 35$):**
- $1 \to 2 \to 3$: edge cost $3$, row 3 needs $-1 \Rightarrow \hat{c} = 35 + 3 + 1 = 39$.
- $1 \to 2 \to 4$: edge cost $0$, $r = 0 \Rightarrow \hat{c} = 35 + 0 + 0 = \mathbf{35}$.

**Step 4 — Expand `1 -> 2 -> 4` ($\hat{c} = 35$) to `3` and back to `1`:**
- Tour `1 -> 2 -> 4 -> 3 -> 1` has exact cost $10 + 10 + 9 + 6 = \mathbf{35}$.
- Remaining live bounds ($39, 40, 40$) are all $\ge 35$ and pruned.

**Optimal Tour:** `1 -> 2 -> 4 -> 3 -> 1`, minimum cost $= \mathbf{35}$.

---

## Problem 5: Quick NP-Completeness Proof Checklist (Unit 4)

To prove a decision problem $B$ is **NP-Complete** in an exam:

1. **Membership ($B \in \text{NP}$):**
   - State the polynomial-size **certificate** (e.g., subset of vertices $S$, truth assignment $\alpha$, tour $\pi$).
   - Show the **deterministic verifier** checks all constraints in $O(n^k)$ time.
2. **NP-Hardness ($A \le_p B$):**
   - Choose a known NPC problem $A$ (e.g., `SAT`, `3-SAT`, `Clique`, `UHC`, `Partition`).
   - Define the polynomial-time mapping $f(x)$ from instance $x$ of $A$ to instance $f(x)$ of $B$.
   - Prove **both directions** ($x \in A \iff f(x) \in B$) and confirm $|f(x)|$ and construction time are polynomial in $|x|$.

### Exam Pitfalls to Avoid
- Never reduce in the wrong direction ($B \le_p A$ does **not** prove $B$ is NP-Hard).
- Optimization TSP is **NP-Hard** (not in NP because it is not a decision problem); **TSP Decision** ("is there a tour of cost $\le k$?") is **NP-Complete**.
- **Eulerian Circuit** is in **P** ($O(V+E)$), whereas **Hamiltonian Cycle** is **NP-Complete**.
