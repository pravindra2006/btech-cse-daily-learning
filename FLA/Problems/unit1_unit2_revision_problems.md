# Formal Languages & Automata Theory: Unit 1 & Unit 2 — Solved Revision Problems

Worked step-by-step solutions for the highest-frequency Unit 1 and Unit 2 exam problems, matching the [Unit 1 & Unit 2 Revision Sheet](../Notes/unit1_unit2_revision_sheet.md) and verified by [unit1_unit2_revision_practice.py](../Automata/unit1_unit2_revision_practice.py).

---

## Problem 1 (Unit 1): Convert $\varepsilon$-NFA to Equivalent DFA

**Problem:** Convert the $\varepsilon$-NFA for `(a|b)*abb` (or the classic optional-prefix automaton below) into a DFA:
- States: $Q = \{q_0, q_1, q_2, q_3\}$, Start: $q_0$, Accepting: $F = \{q_3\}$
- Transitions:
  - $q_0 \xrightarrow{\varepsilon} q_1$, $\quad q_0 \xrightarrow{a} q_0$
  - $q_1 \xrightarrow{b} q_1$, $\quad q_1 \xrightarrow{a} q_2$
  - $q_2 \xrightarrow{b} q_3$

### Step 1: Compute $\varepsilon$-Closures
- $\text{ECLOSE}(q_0) = \{q_0, q_1\}$
- $\text{ECLOSE}(q_1) = \{q_1\}$
- $\text{ECLOSE}(q_2) = \{q_2\}$
- $\text{ECLOSE}(q_3) = \{q_3\}$

### Step 2: Subset Construction from $S_0 = \text{ECLOSE}(q_0) = \{q_0, q_1\}$
1. From $S_0 = \{q_0, q_1\}$:
   - On `a`: $\delta(S_0, a) = \{q_0, q_2\} \implies \text{ECLOSE}(\{q_0, q_2\}) = \{q_0, q_1, q_2\} = S_1$
   - On `b`: $\delta(S_0, b) = \{q_1\} \implies \text{ECLOSE}(\{q_1\}) = \{q_1\} = S_2$
2. From $S_1 = \{q_0, q_1, q_2\}$:
   - On `a`: $\delta(S_1, a) = \{q_0, q_2\} \implies S_1$
   - On `b`: $\delta(S_1, b) = \{q_1, q_3\} \implies S_3$
3. From $S_2 = \{q_1\}$:
   - On `a`: $\delta(S_2, a) = \{q_2\} \implies \{q_2\} = S_4$
   - On `b`: $\delta(S_2, b) = \{q_1\} \implies S_2$
4. From $S_3 = \{q_1, q_3\}$:
   - On `a`: $\delta(S_3, a) = \{q_2\} \implies S_4$
   - On `b`: $\delta(S_3, b) = \{q_1\} \implies S_2$
5. From $S_4 = \{q_2\}$:
   - On `a`: $\delta(S_4, a) = \emptyset$ (dead state $\emptyset$)
   - On `b`: $\delta(S_4, b) = \{q_3\} = S_5$
6. From $S_5 = \{q_3\}$:
   - On `a, b`: $\emptyset$ (dead state $\emptyset$, which loops to $\emptyset$ on `a, b`).

**Resulting DFA:**
- States: $\{S_0, S_1, S_2, S_3, S_4, S_5, \emptyset\}$, Start: $S_0$, Accepting: $\{S_3, S_5\}$ (those containing $q_3$).

---

## Problem 2 (Unit 1): Minimize a DFA Using Partition Refinement

**Problem:** Minimize the 6-state DFA over $\Sigma = \{0, 1\}$ with $q_0 = A$, $F = \{C, D, E\}$:

| State | On `0` | On `1` |
| :---: | :---: | :---: |
| $A$ (start) | $B$ | $C$ |
| $B$ | $A$ | $D$ |
| $C$ (final) | $E$ | $F$ |
| $D$ (final) | $E$ | $F$ |
| $E$ (final) | $E$ | $F$ |
| $F$ | $F$ | $F$ |

### Step 1: Reachability Check
All 6 states $\{A, B, C, D, E, F\}$ are reachable from $A$.

### Step 2: Partition Refinement
- **$\Pi_0$ (Final vs. Non-final):**
  $$G_1 = \{A, B, F\}, \qquad G_2 = \{C, D, E\}$$
- **$\Pi_1$ (Refine $G_1$ and $G_2$):**
  - Check $G_1 = \{A, B, F\}$:
    - $A \xrightarrow{0} B \in G_1,\ A \xrightarrow{1} C \in G_2$ $\implies$ signature $(G_1, G_2)$
    - $B \xrightarrow{0} A \in G_1,\ B \xrightarrow{1} D \in G_2$ $\implies$ signature $(G_1, G_2)$
    - $F \xrightarrow{0} F \in G_1,\ F \xrightarrow{1} F \in G_1$ $\implies$ signature $(G_1, G_1)$
    - So $F$ splits away from $\{A, B\}$!
  - Check $G_2 = \{C, D, E\}$:
    - All three go to $E \in G_2$ on `0` and $F \in G_1$ on `1` $\implies$ stay together.
  - Thus:
    $$\Pi_1 = \{\{A, B\},\ \{F\},\ \{C, D, E\}\}$$
- **$\Pi_2$ (Refine again):**
  - For $\{A, B\}$: $A \xrightarrow{0} B,\ B \xrightarrow{0} A$ (both in $\{A,B\}$); $A \xrightarrow{1} C,\ B \xrightarrow{1} D$ (both in $\{C,D,E\}$).
  - For $\{C, D, E\}$: all map to $E \in \{C,D,E\}$ on `0` and $F \in \{F\}$ on `1`.
  - Hence $\Pi_2 = \Pi_1$ — **converged!**

**Minimal DFA (3 states):** $[A, B]$ (start), $[C, D, E]$ (accepting), $[F]$ (dead state).

---

## Problem 3 (Unit 2): DFA to Regular Expression via Arden's Theorem

**Problem:** Find the Regular Expression for the 2-state DFA over $\Sigma = \{a, b\}$ accepting strings with an **even number of `a`s**:
- States: $q_0$ (start & accepting), $q_1$
- Transitions: $q_0 \xrightarrow{b} q_0,\ q_0 \xrightarrow{a} q_1,\ q_1 \xrightarrow{b} q_1,\ q_1 \xrightarrow{a} q_0$.

### Step 1: Write State Equations
$$q_0 = \varepsilon + q_0 b + q_1 a \qquad (1)$$
$$q_1 = q_0 a + q_1 b \qquad (2)$$

### Step 2: Apply Arden's Theorem to (2)
In $q_1 = (q_0 a) + q_1 (b)$, we have $\varepsilon \notin \{b\}$, so by Arden's Theorem ($R = Q + RP \implies R = QP^*$):
$$q_1 = q_0 a b^* \qquad (3)$$

### Step 3: Substitute (3) into (1) and Reapply Arden's Theorem
$$q_0 = \varepsilon + q_0 b + (q_0 a b^*) a = \varepsilon + q_0 (b + a b^* a)$$
Since $\varepsilon \notin L(b + a b^* a)$, apply Arden's Theorem ($Q = \varepsilon,\ P = b + a b^* a$):
$$q_0 = \varepsilon (b + a b^* a)^* = (b + a b^* a)^*$$

Since $F = \{q_0\}$, the Regular Expression is **$(b + a b^* a)^*$**.

---

## Problem 4 (Unit 1): Convert a Moore Machine to a Mealy Machine (and Check Outputs)

**Problem:** Convert the binary **mod-3 residue Moore machine** ($Q = \{r_0, r_1, r_2\}$, $\lambda(r_i) = i$, start $r_0$):
- $r_0 \xrightarrow{0} r_0,\ r_0 \xrightarrow{1} r_1$
- $r_1 \xrightarrow{0} r_2,\ r_1 \xrightarrow{1} r_0$
- $r_2 \xrightarrow{0} r_1,\ r_2 \xrightarrow{1} r_2$

**Solution (Mealy Machine):**
Keep states $\{r_0, r_1, r_2\}$ and push each target state's output onto the transition: $\lambda'(q, a) = \lambda_{\text{Moore}}(\delta(q, a))$:
- $r_0$: on `0` $\to r_0 / 0$, on `1` $\to r_1 / 1$
- $r_1$: on `0` $\to r_2 / 2$, on `1` $\to r_0 / 0$
- $r_2$: on `0` $\to r_1 / 1$, on `1` $\to r_2 / 2$

**Trace on `110` (binary $6$):**
- Moore outputs 4 symbols: `0` (initial $r_0$), `1` ($r_1$), `0` ($r_0$), `0` ($r_0$) $\to$ `0100` (final remainder `0`).
- Mealy outputs 3 symbols: `1`, `0`, `0` $\to$ `100` (final remainder `0`).

---

## Problem 5 (Unit 2): Prove $L = \{a^n b^n \mid n \ge 0\}$ is Not Regular (Pumping Lemma)

**Proof by Contradiction:**
1. Suppose $L$ is regular with pumping length $p \ge 1$.
2. Pick $z = a^p b^p \in L$. Clearly $|z| = 2p \ge p$.
3. By the Pumping Lemma, $z = uvw$ with $|uv| \le p$, $|v| \ge 1$, and $u v^i w \in L$ for all $i \ge 0$.
4. Because $|uv| \le p$ and the first $p$ characters of $z$ are all `a`s, $v$ consists **entirely of `a`s**: $v = a^k$ for some $k \ge 1$.
5. Pump with $i = 2$ (or $i = 0$):
   $$u v^2 w = a^{p + k} b^p.$$
   Since $k \ge 1$, $p + k \ne p$, so $u v^2 w \notin L$, contradicting the Pumping Lemma.
6. Therefore, $L = \{a^n b^n \mid n \ge 0\}$ is **not regular**.

---

## Problem 6 (Unit 2): Prove $L = \{a^q \mid q \text{ is prime}\}$ is Not Regular

**Proof by Contradiction:**
1. Suppose $L$ is regular with pumping length $p \ge 1$.
2. Pick any prime $q \ge p + 2$, and set $z = a^q \in L$ ($|z| = q \ge p$).
3. Write $z = uvw$ with $|uv| \le p$, $|v| \ge 1$, so $v = a^k$ where $1 \le k \le p$.
4. Choose $i = q + 1$:
   $$|u v^{q+1} w| = |uvw| + q|v| = q + qk = q(1 + k).$$
   Since $q \ge 3$ and $1 + k \ge 2$, the product $q(1 + k)$ is **composite**!
5. Hence $u v^{q+1} w \notin L$, contradicting the Pumping Lemma. Thus $\{a^q \mid q \text{ is prime}\}$ is **not regular**.
