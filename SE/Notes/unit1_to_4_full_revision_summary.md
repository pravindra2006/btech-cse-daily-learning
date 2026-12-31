# Software Engineering (`PEC-CSE-311G`): Unit 1–4 Full Syllabus Revision Summary

Consolidated master cheat sheet unifying **Unit 1 (SDLC & Project Management)**, **Unit 2 (Requirements Analysis & System Design)**, **Unit 3 (Architectural Design, Testing & Maintenance)**, and **Unit 4 (SQA, Reliability, ISO 9001, SCM & CASE)** for complete pre-exam readiness.

- Detailed Notes: [Unit 1](unit1_introduction_and_project_management.md) · [Unit 2](unit2_requirements_and_system_design.md) · [Unit 3](unit3_architecture_testing_maintenance.md) · [Unit 4](unit4_sqa_reliability_scm_case.md)
- Quick Revision Sheets: [Unit 1 Sheet](unit1_revision_sheet.md) · [Unit 2–4 Sheet](unit2_to_4_revision_sheet.md)
- Diagrams: [Unit 1 Diagrams](../Diagrams/unit1_sdlc_and_management_diagrams.md) · [Unit 2–4 Diagrams](../Diagrams/unit2_to_4_design_testing_sqa_diagrams.md)
- Solved Numericals & Verifiers: [Unit 1 Numericals](../Case-Studies/unit1_solved_numericals_and_case_studies.md) · [Unit 2–4 Numericals](../Case-Studies/unit2_to_4_solved_numericals_and_case_studies.md) · [Full Verifier](../Case-Studies/unit1_to_4_revision_verifier.py)

---

## 1. End-to-End Software Engineering Lifecycle Map

```text
Unit 1: Process, SDLC & Planning     (Feasibility, WBS, LOC/FP/COCOMO, Rayleigh, RMMM, CPM/PERT, EVM)
   |
   v
Unit 2: Requirements & System Design (RE 7 tasks, SRS IEEE 830, ERD/DFD/CFD/DD, Modularity, Cohesion/Coupling)
   |
   v
Unit 3: Architecture, Test & Maint.  (Data Warehouse, Styles, Transform/Transaction Map, White/Black-Box, V&V, Re-engg)
   |
   v
Unit 4: Quality, Reliability & Tools (Defect Amp/DRE, FTR, SSQA, MTBF/Availability, ISO 9001, SCM/CCB, I-CASE)
```

---

## 2. Master Formula Sheet (Units 1–4)

| Domain | Formula / Equation | Key Variables & Meaning |
| :--- | :--- | :--- |
| **Function Points** | $\text{UFP} = \sum (\text{Count}\times W),\quad \text{CAF} = 0.65 + 0.01\sum_{i=1}^{14}F_i,\quad \text{FP}=\text{UFP}\cdot\text{CAF}$ | `EI(3/4/6)`, `EO(4/5/7)`, `EQ(3/4/6)`, `ILF(7/10/15)`, `EIF(5/7/10)`; $\text{CAF}\in[0.65, 1.35]$ |
| **Halstead Metrics** | $n=n_1+n_2,\ N=N_1+N_2,\ V=N\log_2 n,\ D=\frac{n_1 N_2}{2 n_2},\ E=DV,\ T=\frac{E}{18},\ B=\frac{V}{3000}$ | Operator/operand counts; Stroud $S=18$ mental discriminations/sec |
| **COCOMO-81** | $E = a(\text{KLOC})^b \cdot \text{EAF},\quad D = c E^d,\quad SS=\frac{E}{D},\quad P=\frac{\text{KLOC}}{E}$ | Basic: Org `(2.4,1.05)`, Semi `(3.0,1.12)`, Emb `(3.6,1.20)`; $c=2.5$, $d\in\{0.38,0.35,0.32\}$ |
| **Rayleigh / Putnam** | $y(t)=\frac{K}{t_d^2} t e^{-t^2/(2t_d^2)},\quad L=C_k K^{1/3}t_d^{4/3} \implies K \propto t_d^{-4}$ | Peak at $t=t_d$ (`39.35%` effort before peak); `0.8x` schedule $\implies 2.44\times$ effort |
| **CPM / PERT** | $\text{Slack}=\text{LS}-\text{ES},\quad t_e=\frac{t_o+4t_m+t_p}{6},\quad \sigma^2=\left(\frac{t_p-t_o}{6}\right)^2,\quad Z=\frac{T_s-T_e}{\sigma_{\text{CP}}}$ | Critical Path = longest path ($\text{Slack}=0$) |
| **Earned Value (EVM)** | $SV=EV-PV,\quad CV=EV-AC,\quad SPI=\frac{EV}{PV},\quad CPI=\frac{EV}{AC},\quad EAC=\frac{BAC}{CPI}$ | Negative $SV/CV \implies$ late / over budget |
| **Risk Exposure** | $\text{RE}_i = P_i \times C_i$ | Rank descending; apply RMMM above cut-off line |
| **Arch. Complexity** | $C_{\text{HK}} = \text{len}\cdot(\text{fan-in}\cdot\text{fan-out})^2,\quad S=\text{fo}^2,\quad D=\frac{V}{\text{fo}+1}$ | Henry–Kafura information flow & Card–Glass structural/data complexity |
| **Cyclomatic Complexity** | $V(G) = R = E - N + 2 = P + 1$ | Exact size of independent basis path set |
| **Black-Box BVA** | Standard: $4n+1$, Robust: $6n+1$, Worst-Case: $5^n$, Robust WC: $7^n$ | $n$ = number of independent bounded input variables |
| **Defect Efficiency** | $\text{DRE} = \frac{E}{E + D},\qquad E_{\text{out}} = (1-\eta)\,k\,E_{\text{in}} + G_{\text{escaped}}$ | $E$ = pre-release defects caught, $D$ = post-release defects |
| **Defect Index (SSQA)** | $DI = \sum \frac{w_s S_i + w_m M_i + w_t T_i}{PS_i}$ | Severity-weighted defects per KLOC / FP ($w_s > w_m > w_t$) |
| **Reliability & Avail.** | $\text{MTBF}=\text{MTTF}+\text{MTTR},\quad A = \frac{\text{MTTF}}{\text{MTTF}+\text{MTTR}}\times 100\%$ | Musa Basic: $\lambda(\tau)=\lambda_0 e^{-(\lambda_0/\nu_0)\tau},\quad \mu(\tau)=\nu_0(1-e^{-(\lambda_0/\nu_0)\tau})$ |

---

## 3. Master Comparison Matrices

### A. Design Quality Scales (Unit 2)
- **Cohesion (Worst $\to$ Best):** `Coincidental < Logical < Temporal < Procedural < Communicational < Sequential < Functional`
- **Coupling (Best $\to$ Worst):** `No Direct < Data < Stamp < Control < External < Common (Global) < Content`

### B. Testing & Maintenance Taxonomy (Unit 3)
| Axis | Variants & Key Distinction |
| :--- | :--- |
| **White-Box** | Basis Path ($V(G)$ independent paths), Condition (BRO), Data-Flow (`DEF`/`USE`), Loop (`0, 1, 2, m, n-1, n, n+1`) |
| **Black-Box** | Equivalence Partitioning, Boundary Value Analysis, Graph-Based, Cause-Effect / Decision Tables, Orthogonal Array |
| **Integration** | Big-Bang vs Incremental: **Top-Down** (uses **Stubs**), **Bottom-Up** (uses **Drivers**), **Sandwich**, **Regression**, **Smoke** |
| **Acceptance** | **Alpha** (developer site, controlled) vs **Beta** (customer site, real world, unmonitored) |
| **System Tests** | **Recovery** (fault failover/MTTR), **Security** (penetration/auth), **Stress** (overload breaking point), **Performance** (latency/throughput) |
| **Debugging** | **Brute Force** (dumps/prints) vs **Backtracking** (trace backward) vs **Cause Elimination / Binary Partitioning** |
| **Maintenance** | **Corrective** (~20%, bugs), **Adaptive** (~25%, env changes), **Perfective** (~50%+, features), **Preventive** (~5%, re-engineering) |
| **Re-engineering** | **Reverse** (Code $\to$ Design), **Restructuring** (Code $\to$ Clean Code, same level), **Forward** (Design $\to$ Modernized Code) |

### C. Quality Standards, Reviews, SCM & CASE (Unit 4)
| Concept | Core Takeaways |
| :--- | :--- |
| **FTR vs Walkthrough** | FTR/Inspection = formal moderator, checklists, $\le 2$ hr, 3–5 members, issues list, **review product not producer**, no fixing inside meeting |
| **ISO 9001 vs CMM/CMMI** | ISO 9001 = binary Pass/Fail QMS audit (~CMM Level 2–3); CMM = 5 levels (`Initial -> Repeatable -> Defined -> Managed -> Optimizing`) |
| **SCM Pipeline** | Identify SCIs $\to$ Version Control (Check-out/in, Delta) $\to$ **Change Control (ECR $\to$ CCB $\to$ ECO $\to$ Baseline)** $\to$ **FCA/PCA Audits** $\to$ Status Accounting |
| **CASE & I-CASE** | **Upper** (analysis/design), **Lower** (code/test), **Cross-Lifecycle** (PM/SCM); I-CASE layers integrate **Data, Control, Presentation, Process** over **CASE Repository** |

---

## 4. Top 10 High-Probability Exam Traps

1. **COCOMO Intermediate vs Basic:** Basic Organic uses $a_b = 2.4$, Intermediate Organic uses $a_i = 3.2$; Basic Embedded uses $a_b = 3.6$, Intermediate Embedded uses $a_i = 2.8$ (`Semidetached` stays `3.0` in both!).
2. **Norden–Rayleigh Effort Split:** Only **39.35%** of total effort happens *before* peak time $t_d$; **60.65%** happens after $t_d$!
3. **DFD Balancing & Illegal Links:** Level-0 Context has **zero data stores**; never draw Store $\to$ Store, External $\to$ External, or External $\leftrightarrow$ Store without an intermediate process bubble.
4. **Stamp vs Data Coupling:** Passing an entire `Student` struct when only `roll_no` is needed is **Stamp Coupling** (not Data Coupling!).
5. **Cyclomatic Complexity Compound Conditions:** `if (A && B)` counts as **2 predicate nodes** (`P = 2`, $V(G) = 3$), NOT `1`, because short-circuiting creates two decision branches.
6. **Stub vs Driver:** **Top-Down** integration writes **Stubs** (dummy callees); **Bottom-Up** integration writes **Drivers** (dummy callers).
7. **Glen Myers' Testing Rule:** A *successful* test is one that **finds an undiscovered error**, not one that shows zero errors!
8. **Reverse Engineering vs Restructuring:** Reverse engineering extracts *higher-level design* from code; Restructuring cleans code *at the same abstraction level*. Neither alters external functionality.
9. **Cost of Quality:** External failure costs (post-release bugs) are $50\times\text{–}100\times$ higher than catching defects via FTRs in Requirements/Design.
10. **MTBF Formula:** $\text{MTBF} = \text{MTTF} + \text{MTTR}$ (people often confuse `MTBF` with `MTTF`—they are equal *only* when $\text{MTTR} \to 0$).
