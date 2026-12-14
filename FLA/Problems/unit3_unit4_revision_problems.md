# Formal Languages & Automata Theory: Unit 3 & Unit 4 — Solved Revision Problems

Worked step-by-step solutions for the highest-frequency Unit 3 and Unit 4 exam problems, matching the [Unit 3 & Unit 4 Revision Sheet](../Notes/unit3_unit4_revision_sheet.md) and verified by [unit3_unit4_revision_practice.py](../Automata/unit3_unit4_revision_practice.py).

---

## Problem 1 (Unit 3): Simplify CFG & Convert to Chomsky Normal Form (CNF)

**Problem:** Convert the following CFG into Chomsky Normal Form (CNF):
$$S \to ASB \mid \varepsilon, \qquad A \to aAS \mid a, \qquad B \to SbS \mid A \mid bb$$

### Step 1: Eliminate $\varepsilon$-Productions
- Nullable variables: $S \to \varepsilon \implies S \in \text{Nullable}$. Neither $A$ nor $B$ can derive $\varepsilon$ because every production of $A$ contains `a`, and every production of $B$ contains `b` or `A`. So $\text{Nullable} = \{S\}$.
- Replace nullable occurrences of $S$ (keep/omit combinations) and remove $S \to \varepsilon$:
  - $S \to ASB \mid AB$
  - $A \to aAS \mid aA \mid a$
  - $B \to SbS \mid Sb \mid bS \mid b \mid A \mid bb$
  *(Note: $\varepsilon \in L(G)$ originally, so if $\varepsilon$ must be retained, add $S_0 \to S \mid \varepsilon$.)*

### Step 2: Eliminate Unit Productions
- Only unit production is $B \to A$.
- Non-unit productions of $A$ are $A \to aAS \mid aA \mid a$.
- Replace $B \to A$ with $B \to aAS \mid aA \mid a$:
  - $S \to ASB \mid AB$
  - $A \to aAS \mid aA \mid a$
  - $B \to SbS \mid Sb \mid bS \mid b \mid aAS \mid aA \mid a \mid bb$

### Step 3: Eliminate Useless Symbols
- Generating: $A \Rightarrow a$, $B \Rightarrow b$, $S \Rightarrow AB \Rightarrow ab$. All variables $\{S, A, B\}$ are generating.
- Reachable from $S$: $S$ reaches $A, B$. All variables are reachable.

### Step 4: Convert to CNF ($X \to YZ$ or $X \to t$)
1. Introduce terminal proxies $C_a \to a$ and $C_b \to b$:
   - $S \to ASB \mid AB$
   - $A \to C_a A S \mid C_a A \mid a$
   - $B \to S C_b S \mid S C_b \mid C_b S \mid b \mid C_a A S \mid C_a A \mid a \mid C_b C_b$
2. Break RHS of length $3$ into binary rules using helper variables $D_1 \to SB$, $D_2 \to AS$, $D_3 \to C_b S$:
   - $S \to A D_1 \mid AB$
   - $A \to C_a D_2 \mid C_a A \mid a$
   - $B \to S D_3 \mid S C_b \mid C_b S \mid b \mid C_a D_2 \mid C_a A \mid a \mid C_b C_b$
   - $C_a \to a,\quad C_b \to b,\quad D_1 \to SB,\quad D_2 \to AS,\quad D_3 \to C_b S$

Every rule now has the form $X \to YZ$ or $X \to t$.

---

## Problem 2 (Unit 3): Left-Recursion Elimination & GNF Conversion Idea

**Problem:** Eliminate immediate left recursion from $A \to Aab \mid Ac \mid b \mid d$.

**Solution:**
- Group left-recursive alternatives ($\alpha_1 = ab,\ \alpha_2 = c$) and non-left-recursive alternatives ($\beta_1 = b,\ \beta_2 = d$).
- Apply $A \to \beta A'$ and $A' \to \alpha A' \mid \varepsilon$:
  $$A \to bA' \mid dA' \mid b \mid d$$
  $$A' \to abA' \mid cA' \mid ab \mid c$$
  *(Writing without $\varepsilon$ keeps the grammar $\varepsilon$-free and already nearly in GNF; substituting $A \to bA'$ into any remaining variable-headed productions completes GNF.)*

---

## Problem 3 (Unit 3): PDA for $L = \{a^n b^{2n} \mid n \ge 1\}$ + Trace

**Idea:** For every `a` read, push **two** `A`s (or push one `a` and pop it once per *two* `b`s using two states). Using two states for `b` is super clean and deterministic!

- **7-Tuple:** $M = (\{q_0, q_1, q_2, q_f\}, \{a, b\}, \{a, Z_0\}, \delta, q_0, Z_0, \{q_f\})$
- **Transitions:**
  1. $\delta(q_0, a, Z_0) = \{(q_0, aZ_0)\}$ and $\delta(q_0, a, a) = \{(q_0, aa)\}$ *(push one `a` per input `a`)*
  2. $\delta(q_0, b, a) = \{(q_1, a)\}$ *(1st `b` of a pair — keep `a` on stack, move to $q_1$)*
  3. $\delta(q_1, b, a) = \{(q_2, \varepsilon)\}$ *(2nd `b` of a pair — pop one `a`, move to $q_2$)*
  4. $\delta(q_2, b, a) = \{(q_1, a)\}$ *(start next `b`-pair)*
  5. $\delta(q_2, \varepsilon, Z_0) = \{(q_f, Z_0)\}$ *(accept when stack hits $Z_0$)*

- **Trace on $w = \texttt{aabbbb}$ ($n = 2$):**
  $$(q_0, aabbbb, Z_0) \vdash (q_0, abbbb, aZ_0) \vdash (q_0, bbbb, aaZ_0) \vdash (q_1, bbb, aaZ_0) \vdash (q_2, bb, aZ_0) \vdash (q_1, b, aZ_0) \vdash (q_2, \varepsilon, Z_0) \vdash (q_f, \varepsilon, Z_0) \quad \text{Accepted!}$$

---

## Problem 4 (Unit 3): Prove $L = \{a^n b^n c^n \mid n \ge 1\}$ is NOT Context-Free

**Proof by Contradiction (CFL Pumping Lemma):**
1. Assume $L$ is a CFL with pumping length $p \ge 1$.
2. Choose $z = a^p b^p c^p \in L$. Clearly $|z| = 3p \ge p$.
3. By the Pumping Lemma, $z = uvwxy$ with $|vwx| \le p$ and $|vx| \ge 1$.
4. Since $|vwx| \le p$, the substring $vwx$ **cannot contain both `a` and `c`** (there are $p$ `b`'s separating them):
   - **Case 1:** $vwx$ contains only `a`'s and/or `b`'s (no `c`'s). Pump $i = 2$: $u v^2 w x^2 y$ increases the total count of `a`'s and/or `b`'s while `c`'s stay at $p$, so $\#a, \#b, \#c$ cannot all equal $p \implies z' \notin L$.
   - **Case 2:** $vwx$ contains only `b`'s and/or `c`'s (no `a`'s). Pump $i = 2$: total `b`'s and/or `c`'s exceed $p$ while `#a = p` $\implies z' \notin L$.
5. Both cases contradict $uv^i w x^i y \in L$. Therefore, $L$ is **not a CFL**.

---

## Problem 5 (Unit 4): Turing Machine for $L = \{a^n b^n c^n \mid n \ge 1\}$

**Strategy:** Repeatedly cross off one `a` $\to$ `X`, scan right to cross off one `b` $\to$ `Y`, scan right to cross off one `c` $\to$ `Z`, then rewind left back to the next unmarked `a`. When no `a` remains, verify all `b`s and `c`s have already been crossed off.

- **States:**
  - $q_0$: Start / look for next `a`. If `a` $\to$ write `X`, `R` to $q_1$. If `Y` $\to$ skip `Y`s (`R` to $q_4$ to verify nothing uncrossed remains).
  - $q_1$: Scan right over `a`, `Y` until first `b` $\to$ write `Y`, `R` to $q_2$.
  - $q_2$: Scan right over `b`, `Z` until first `c` $\to$ write `Z`, `L` to $q_3$.
  - $q_3$: Rewind left over `Z`, `b`, `Y`, `a` until hitting `X` $\to$ keep `X`, `R` to $q_0$.
  - $q_4$: Verify remaining tape has only `Y` and `Z` until blank `B` $\to$ halt in $q_{\text{accept}}$.

- **Trace on `aabbcc`:**
  `q0: aabbcc` $\to$ `Xabbcc` $\to$ `XaYbcc` $\to$ `XaYbZc` $\to$ rewind to `X(q0)aYbZc` $\to$ `XXYbZc` $\to$ `XXYYZc` $\to$ `XXYYZZ` $\to$ rewind $\to$ `X(q0)YYZZ` $\to$ `q4` scans `Y,Y,Z,Z,B` $\to$ **Accept**.

---

## Problem 6 (Unit 4): Rice's Theorem & PCP Check

1. **Rice's Theorem Classification:**
   - *"Does $L(M)$ contain at least 2 strings?"* $\to$ **Undecidable** (non-trivial semantic property of $L(M)$: $\Sigma^*$ has it, $\emptyset$ does not).
   - *"Does $M$ halt within 100 steps on input $\varepsilon$?"* $\to$ **Decidable** (bounded simulation of 100 steps always terminates; depends on $M$'s execution/structure, not $L(M)$ alone).
2. **Post Correspondence Problem (PCP) Example:**
   Given $A = (\texttt{b}, \texttt{babbb}, \texttt{ba})$ and $B = (\texttt{bbb}, \texttt{ba}, \texttt{a})$ (indices 1, 2, 3):
   - Try sequence $(2, 1, 1, 3)$:
     - $A$: `babbb` + `b` + `b` + `ba` = **`babbbbbba`**
     - $B$: `ba` + `bbb` + `bbb` + `a` = **`babbbbbba`**
   - Both concatenations match! (Verified in `unit3_unit4_revision_practice.py`.)
