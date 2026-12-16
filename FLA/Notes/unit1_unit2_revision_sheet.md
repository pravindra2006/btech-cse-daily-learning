# Formal Languages & Automata Theory: Unit 1 & Unit 2 — Revision Sheet & Exam Q&A

Quick-revision guide consolidating the highest-yield definitions, conversion algorithms, minimization steps, Arden's theorem, Pumping Lemma proofs, closure/decidability tables, and viva/exam questions from **Unit 1** and **Unit 2**.

- Solved Step-by-Step Problems: [unit1_unit2_revision_problems.md](../Problems/unit1_unit2_revision_problems.md)
- Finite Automata & Minimization Simulator: [unit1_unit2_revision_practice.py](../Automata/unit1_unit2_revision_practice.py)

---

## Part A: Unit 1 Revision (Finite Automata, Minimization & Transducers)

### 1. Alphabets, Strings & Languages
- **Alphabet ($\Sigma$):** Non-empty finite set of symbols (e.g., $\{0, 1\}$, $\{a, b\}$).
- **Empty String ($\varepsilon$):** Length $|\varepsilon| = 0$; identity under concatenation ($\varepsilon w = w \varepsilon = w$).
- **$\Sigma^*$ vs. $\Sigma^+$:** $\Sigma^* = \bigcup_{k \ge 0} \Sigma^k$ (includes $\varepsilon$); $\Sigma^+ = \bigcup_{k \ge 1} \Sigma^k = \Sigma^* \setminus \{\varepsilon\}$.
- **Empty Language ($\emptyset$) vs. $\{\varepsilon\}$:** $|\emptyset| = 0$ (no strings); $|\{\varepsilon\}| = 1$ (contains empty string). Note: $\emptyset^* = \{\varepsilon\}$.

### 2. DFA, NFA & $\varepsilon$-NFA

| Automaton | Transition Function ($\delta$) | Acceptance Condition | Power / Equivalence |
| :--- | :--- | :--- | :--- |
| **DFA** | $\delta: Q \times \Sigma \to Q$ | $\hat{\delta}(q_0, w) \in F$ | Recognizes **Regular Languages** |
| **NFA** | $\delta: Q \times \Sigma \to \mathcal{P}(Q)$ | $\hat{\delta}(q_0, w) \cap F \ne \emptyset$ | Equivalent to DFA (at most $2^{|Q|}$ states) |
| **$\varepsilon$-NFA** | $\delta: Q \times (\Sigma \cup \{\varepsilon\}) \to \mathcal{P}(Q)$ | $\hat{\delta}(q_0, w) \cap F \ne \emptyset$ | Equivalent to DFA via $\varepsilon$-closure |

- **$\varepsilon$-Closure ($\text{ECLOSE}(q)$):** Set of all states reachable from $q$ using zero or more $\varepsilon$-transitions alone (always includes $q$ itself).
- **Subset Construction ($\varepsilon$-NFA $\to$ DFA):**
  1. Start state of DFA: $q'_0 = \text{ECLOSE}(q_0)$.
  2. For each reachable subset $S \subseteq Q$ and symbol $a \in \Sigma$:
     $$\delta'(S, a) = \bigcup_{p \in S} \text{ECLOSE}\big(\bigcup_{r \in \delta(p, a)} r\big) = \text{ECLOSE}\big(\delta(S, a)\big).$$
  3. Accepting states $F' = \{S \mid S \cap F \ne \emptyset\}$.

### 3. DFA Minimization & Myhill–Nerode Theorem
- **Step 0 (Crucial!):** Remove all **unreachable states** from $q_0$ before minimizing.
- **Partition Refinement ($k$-Equivalence / Myhill–Nerode):**
  - $\Pi_0 = \{F,\ Q \setminus F\}$ ($0$-equivalence: separates accepting vs. non-accepting states).
  - States $p, q$ stay in the same block in $\Pi_{k+1}$ iff for every $a \in \Sigma$, $\delta(p, a)$ and $\delta(q, a)$ lie in the **same block of $\Pi_k$**.
  - Stop when $\Pi_{k+1} = \Pi_k$; each block becomes one state of the **unique minimal DFA**.
- **Myhill–Nerode Theorem:** Define $x \equiv_L y \iff \forall z \in \Sigma^*,\ (xz \in L \iff yz \in L)$. A language $L$ is regular **iff** $\equiv_L$ has **finite index** (number of equivalence classes), and this index equals the **exact number of states in the minimal DFA** for $L$.

### 4. Finite Automata with Output (Moore vs. Mealy Machines)

| Feature | Moore Machine | Mealy Machine |
| :--- | :--- | :--- |
| **Tuple** | $(Q, \Sigma, \Delta, \delta, \lambda, q_0)$ | $(Q, \Sigma, \Delta, \delta, \lambda, q_0)$ |
| **Output Function** | $\lambda: Q \to \Delta$ (**depends only on state**) | $\lambda: Q \times \Sigma \to \Delta$ (**depends on state & input**) |
| **Output Length (input len $n$)** | **$n + 1$** (emits initial $\lambda(q_0)$ before reading) | **$n$** (1 output symbol per transition) |
| **Conversion Size** | Mealy ($m$ states, $k$ outputs) $\to$ Moore ($\le m \cdot k$ states) | Moore ($m$ states) $\to$ Mealy ($\le m$ states) |

- **Moore $\to$ Mealy:** Keep the same states; set transition output $\lambda'(q, a) = \lambda_{\text{Moore}}(\delta(q, a))$ (drop initial $\lambda(q_0)$).
- **Mealy $\to$ Moore:** Split any state $q$ that has incoming transitions producing $k$ distinct outputs into $k$ copies $(q, o_1), \dots, (q, o_k)$ with state output $o_i$ and identical outgoing transitions.

---

## Part B: Unit 2 Revision (Regular Expressions, Arden's Theorem, Regular Grammars & Pumping Lemma)

### 1. Regular Expressions & Algebraic Identities
- **Base REs:** $\emptyset$, $\varepsilon$, $a \in \Sigma$. **Operators (highest to lowest precedence):** Kleene Star (`*`) $>$ Concatenation (`.`) $>$ Union (`+` or `|`).
- **Key Identities:**
  - $\emptyset + R = R$, $\quad \varepsilon R = R \varepsilon = R$, $\quad \emptyset R = R \emptyset = \emptyset$
  - $R + R = R$ (idempotent), $\quad \emptyset^* = \varepsilon$, $\quad \varepsilon^* = \varepsilon$
  - $(R^*)^* = R^*$, $\quad R^* = \varepsilon + R R^* = \varepsilon + R^+$, $\quad (\varepsilon + R)^* = R^*$
  - **Shifting Rule:** $(PQ)^* P = P (QP)^*$
  - **Sum-Star Identity:** $(P + Q)^* = (P^* Q^*)^* = (P^* Q)^* P^*$

### 2. Arden's Theorem (DFA $\to$ Regular Expression)
- **Statement:** Let $P$ and $Q$ be regular expressions over $\Sigma$. If **$P$ does not contain $\varepsilon$** ($\varepsilon \notin L(P)$), then the linear equation
  $$R = Q + RP$$
  has a **unique solution**:
  $$R = Q P^*.$$
  *(Left-linear variant: $R = Q + PR$ also solves uniquely to $R = P^* Q$ when $\varepsilon \notin L(P)$.)*
- **Steps to Convert DFA to RE via Arden's Theorem:**
  1. Write an equation for every state $q_i$: $q_i = \sum_{\delta(q_j, a) = q_i} q_j a$ (add $+\ \varepsilon$ to the **start state** equation).
  2. Eliminate intermediate non-final states by substitution + Arden's theorem until final states are expressed purely over $\Sigma$.
  3. Final RE = union of expressions for all accepting states $q_f \in F$.

### 3. Regular Grammars & Equivalence
- **Right-Linear Grammar:** Productions of the form $A \to xB$ or $A \to x$ ($x \in \Sigma^*$, $A, B \in V$).
- **Left-Linear Grammar:** Productions of the form $A \to Bx$ or $A \to x$.
- **Warning:** A grammar that **mixes** left-linear and right-linear rules in the same grammar (e.g., $S \to aSb \mid \varepsilon$) can generate **non-regular** CFLs! Either purely right-linear or purely left-linear characterizes **Regular Languages**.

### 4. Pumping Lemma for Regular Languages
- **Statement:** If $L$ is regular, $\exists$ pumping length $p \ge 1$ such that every string $z \in L$ with $|z| \ge p$ can be decomposed as $z = uvw$ satisfying:
  1. $|uv| \le p$
  2. $|v| \ge 1$ ($v \ne \varepsilon$)
  3. $\forall i \ge 0,\ u v^i w \in L$.
- **How to Prove $L$ is NOT Regular (Adversary Game):**
  1. Assume $L$ is regular with pumping length $p$.
  2. Choose a specific string $z \in L$ depending on $p$ with $|z| \ge p$ (so $|uv| \le p$ forces $v$ into a controlled prefix!).
  3. Show that for **every** valid split $z = uvw$ ($|uv| \le p,\ |v| \ge 1$), choosing some $i$ (often $i = 0$ or $i = 2$) gives $u v^i w \notin L$ — contradiction!
- **Classic Non-Regular Languages:** $\{a^n b^n \mid n \ge 0\}$, $\{w \in \{a,b\}^* \mid n_a(w) = n_b(w)\}$, $\{a^{n^2} \mid n \ge 1\}$, $\{a^p \mid p \text{ is prime}\}$, $\{ww^R \mid w \in \{a,b\}^*\}$, $\{0^n 1^m \mid n > m\}$.

### 5. Closure & Decision Properties of Regular Languages
- **Closed Under:** Union ($\cup$), Intersection ($\cap$), Complement ($\overline{L}$), Difference ($L_1 - L_2$), Concatenation ($\cdot$), Kleene Star ($*$), Reversal ($L^R$), Homomorphism ($h(L)$), Inverse Homomorphism ($h^{-1}(L)$).
- **Decidable Problems for Regular Languages (given DFAs $M, M_1, M_2$):**
  - **Membership ($w \in L$):** Run DFA on $w$ in $O(|w|)$ time.
  - **Emptiness ($L = \emptyset$):** BFS/DFS from $q_0$ to see if any $q_f \in F$ is reachable.
  - **Finiteness ($|L| < \infty$):** Check if any cycle exists on a path from $q_0$ to $F$ (or test strings of length $n \le |w| < 2n$).
  - **Equivalence ($L_1 = L_2$):** Check emptiness of symmetric difference $(L_1 \cap \overline{L_2}) \cup (\overline{L_1} \cap L_2) = \emptyset$ (or minimize both DFAs and check isomorphism).

---

## Part C: High-Yield Exam & Viva Q&A

1. **Why must unreachable states be removed before DFA minimization?**
   - Unreachable states do not affect $L(M)$ at all, yet partition refinement might keep them in a separate equivalence class from reachable states, producing extra dead states in the output.
2. **What is the minimum number of states in a DFA accepting all binary strings divisible by $k$?**
   - Exactly $k$ states (corresponding to remainders $0, 1, \dots, k-1$ modulo $k$), proved directly by Myhill–Nerode since each prefix remainder is pairwise distinguishable.
3. **Why does Arden's Theorem require $\varepsilon \notin L(P)$?**
   - If $\varepsilon \in P$ (say $P = \varepsilon + a$), then $R = Q + R(\varepsilon + a) = Q + R + Ra$ holds for **any** superset of $Q a^*$, so the solution is **no longer unique**.
4. **Can a finite language ever be non-regular?**
   - **No!** Every finite language is a finite union of single strings, each representable by a regular expression (and accepted by a finite trie-like DFA).
5. **If $L$ satisfies the Pumping Lemma, must $L$ be regular?**
   - **No!** Pumping Lemma is a **necessary** condition for regularity, not a sufficient one (some non-regular languages can still satisfy it; e.g., $L = \{a b^n c^n\} \cup \{a^k w \mid k \ne 1\}$).
6. **In Moore vs. Mealy, which responds faster to an input change?**
   - **Mealy machine** responds on the same clock/transition as the input symbol (output length $n$), whereas a Moore machine's output changes one transition later after entering the target state (output length $n+1$).
