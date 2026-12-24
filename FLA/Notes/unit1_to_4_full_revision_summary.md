# Formal Languages & Automata Theory: Unit 1–4 Full Syllabus Revision Summary

Consolidated master reference combining **Unit 1 (Finite Automata & Transducers)**, **Unit 2 (Regular Expressions, Arden's Theorem & Pumping Lemma)**, **Unit 3 (CFGs, Normal Forms & PDA)**, and **Unit 4 (Turing Machines, Chomsky Hierarchy & Undecidability)** for fast pre-exam recall.

- Mock Exam Solved Problems (Unit 1–4): [unit1_to_4_mock_exam_problems.md](../Problems/unit1_to_4_mock_exam_problems.md)
- Automated Full-Syllabus Verifier: [unit1_to_4_revision_verifier.py](../Automata/unit1_to_4_revision_verifier.py)
- Detailed Unit Sheets: [Unit 1–2 Sheet](unit1_unit2_revision_sheet.md) · [Unit 3–4 Sheet](unit3_unit4_revision_sheet.md)

---

## 1. Master Automaton & Language Hierarchy

```text
Regular (Type 3) ⊊ DCFL ⊊ CFL (Type 2) ⊊ CSL (Type 1) ⊊ Recursive (Decidable) ⊊ RE (Type 0) ⊊ All Languages
```

| Type | Language Class | Grammar Form | Automaton | Memory / Tape Bound | Canonical Witness ($L$) |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **3** | **Regular** | $A \to aB \mid a$ (or $Ba \mid a$) | DFA / NFA / $\varepsilon$-NFA | $O(1)$ finite states | $(a+b)^*abb$, $\{w \mid \#_a(w) \text{ is even}\}$ |
| **2d** | **DCFL** | Deterministic CFG ($LR(k)$) | DPDA (final state) | 1 stack (deterministic) | $\{a^n b^n\}$, $\{wcw^R\}$ |
| **2** | **CFL** | $A \to \alpha$ ($\alpha \in (V \cup T)^*$) | NPDA | 1 stack (non-det.) | $\{ww^R\}$, $\{a^i b^j c^k \mid i=j \text{ or } j=k\}$ |
| **1** | **CSL** | $\alpha A \beta \to \alpha \gamma \beta$, $|\gamma| \ge 1$ | LBA (Linear Bounded) | Tape bounded by $n = |w|$ | $\{a^n b^n c^n\}$, $\{ww \mid w \in \{a,b\}^*\}$ |
| **0d** | **Recursive** | Deciding TM (always halts) | Halting TM | Unbounded tape, halts on all $w$ | $\{a^{2^n}\}$, $\{a^p \mid p \text{ prime}\}$ |
| **0** | **RE** | $\alpha \to \beta$ ($\alpha \in (V \cup T)^+$) | Standard / Multi-tape TM | Unbounded tape, may loop on $w \notin L$ | $A_{TM} = \{\langle M, w \rangle \mid M \text{ accepts } w\}$ |
| **—** | **Non-RE** | None | None | Uncountable ($\mathcal{P}(\Sigma^*)$) | $L_d$, $\overline{A_{TM}}$, $\overline{HALT_{TM}}$ |

---

## 2. Master Closure Properties Table

| Operation | Regular | DCFL | CFL | CSL | Recursive | RE |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Union ($\cup$)** | Yes | **No** | Yes | Yes | Yes | Yes |
| **Intersection ($\cap$)** | Yes | **No** | **No** | Yes | Yes | Yes |
| **Complement ($\overline{L}$)** | Yes | **Yes** | **No** | Yes | **Yes** | **No** |
| **Set Difference ($L_1 - L_2$)** | Yes | **No** | **No** | Yes | Yes | **No** |
| **Concatenation ($\cdot$)** | Yes | **No** | Yes | Yes | Yes | Yes |
| **Kleene Star ($*$)** | Yes | **No** | Yes | Yes | Yes | Yes |
| **Reversal ($L^R$)** | Yes | **Yes** | Yes | Yes | Yes | Yes |
| **Intersection with Regular ($L \cap R$)** | Yes | **Yes** | **Yes** | Yes | Yes | Yes |
| **Homomorphism ($h(L)$)** | Yes | **No** | Yes | No ($\varepsilon$-free: Yes) | **No** | Yes |
| **Inverse Homomorphism ($h^{-1}(L)$)** | Yes | Yes | Yes | Yes | Yes | Yes |

> **Exam Shortcut:** If $L_1$ and $L_2$ are CFLs and $L_1 \cap L_2$ happens to be non-CFL (e.g., $\{a^n b^n c^m\} \cap \{a^m b^n c^n\} = \{a^n b^n c^n\}$), remember that **CFL $\cap$ Regular is ALWAYS CFL** (used frequently to prove a language is *not* a CFL by intersecting it with a regular mask like $a^* b^* c^*$ before applying the Pumping Lemma!).

---

## 3. Master Decidability Matrix

| Decision Problem | Regular (DFA) | CFL (CFG) | CSL (LBA) | Recursive / RE (TM) |
| :--- | :---: | :---: | :---: | :---: |
| **Membership ($w \in L$?)** | Decidable ($O(|w|)$) | Decidable (CYK $O(n^3)$) | Decidable ($O(|\Gamma|^n \cdot |Q| n)$) | Decidable (Recursive) / **Undecidable** (RE) |
| **Emptiness ($L = \emptyset$?)** | Decidable | Decidable | **Undecidable** | **Undecidable** |
| **Finiteness ($|L| < \infty$?)** | Decidable | Decidable | **Undecidable** | **Undecidable** |
| **Universality ($L = \Sigma^*$?)** | Decidable | **Undecidable** | **Undecidable** | **Undecidable** |
| **Equivalence ($L_1 = L_2$?)** | Decidable | **Undecidable** | **Undecidable** | **Undecidable** |
| **Containment ($L_1 \subseteq L_2$?)** | Decidable | **Undecidable** | **Undecidable** | **Undecidable** |
| **Regularity of $L$?** | Trivially Yes | **Undecidable** | **Undecidable** | **Undecidable** (Rice's Theorem) |
| **Ambiguity of Grammar?** | N/A | **Undecidable** | — | — |

---

## 4. High-Yield Algorithms, Formulas & Exam Traps

1. **DFA Minimization Trap:** ALWAYS eliminate unreachable states from $q_0$ **before** building $\Pi_0 = \{F, Q \setminus F\}$. Otherwise unreachable states survive as disconnected equivalence classes.
2. **Myhill–Nerode Exact State Count:** The minimum number of states in a DFA for $L$ equals the exact number of pairwise distinguishable equivalence classes under $\equiv_L$. Show $k$ witness prefixes $x_1, \dots, x_k$ and distinguishing suffixes $z_{ij}$ such that $x_i z_{ij} \in L \iff x_j z_{ij} \notin L$.
3. **Moore vs. Mealy Output Length:**
   - **Moore:** $\lambda: Q \to \Delta$ produces **$n + 1$** symbols for an input of length $n$ (includes $\lambda(q_0)$ before reading symbol 1).
   - **Mealy:** $\lambda: Q \times \Sigma \to \Delta$ produces **$n$** symbols.
   - **Mealy $\to$ Moore:** Split any state $q$ whose incoming edges emit $k > 1$ distinct output symbols into $(q, o_1), \dots, (q, o_k)$.
4. **Arden's Theorem Precondition:** $R = Q + RP \implies R = QP^*$ holds **uniquely** iff $\varepsilon \notin L(P)$. Add $+\ \varepsilon$ ONLY to the start state equation!
5. **Linear Grammar Mixing Trap:** Pure right-linear ($A \to xB \mid x$) OR pure left-linear ($A \to Bx \mid x$) $\implies$ Regular. **Mixing** left and right recursion in one grammar (e.g., $S \to aS \mid Sb \mid \varepsilon$ or $S \to aSb \mid \varepsilon$) can generate non-regular CFLs!
6. **CFG Simplification Strict Pipeline:**
   $$\text{1. Remove } \varepsilon\text{-productions} \longrightarrow \text{2. Remove unit productions} \longrightarrow \text{3a. Remove non-generating} \longrightarrow \text{3b. Remove unreachable}$$
   Reversing 3a and 3b can leave dead non-terminals that become unreachable only after non-generating productions are deleted.
7. **CNF Tree Height & CYK Cost:** For a string of length $n \ge 1$ in CNF, every derivation has exactly **$2n - 1$** steps ($n - 1$ binary rules $A \to BC$ + $n$ terminal rules $A \to a$), and CYK runs in $O(n^3 \cdot |P|)$ time.
8. **Rice's Theorem Scope:** Applies ONLY to **non-trivial semantic properties of $L(M)$** (if $L(M_1) = L(M_2)$, both must satisfy or both violate the property). Does **NOT** apply to syntactic properties of $M$'s encoding (e.g., "Does $M$ have 7 states?" or "Does $M$ take $> 50$ steps on $\varepsilon$?").
9. **Post Correspondence Problem (PCP):** **Decidable** when $|\Sigma| = 1$ (reduces to checking ratios of lengths), **Undecidable** when $|\Sigma| \ge 2$.
