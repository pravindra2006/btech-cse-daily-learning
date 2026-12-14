# Formal Languages & Automata Theory: Unit 3 & Unit 4 — Revision Sheet & Exam Q&A

Quick-revision guide consolidating the highest-yield definitions, normal-form conversion rules, closure/decidability tables, Chomsky hierarchy, and exam/viva questions from **Unit 3** and **Unit 4**.

- Solved Step-by-Step Problems: [unit3_unit4_revision_problems.md](../Problems/unit3_unit4_revision_problems.md)
- Automata & TM Verification Script: [unit3_unit4_revision_practice.py](../Automata/unit3_unit4_revision_practice.py)

---

## Part A: Unit 3 Revision (CFG, Normal Forms & Pushdown Automata)

### 1. Context-Free Grammars (CFG) & Ambiguity
- **Formal Definition:** $G = (V, T, P, S)$ where $V$ = non-terminals (variables), $T$ = terminals ($V \cap T = \emptyset$), $P \subseteq V \times (V \cup T)^*$ = productions, $S \in V$ = start symbol.
- **Derivations:**
  - **Leftmost Derivation (LMD):** Always expand the leftmost variable at each step.
  - **Rightmost Derivation (RMD):** Always expand the rightmost variable at each step.
- **Ambiguous Grammar:** A grammar $G$ is ambiguous if **some string $w \in L(G)$** has $\ge 2$ distinct parse trees (equivalently, $\ge 2$ distinct LMDs or $\ge 2$ distinct RMDs).
  - *Classic example:* $E \to E + E \mid E * E \mid \text{id}$ generates two trees for $\text{id} + \text{id} * \text{id}$.
  - *Disambiguation:* Enforce precedence and associativity via layered variables ($E \to E + T \mid T$, $T \to T * F \mid F$, $F \to (E) \mid \text{id}$).
- **Inherently Ambiguous Language:** A CFL for which **every** CFG is ambiguous, e.g. $L = \{a^i b^j c^k \mid i = j \text{ or } j = k\}$.

### 2. Simplification of CFGs (Strict Order!)
Always simplify a grammar in this **exact order** so later steps do not reintroduce dead productions:
1. **Eliminate $\varepsilon$-Productions ($A \to \varepsilon$):** Find nullable variables ($N_0 = \{A \mid A \to \varepsilon\}$, $N_{k+1} = N_k \cup \{B \mid B \to \alpha \text{ with } \alpha \in N_k^*\}$). For every rule $X \to \alpha$, add combinations omitting nullable symbols (drop $X \to \varepsilon$; if $\varepsilon \in L(G)$, add $S' \to S \mid \varepsilon$).
2. **Eliminate Unit Productions ($A \to B$ where $A, B \in V$):** Compute unit-reachable sets $U(A) = \{B \mid A \Rightarrow^* B\}$. Replace with $A \to \alpha$ for every non-unit production $B \to \alpha$ where $B \in U(A)$.
3. **Eliminate Useless Symbols (Order matters here too!):**
   - **Step 3a (Generating first):** Keep only variables that can derive at least one terminal string ($V_{\text{gen}}$).
   - **Step 3b (Reachable second):** Keep only symbols reachable from $S$ ($V_{\text{reach}}$).

### 3. Normal Forms (CNF & GNF)

| Normal Form | Allowed Production Forms | Key Uses & Algorithm |
| :--- | :--- | :--- |
| **Chomsky Normal Form (CNF)** | $A \to BC$ ($B,C \in V \setminus \{S\}$) or $A \to a$ ($a \in T$), plus $S \to \varepsilon$ if $\varepsilon \in L$ | Binary parse trees; **$O(n^3)$ CYK membership algorithm** |
| **Greibach Normal Form (GNF)** | $A \to a\alpha$ where $a \in T,\ \alpha \in V^*$ | Every step consumes 1 terminal; direct **CFG $\to$ 1-state PDA** conversion; eliminate left recursion first ($A \to A\alpha \mid \beta \implies A \to \beta A',\ A' \to \alpha A' \mid \varepsilon$) |

- **CNF Conversion Steps:** Simplify CFG $\to$ replace terminals in RHS of length $\ge 2$ with fresh variables $C_a \to a$ $\to$ split RHS of length $k \ge 3$ ($A \to B_1 B_2 \dots B_k$) into binary chains using $k-2$ fresh variables.

### 4. Pumping Lemma for CFLs & Closure Properties
- **Pumping Lemma (Bar-Hillel):** If $L$ is a CFL, $\exists$ pumping length $p \ge 1$ such that any $z \in L$ with $|z| \ge p$ can be written $z = uvwxy$ satisfying:
  1. $|vwx| \le p$
  2. $|vx| \ge 1$ (at least one of $v, x$ is non-empty)
  3. $\forall i \ge 0,\ u v^i w x^i y \in L$.
- **Classic Non-CFLs:** $\{a^n b^n c^n \mid n \ge 1\}$, $\{ww \mid w \in \{a,b\}^*\}$, $\{a^{n^2} \mid n \ge 1\}$, $\{a^p \mid p \text{ is prime}\}$.

| Property | Regular | DCFL (DPDA) | CFL (NPDA) |
| :--- | :---: | :---: | :---: |
| **Union ($\cup$)** | Closed | **Not Closed** | **Closed** |
| **Intersection ($\cap$)** | Closed | **Not Closed** | **Not Closed** |
| **Complement ($\overline{L}$)** | Closed | **Closed** | **Not Closed** |
| **Concatenation & Kleene Star** | Closed | Not Closed | **Closed** |
| **Intersection with Regular ($L \cap R$)** | Closed | **Closed** | **Closed** |
| **Reversal ($L^R$)** | Closed | Closed | **Closed** |

### 5. Pushdown Automata (PDA)
- **7-Tuple:** $M = (Q, \Sigma, \Gamma, \delta, q_0, Z_0, F)$ where $\Gamma$ = stack alphabet, $Z_0$ = initial stack bottom symbol, and $\delta: Q \times (\Sigma \cup \{\varepsilon\}) \times \Gamma \to \mathcal{P}_{\text{fin}}(Q \times \Gamma^*)$.
- **Two Acceptance Modes (Equivalent for NPDA):**
  1. **By Final State ($L(M)$):** Reach any $q \in F$ when input is exhausted.
  2. **By Empty Stack ($N(M)$):** Stack becomes completely empty when input is exhausted.
- **DPDA vs. NPDA:**
  - Determinism condition: For every $q \in Q, a \in \Sigma, X \in \Gamma$: $|\delta(q, a, X)| + |\delta(q, \varepsilon, X)| \le 1$.
  - **DPDA $\subsetneq$ NPDA:** NPDA is strictly more powerful! Example: $L = \{ww^R\}$ is CFL (NPDA) but **not** DCFL; $L = \{wcw^R\}$ is DCFL (uses center marker `c`).
- **Two-Stack PDA:** Equivalent in power to a **Turing Machine**.

---

## Part B: Unit 4 Revision (Turing Machines, Chomsky Hierarchy & Undecidability)

### 1. Turing Machine (TM) & Variants
- **7-Tuple:** $M = (Q, \Sigma, \Gamma, \delta, q_0, B, F)$ where $\Sigma \subset \Gamma$, $B \in \Gamma \setminus \Sigma$ is the **blank** symbol, and $\delta: Q \times \Gamma \to Q \times \Gamma \times \{L, R\}$.
- **Variants with IDENTICAL Power to Standard 1-Tape TM:**
  - Multi-tape TM ($k$-tape TM simulated in $O(t^2(n))$ on 1 tape)
  - Non-deterministic TM (NTM — simulated via BFS over computation tree)
  - Multi-head TM, Two-way infinite tape TM, Stay-option $\{L, R, S\}$ TM, Multi-dimensional tape TM
- **Restricted Variant:** **Linear Bounded Automaton (LBA)** — NTM whose tape head never leaves the $n$ input cells (bounded by input length). Recognizes **Context-Sensitive Languages (CSL)**.
- **Universal Turing Machine (UTM):** Takes encoding $\langle M, w \rangle$ on its tape and simulates $M$ on $w$ (theoretical basis of stored-program computers).
- **Church–Turing Thesis:** The intuitive notion of an "algorithm" / effectively computable function coincides exactly with computation by a Turing Machine.

### 2. Chomsky Hierarchy (4 Grammar & Machine Types)

| Type | Language Class | Grammar Production Rule | Recognizing Automaton |
| :---: | :--- | :--- | :--- |
| **Type 3** | **Regular** | $A \to aB$ or $A \to a$ (right/left linear) | Finite Automaton (DFA / NFA) |
| **Type 2** | **Context-Free (CFL)** | $A \to \alpha$ ($A \in V,\ \alpha \in (V \cup T)^*$) | Pushdown Automaton (NPDA) |
| **Type 1** | **Context-Sensitive (CSL)** | $\alpha A \beta \to \alpha \gamma \beta$ ($|\text{LHS}| \le |\text{RHS}|$, non-contracting) | Linear Bounded Automaton (LBA) |
| **Type 0** | **Recursively Enumerable (RE)** | $\alpha \to \beta$ ($\alpha \in (V \cup T)^+,\ \beta \in (V \cup T)^*$) | Turing Machine (TM) |

> Proper containment: $\text{Regular} \subsetneq \text{DCFL} \subsetneq \text{CFL} \subsetneq \text{CSL} \subsetneq \text{Recursive (Decidable)} \subsetneq \text{RE} \subsetneq \text{All Languages}$.

### 3. Recursive (Decidable) vs. Recursively Enumerable (RE)

| Property | Recursive (Decidable) | Recursively Enumerable (RE / Turing-Recognizable) |
| :--- | :--- | :--- |
| **TM Behavior on $w \in L$** | Halts and **Accepts** | Halts and **Accepts** |
| **TM Behavior on $w \notin L$** | Halts and **Rejects** | Halts & Rejects **OR loops forever** |
| **Closure: $\cup, \cap, \cdot, *$** | Closed | Closed |
| **Closure: Complement ($\overline{L}$)** | **Closed** | **NOT Closed** |

- **Fundamental Theorem:** $L$ is **Recursive** $\iff$ both $L$ and $\overline{L}$ are **Recursively Enumerable** (run $M_L$ and $M_{\overline{L}}$ in parallel/dovetailing; one must halt and accept!).

### 4. Undecidability, Rice's Theorem & PCP
- **Countability Argument:** Set of all strings $\Sigma^*$ and set of all TMs are **countably infinite**, while $\mathcal{P}(\Sigma^*)$ (all languages) is **uncountable** ($2^{\aleph_0}$) $\implies$ almost all languages are **non-RE**.
- **Key Undecidable Languages:**
  - **$L_d$ (Diagonalization Language):** $\{\langle M_i \rangle \mid \langle M_i \rangle \notin L(M_i)\}$ — **not even RE**.
  - **$L_u$ / $A_{TM}$ (Universal Language):** $\{\langle M, w \rangle \mid M \text{ accepts } w\}$ — **RE, but NOT Recursive** (since $\overline{L_u}$ is not RE).
  - **$HALT_{TM}$ (Halting Problem):** $\{\langle M, w \rangle \mid M \text{ halts on } w\}$ — **RE, NOT Recursive** (proven via reduction $A_{TM} \le_m HALT_{TM}$ or diagonalization).
  - **$E_{TM}$ ($L(M) = \emptyset$), $EQ_{TM}$ ($L(M_1) = L(M_2)$), $REGULAR_{TM}$:** All **undecidable**.
- **Rice's Theorem:** Any **non-trivial property of the language** $L(M)$ recognized by a TM (a semantic property true for some RE languages and false for others, e.g., "$L(M)$ is finite / regular / contains `01`") is **undecidable**.
  *(Note: Syntactic properties of $M$'s description — e.g., "does $M$ have $\le 5$ states?" — ARE decidable!)*
- **Post Correspondence Problem (PCP):** Given two lists of strings $A = (w_1, \dots, w_k)$ and $B = (x_1, \dots, x_k)$ over $\Sigma$, does there exist a non-empty index sequence $i_1, \dots, i_m$ ($m \ge 1$) such that $w_{i_1} \dots w_{i_m} = x_{i_1} \dots x_{i_m}$?
  - **Undecidable** for $|\Sigma| \ge 2$ (proven by reducing $A_{TM}$ via MPCP); **Decidable** for unary alphabet $|\Sigma| = 1$.

### 5. Quick Decidability Cheat Sheet

| Question | Regular (DFA) | CFL (CFG) | RE (TM) |
| :--- | :---: | :---: | :---: |
| **Membership ($w \in L$?)** | Decidable ($O(|w|)$) | Decidable (CYK $O(n^3)$) | **Undecidable** (only RE) |
| **Emptiness ($L = \emptyset$?)** | Decidable | Decidable | **Undecidable** |
| **Finiteness ($|L| < \infty$?)** | Decidable | Decidable | **Undecidable** |
| **Universality ($L = \Sigma^*$?)** | Decidable | **Undecidable** | **Undecidable** |
| **Equivalence ($L_1 = L_2$?)** | Decidable | **Undecidable** | **Undecidable** |
| **Ambiguity of Grammar?** | N/A | **Undecidable** | — |

---

## High-Yield Viva / Exam Questions (Quick Answers)

1. **Why must we remove useless symbols in the order "non-generating first, then unreachable" and NOT the reverse?**
   Consider $S \to AB \mid a$, $A \to a$, $B \to Bb$. Here $B$ is initially *reachable* from $S$, so removing unreachable first keeps $B$. Then removing non-generating removes $B$ and $S \to AB$, which can leave $A$ now *unreachable* from $S$! Doing generating-first then reachable-second guarantees no dead variables remain.
2. **Why is NPDA strictly more powerful than DPDA, whereas NFA and DFA are equivalent?**
   Subset construction can track all reachable NFA states simultaneously because a DFA has finite state memory. In a PDA, different non-deterministic branches have **different unbounded stack contents**, so a single stack in a DPDA cannot simulate all parallel stack histories at once.
3. **Why is $L = \{a^n b^n c^n \mid n \ge 1\}$ not context-free, and which machine recognizes it?**
   A single stack can match counts between at most two groups ($a^n$ pushed, then $b^n$ popped), destroying the count before seeing $c^n$ (proven formally via the CFL Pumping Lemma since $|vwx| \le p$ spans at most two symbol types). It is Context-Sensitive (Type 1), recognized by an **LBA** or a **Turing Machine** (as simulated in our script).
4. **State Rice's Theorem and give one property it DOES apply to and one it does NOT apply to.**
   Rice's theorem states every non-trivial semantic property of $L(M)$ is undecidable. Applies to: "Does $M$ accept an infinite language?" (undecidable). Does NOT apply to: "Does $M$ move left on its first step?" or "Does $M$ have 10 states?" (syntactic/machine-structure properties, which are decidable).
5. **If $L$ and $\overline{L}$ are both Recursively Enumerable, prove $L$ is Recursive (Decidable).**
   Let $M_1$ recognize $L$ and $M_2$ recognize $\overline{L}$. Construct TM $M$ that simulates $M_1(w)$ and $M_2(w)$ in alternating steps (1 step of $M_1$, 1 step of $M_2$, etc.). For every $w \in \Sigma^*$, either $w \in L$ or $w \in \overline{L}$, so exactly one of $M_1, M_2$ is guaranteed to halt and accept; $M$ then halts and outputs Accept (if $M_1$ accepted) or Reject (if $M_2$ accepted). Hence $M$ always halts and decides $L$.
