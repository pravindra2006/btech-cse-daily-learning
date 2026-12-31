# Software Engineering: Unit 2–4 Quick Revision Sheet & Exam Q&A

High-yield pre-exam cheat sheet covering **Unit 2 (Requirements Engineering, Structured Analysis & Modular System Design)**, **Unit 3 (Architectural Design, White/Black-Box Testing, Debugging & Re-engineering)**, and **Unit 4 (SQA, Defect Amplification, FTR, SSQA, Reliability, ISO 9001, SCM & CASE)** for `PEC-CSE-311G`.

- Unit 2 Notes: [unit2_requirements_and_system_design.md](./unit2_requirements_and_system_design.md)
- Unit 3 Notes: [unit3_architecture_testing_maintenance.md](./unit3_architecture_testing_maintenance.md)
- Unit 4 Notes: [unit4_sqa_reliability_scm_case.md](./unit4_sqa_reliability_scm_case.md)
- Full Unit 1–4 Summary: [unit1_to_4_full_revision_summary.md](./unit1_to_4_full_revision_summary.md)
- Diagrams: [unit2_to_4_design_testing_sqa_diagrams.md](../Diagrams/unit2_to_4_design_testing_sqa_diagrams.md)
- Solved Numericals & Case Studies: [unit2_to_4_solved_numericals_and_case_studies.md](../Case-Studies/unit2_to_4_solved_numericals_and_case_studies.md)

---

## Unit 2: Requirements Analysis & System Design

### 1. Requirements Engineering & IEEE 830 SRS
- **7 RE Tasks:** Inception $\to$ Elicitation $\to$ Elaboration $\to$ Negotiation $\to$ Specification $\to$ Validation $\to$ Management.
- **8 Qualities of a Good SRS (IEEE 830):** Correct, Unambiguous, Complete, Consistent, Ranked (importance/stability), Verifiable, Modifiable, Traceable (forward + backward).
- **Prototyping:** **Throwaway** (clarify vague reqs, discard code!) vs **Evolutionary** (build real architecture incrementally).

### 2. Structured Analysis Artifacts & Data Dictionary
| Artifact | Focus | Key Notation / Rules |
| :--- | :--- | :--- |
| **ERD** | Data objects & relationships | Entity (rect), Attribute (ellipse), Relationship (diamond), Cardinality (`1:1`, `1:N`, `M:N`) & Modality (`0/1`) |
| **DFD** | Functional flow & transforms | External Entity (rect), Process (circle), Data Flow (arrow), Data Store (open rect). **Level-0 Context = 1 bubble, NO stores!** |
| **CFD / CSPEC** | Real-time control & states | Dashed control arrows + Control bar; uses **STD** (`Event / Action`) and **Process Activation Table (PAT)** |
| **PSPEC** | Leaf-process internal logic | **Structured English**, **Decision Tables**, **Decision Trees** |
| **Data Dictionary** | Formal data definitions | `=` composed of, `+` and, `[a\|b]` OR, `{x}` repetition, `(x)` optional, `*note*` comment |

- **Illegal DFD Flows:** Store $\to$ Store, External $\to$ External, External $\leftrightarrow$ Store (must pass through a process!), Black-hole process (no outputs), Miracle process (no inputs).

### 3. System Design Concepts, Cohesion & Coupling
- **Pressman's 9 Concepts:** Abstraction (procedural/data/control), Stepwise Refinement, Modularity ($M_{\text{opt}}$ balances module dev vs integration cost), Software Architecture, Control Hierarchy (depth, width, **fan-out**, **fan-in**), Structural Partitioning (horizontal vs vertical factoring), Data Structure, Software Procedure, **Information Hiding (Parnas)**.
- **Cohesion Scale (Intra-module, Worst $\to$ Best):**
  $$\text{Coincidental} < \text{Logical} < \text{Temporal} < \text{Procedural} < \text{Communicational} < \text{Sequential} < \mathbf{Functional}$$
- **Coupling Scale (Inter-module, Best $\to$ Worst):**
  $$\mathbf{No\ Direct} < \mathbf{Data} < \text{Stamp} < \text{Control} < \text{External} < \text{Common (Global)} < \text{Content (Worst!)}$$

---

## Unit 3: Architectural Design, Testing & Maintenance

### 1. Architecture, Data Design & Structured Design Mapping
- **OLTP vs Data Warehouse (OLAP):** OLTP = normalized current transactions; Warehouse = **Subject-oriented, Integrated, Time-variant, Non-volatile**, ETL pipeline, **Star/Snowflake** schema.
- **Architectural Styles:** Data-Centered (Repository), Data-Flow (Pipe-and-Filter), Call-and-Return, Object-Oriented, Layered.
- **Architectural Complexity:**
  - Henry–Kafura: $C_{\text{HK}} = \text{length} \times (\text{fan-in} \times \text{fan-out})^2$
  - Card–Glass: $S_i = \text{fan-out}^2, \quad D_i = \dfrac{V_i}{\text{fan-out}+1}, \quad C_T = \sum (S_i + D_i)$
- **Transform Flow vs Transaction Flow:**
  - **Transform Flow:** `Incoming -> Transform Center -> Outgoing` $\to$ **Transform Mapping** (Executive + Input/Transform/Output controllers).
  - **Transaction Flow:** `Reception -> Transaction Center (Dispatcher) -> Multiple Action Paths` $\to$ **Transaction Mapping**.

### 2. White-Box vs Black-Box Testing & Strategies
- **McCabe's Cyclomatic Complexity:** $V(G) = R = E - N + 2 = P + 1$ (compound `A && B` splits into 2 predicates!).
- **Control Structure Testing:** Condition (Branch, Domain, **BRO**), Data-Flow (`DEF`/`USE` chains), Loop Testing (`0, 1, 2, m, n-1, n, n+1`).
- **Black-Box Bounds:**
  - **Standard BVA:** $4n + 1$ (`min, min+1, nom, max-1, max`)
  - **Robust BVA:** $6n + 1$ (adds `min-1, max+1`)
  - **Worst-Case BVA:** $5^n$ (Robust Worst-Case: $7^n$)
- **V&V & Testing Hierarchy:**
  - **Verification:** *"Building the product right?"* (static reviews + unit/integration).
  - **Validation:** *"Building the right product?"* (dynamic system/acceptance tests).
  - **Scaffolding:** **Stubs** simulate *called* subprograms (**Top-Down**); **Drivers** simulate *calling* callers (**Bottom-Up**).
  - **Alpha vs Beta:** Alpha = developer site (controlled); Beta = customer site (live, unmonitored).
  - **System Tests:** Recovery, Security, Stress, Performance.
- **Debugging:** Brute force (logs) $\to$ Backtracking $\to$ Cause Elimination / Binary Partitioning.
- **Maintenance & Re-engineering:** Corrective (~20%), Adaptive (~25%), Perfective (~50%+), Preventive (~5%).
  - **Reverse Engg:** Code $\to$ Design *(abstraction UP, behavior unchanged)*.
  - **Restructuring:** Code $\to$ Clean Code *(same abstraction level, behavior unchanged)*.
  - **Forward Engg:** Recovered/updated Design $\to$ Modernized Code *(abstraction DOWN)*.

---

## Unit 4: SQA, Reliability, ISO 9000, SCM & CASE

### 1. Quality, Defect Amplification, FTR & SSQA
- **Cost of Quality:** Prevention + Appraisal + Internal Failure + External Failure.
- **Defect Cost Escalation:** Requirements ($1\times$) $\to$ Design ($3\text{–}6\times$) $\to$ Code ($10\times$) $\to$ System Test ($20\text{–}40\times$) $\to$ Field ($50\text{–}100\times$).
- **DRE:** $\text{DRE} = \dfrac{E}{E + D}$ ($E$ = pre-release found, $D$ = post-release customer defects).
- **FTR Rules:** 3–5 reviewers, $\le 2$ hrs prep & meeting, **review product not producer**, detect issues (don't solve in meeting), outputs = **Summary Report** + **Issues List**, outcome = **Accept / Reject / Accept Provisionally**.
- **SSQA:** **Pareto 80/20** root-cause elimination + **Defect Index** $DI = \sum \dfrac{w_s S_i + w_m M_i + w_t T_i}{PS_i}$ + **Six Sigma DMAIC** ($\le 3.4$ DPMO).

### 2. Reliability, ISO 9001, SCM & CASE
- **Reliability Formulas:**
  $$\text{MTBF} = \text{MTTF} + \text{MTTR}, \qquad \text{Availability } (A) = \frac{\text{MTTF}}{\text{MTTF} + \text{MTTR}} \times 100\%$$
  - Musa Basic Execution Time: $\lambda(\tau) = \lambda_0 e^{-(\lambda_0/\nu_0)\tau}$, $\quad \mu(\tau) = \nu_0(1 - e^{-(\lambda_0/\nu_0)\tau})$.
- **ISO 9001 vs CMM:** ISO 9001 = pass/fail QMS audit (*"Say what you do, do what you say, prove it"*); CMM/CMMI = 5 maturity levels (`Initial, Repeatable, Defined, Managed, Optimizing`).
- **SCM 5 Tasks:** Identification $\to$ Version Control (Check-in/Check-out, Delta) $\to$ Change Control (**ECR $\to$ CCB $\to$ ECO $\to$ New Baseline**) $\to$ Configuration Audit (**FCA + PCA**) $\to$ Status Accounting.
- **CASE Taxonomy:** **Upper CASE** (analysis/design), **Lower CASE** (code/test), **Cross-Lifecycle CASE** (PM/SCM/SQA); **I-CASE** integrates via **Data, Control, Presentation, Process** layers around a **CASE Repository**.

---

## Rapid-Fire 2.5-Mark Exam Q&A (Units 2–4)

1. **Why must Level-0 Context DFD have zero Data Stores?**
   - Level-0 treats the entire software as one black-box bubble interacting only with external entities; internal data stores are exposed starting at Level-1.
2. **Which Cohesion is best and which Coupling is worst?**
   - **Functional Cohesion** is best (single focused purpose); **Content Coupling** is worst (directly modifying another module's internal code/data).
3. **What is "tramp data" during Structure Chart refinement?**
   - Data passed through intermediate control modules solely because a deeply nested module needs it—eliminated by proper factoring or packaging.
4. **Difference between Regression Testing and Smoke Testing?**
   - **Regression testing** re-runs existing tests after edits to ensure no new bugs crept into unchanged behavior. **Smoke testing** runs a quick daily build sanity check verifying core critical paths don't crash before deeper QA.
5. **Difference between Functional Configuration Audit (FCA) and Physical Configuration Audit (PCA)?**
   - **FCA** verifies all functional/performance tests pass against the baseline; **PCA** verifies all required source files, binaries, docs, and release artifacts are physically present and consistent.
6. **What are the 4 integration dimensions in an I-CASE environment?**
   - **Data Integration** (shared repository), **Control Integration** (tool messaging), **Presentation Integration** (uniform UI), and **Process Integration** (enforced SDLC workflow).
