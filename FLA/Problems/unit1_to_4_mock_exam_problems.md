# Formal Languages & Automata Theory: Unit 1–4 Mock Exam Solved Problems

Fresh worked solutions spanning all four units for end-semester revision, complementing the earlier unit-pair sets and verified by [unit1_to_4_revision_verifier.py](../Automata/unit1_to_4_revision_verifier.py).

- Consolidated Reference: [unit1_to_4_full_revision_summary.md](../Notes/unit1_to_4_full_revision_summary.md)

---

## Problem 1 (Unit 1): DFA Minimization with Unreachable State + Myhill–Nerode Proof

**Part A:** Minimize the 6-state DFA over $\Sigma = \{0, 1\}$ with start state $q_0$, accepting states $F = \{q_2, q_4\}$, and transition table:

| State | On `0` | On `1` |
| :--- | :---: | :---: |
| $q_0$ (start) | $q_1$ | $q_3$ |
| $q_1$ | $q_2$ | $q_3$ |
| $q_2$ (final) | $q_2$ | $q_4$ |
| $q_3$ | $q_1$ | $q_3$ |
| $q_4$ (final) | $q_4$ | $q_2$ |
| $q_5$ *(unreachable)* | $q_5$ | $q_4$ |

1. **Step 0 — Prune Unreachable States:** BFS from $q_0$ visits $\{q_0, q_1, q_3, q_2, q_4\}$. State **$q_5$ is unreachable** and must be removed first!
2. **$\Pi_0$:** $\{q_0, q_1, q_3\}$ and $\{q_2, q_4\}$.
3. **$\Pi_1$:**
   - $q_0 \xrightarrow{0} q_1$ (non-final), $q_0 \xrightarrow{1} q_3$ (non-final) $\implies (N, N)$
   - $q_3 \xrightarrow{0} q_1$ (non-final), $q_3 \xrightarrow{1} q_3$ (non-final) $\implies (N, N)$
   - $q_1 \xrightarrow{0} q_2$ (**final**), $q_1 \xrightarrow{1} q_3$ (non-final) $\implies (F, N)$ — **$q_1$ splits!**
   - In $\{q_2, q_4\}$: both go to $\{q_2, q_4\}$ on `0` and `1` $\implies$ remain merged!
   - $\Pi_1 = \{\{q_0, q_3\},\ \{q_1\},\ \{q_2, q_4\}\}$.
4. **$\Pi_2$:** $\{q_0, q_3\}$ both map to $\{q_1\}$ on `0` and $\{q_0, q_3\}$ on `1`. Hence $\Pi_2 = \Pi_1$ — **minimal DFA has 3 states**.

**Part B (Myhill–Nerode):** Prove $L = \{w \in \{0, 1\}^* \mid w \text{ ends with } \texttt{01}\}$ requires **at least 3 states**.
- Choose three representative prefixes: $x_1 = \varepsilon$ (has neither trailing `0` nor `01`), $x_2 = \texttt{0}$, $x_3 = \texttt{01}$.
- Pairwise distinguishing suffixes:
  - $x_1$ vs $x_2$: suffix $z = \texttt{1} \implies \varepsilon \cdot \texttt{1} = \texttt{1} \notin L$, while $\texttt{0} \cdot \texttt{1} = \texttt{01} \in L$.
  - $x_1$ vs $x_3$: suffix $z = \varepsilon \implies \varepsilon \notin L$, while $\texttt{01} \in L$.
  - $x_2$ vs $x_3$: suffix $z = \varepsilon \implies \texttt{0} \notin L$, while $\texttt{01} \in L$.
- Thus $\equiv_L$ has $\ge 3$ classes (in fact exactly 3, matching the 3-state minimal DFA!).

---

## Problem 2 (Unit 1): Mealy-to-Moore Machine Conversion

**Problem:** Convert the 2-state Mealy machine (a 2-state edge detector outputting `1` whenever consecutive bits differ, starting as if previous bit was `0`) into an equivalent Moore machine:
- Start: $A$; alphabet $\Sigma = \{0, 1\}$; outputs $\Delta = \{0, 1\}$
- Transitions:
  - $A \xrightarrow{0 / 0} A,\quad A \xrightarrow{1 / 1} B$
  - $B \xrightarrow{0 / 1} A,\quad B \xrightarrow{1 / 0} B$

### Solution (State Splitting)
Inspect incoming outputs into each state:
- Into $A$: $A \xrightarrow{0/0} A$ (output `0`) and $B \xrightarrow{0/1} A$ (output `1`) $\implies$ split $A$ into **$A_0$** (output `0`) and **$A_1$** (output `1`).
- Into $B$: $A \xrightarrow{1/1} B$ (output `1`) and $B \xrightarrow{1/0} B$ (output `0`) $\implies$ split $B$ into **$B_0$** (output `0`) and **$B_1$** (output `1`).
- Start state: $A$ is entered initially with default output `0` (before reading input), so start at **$A_0$** (4 states total):
  - $A_0$ (out `0`): on `0` $\to A_0$, on `1` $\to B_1$
  - $A_1$ (out `1`): on `0` $\to A_0$, on `1` $\to B_1$
  - $B_0$ (out `0`): on `0` $\to A_1$, on `1` $\to B_0$
  - $B_1$ (out `1`): on `0` $\to A_1$, on `1` $\to B_0$

- **Trace on `0110`:**
  - **Mealy:** $A \xrightarrow{0/0} A \xrightarrow{1/1} B \xrightarrow{1/0} B \xrightarrow{0/1} A \implies \texttt{0101}$ (length 4).
  - **Moore:** $A_0(0) \xrightarrow{0} A_0(0) \xrightarrow{1} B_1(1) \xrightarrow{1} B_0(0) \xrightarrow{0} A_1(1) \implies \texttt{0} + \texttt{0101}$ (length 5; trailing 4 bits match Mealy identically!).

---

## Problem 3 (Unit 2): Arden's Theorem & Right-Linear Grammar

**Problem:** Find the Regular Expression via Arden's Theorem for the DFA over $\Sigma = \{a, b\}$ accepting strings **ending with `ab`**, with states:
- $q_0$ (start): $q_0 \xrightarrow{b} q_0,\ q_0 \xrightarrow{a} q_1$
- $q_1$: $q_1 \xrightarrow{a} q_1,\ q_1 \xrightarrow{b} q_2$
- $q_2$ (accepting): $q_2 \xrightarrow{a} q_1,\ q_2 \xrightarrow{b} q_0$

### Solution via Arden's Theorem
Write equations for every state (add $+\ \varepsilon$ to start state $q_0$):
1. $q_0 = \varepsilon + q_0 b + q_2 b$
2. $q_1 = q_0 a + q_1 a + q_2 a$
3. $q_2 = q_1 b$

Solve step by step:
- Substitute (3) into (1):
  $$q_0 = (\varepsilon + q_1 b b) + q_0 b$$
- Apply Arden's Theorem ($R = Q + RP \implies R = QP^*$, valid since $\varepsilon \notin \{b\}$):
  $$q_0 = (\varepsilon + q_1 bb) b^* = b^* + q_1 bb b^*$$
- Substitute $q_0$ and $q_2 = q_1 b$ into (2):
  $$q_1 = (b^* + q_1 b b b^*)a + q_1 a + q_1 b a = b^* a + q_1 (a + b a + b b b^* a)$$
- Simplify $a + ba + bb b^* a = (\varepsilon + b + bb b^*) a = b^* a$:
  $$q_1 = b^* a + q_1 (b^* a)$$
- Apply Arden's Theorem ($\varepsilon \notin L(b^* a)$):
  $$q_1 = (b^* a) (b^* a)^* = (b^* a)^+$$
- Substitute into (3) ($F = \{q_2\}$):
  $$q_2 = q_1 b = (b^* a)^+ b \equiv (a + b)^* a b$$

**Equivalent Right-Linear Grammar:**
$$S_0 \to b S_0 \mid a S_1, \qquad S_1 \to a S_1 \mid b S_2, \qquad S_2 \to a S_1 \mid b S_0 \mid \varepsilon$$

---

## Problem 4 (Unit 3): Simplification Order Trap, CNF & CYK Trace

**Part A (Generating-First vs Reachable-First Trap):**
Consider $G$: $S \to AB \mid a,\quad A \to a,\quad B \to bB$.
- Notice $B$ **only** has $B \to bB$ (never terminates), so $B$ is **non-generating**.
- If we remove unreachable symbols *first*: all $\{S, A, B\}$ are reachable from $S$, so nothing is removed. Then removing non-generating removes $B$ and $S \to AB$, leaving $S \to a,\ A \to a$ — now **$A$ is STILL left behind as an unreachable symbol**!
- Correct order (**Generating first, then Reachable**):
  1. Generating variables: $A$ ($A \to a$), $S$ ($S \to a$). Delete $B$ and $S \to AB \implies S \to a,\ A \to a$.
  2. Reachable from $S$: only $\{S\}$. Delete $A \implies S \to a$. Clean!

**Part B (CYK $O(n^3)$ Table Trace):**
For the CNF grammar generating $L = \{a^n b^n \mid n \ge 1\}$:
$$S \to AB \mid AX, \quad X \to SB, \quad A \to a, \quad B \to b$$
Test $w = \texttt{aabb}$ ($n = 4$):
- **Length 1 ($i = j$):** $T[0,0] = \{A\}$, $T[1,1] = \{A\}$, $T[2,2] = \{B\}$, $T[3,3] = \{B\}$.
- **Length 2:**
  - $T[0,1]$ (`aa`): $A \cdot A \implies \emptyset$
  - $T[1,2]$ (`ab`): $A \cdot B \implies \{S\}$
  - $T[2,3]$ (`bb`): $B \cdot B \implies \emptyset$
- **Length 3:**
  - $T[0,2]$ (`aab`): $(0,0)+(1,2) = A \cdot S \to \emptyset$; $(0,1)+(2,2) = \emptyset \implies \emptyset$
  - $T[1,3]$ (`abb`): $(1,1)+(2,3) = \emptyset$; $(1,2)+(3,3) = S \cdot B \implies \{X\}$!
- **Length 4:**
  - $T[0,3]$ (`aabb`): split $k = 0 \implies T[0,0] \cdot T[1,3] = A \cdot X \implies \{S\}$!
- Since $S \in T[0, 3]$, **`aabb` is accepted**.

---

## Problem 5 (Unit 3): DPDA for $L = \{a^i b^j c^k \mid i + k = j,\ i,j,k \ge 1\}$

**Idea:** Every `a` pushes `A`, the first `i` `b`s pop those `A`s, once `Z0` is exposed the remaining `k` `b`s push `B`s, and finally `k` `c`s pop those `B`s back down to `Z0`.

- **States:** $q_0$ (reading `a`s), $q_1$ (reading `b`s popping `A`s), $q_2$ (reading `b`s pushing `B`s), $q_3$ (reading `c`s popping `B`s), $q_f$ (accept).
- **Transitions (deterministic!):**
  - $(q_0, a, Z_0) \to (q_0, A Z_0)$, $(q_0, a, A) \to (q_0, AA)$
  - $(q_0, b, A) \to (q_1, \varepsilon)$ *(at least one `a` consumed, pop first `A`)*
  - $(q_1, b, A) \to (q_1, \varepsilon)$ *(pop remaining `A`s)*
  - $(q_1, b, Z_0) \to (q_2, B Z_0)$ *(first excess `b` pushes `B`)*
  - $(q_2, b, B) \to (q_2, BB)$ *(push extra `b`s)*
  - $(q_2, c, B) \to (q_3, \varepsilon)$ *(first `c` pops `B`)*
  - $(q_3, c, B) \to (q_3, \varepsilon)$ *(pop remaining `B`s)*
  - $(q_3, \varepsilon, Z_0) \to (q_f, Z_0)$ *(accept only when stack returns to $Z_0$)*

- **Trace on `aabbbc` ($i=2, k=1 \implies j = i + k = 3$):**
  $$(q_0, aabbbc, Z_0) \vdash (q_0, abbbc, AZ_0) \vdash (q_0, bbbc, AAZ_0) \vdash (q_1, bbc, AZ_0) \vdash (q_1, bc, Z_0) \vdash (q_2, c, BZ_0) \vdash (q_3, \varepsilon, Z_0) \vdash (q_f, \varepsilon, Z_0) \quad \text{Accepted!}$$

---

## Problem 6 (Unit 4): Turing Machine, Halting Reduction & Rice's Theorem

**Part A (TM for Binary Palindromes over $\{0, 1\}$):**
- Strategy: Read leftmost symbol (`0` or `1`), replace with Blank `B`, remember it in state ($q_1$ for `0`, $q_2$ for `1`), scan right to the rightmost non-blank symbol, check it matches, replace with `B`, and rewind left to repeat. If tape becomes empty (or 1 symbol remains), accept!

**Part B (Reduction $A_{TM} \le_m HALT_{TM}$):**
Assume for contradiction that TM $H$ decides $HALT_{TM} = \{\langle M, w \rangle \mid M \text{ halts on } w\}$. Construct decider $D$ for $A_{TM}$ on input $\langle M, w \rangle$:
1. Run $H(\langle M, w \rangle)$.
2. If $H$ **rejects** ($M$ loops on $w$), $D$ **rejects**.
3. If $H$ **accepts** ($M$ definitely halts on $w$), simulate $M(w)$ safely until it halts; if $M$ accepts, $D$ **accepts**, else $D$ **rejects**.
Since $A_{TM}$ is undecidable, $H$ cannot exist $\implies HALT_{TM}$ is **undecidable**.

**Part C (Rice's Theorem & PCP):**
1. *"$L(M)$ contains an even-length string"* $\to$ **Undecidable** (non-trivial semantic property of $L(M)$: $\Sigma^*$ has it, $\emptyset$ does not).
2. *"$M$'s transition table contains a transition entering state $q_3$"* $\to$ **Decidable** (syntactic check over $M$'s finite encoding; note that asking *"Does $M$ actually visit $q_3$ during execution on `01`?"* is **undecidable** by reduction from $HALT_{TM}$, though Rice's theorem does not apply directly since it depends on execution steps rather than $L(M)$ alone).
3. **Unary PCP:** $A = (\texttt{aa}, \texttt{aaa}),\ B = (\texttt{a}, \texttt{aaaa})$ over $\Sigma = \{a\}$. Index $1$ has $|w_1| - |x_1| = +1$, index $2$ has $|w_2| - |x_2| = -1$, so sequence $(1, 2)$ gives $w_1 w_2 = \texttt{aaaaa} = x_1 x_2$ (decidable because $|\Sigma| = 1$).
