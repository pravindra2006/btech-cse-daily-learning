# Software Engineering: Unit 1 — Quick Revision Sheet & Exam Q&A

High-yield pre-exam cheat sheet covering **Part A (Introduction, Characteristics, Software Crisis & SDLC Models)** and **Part B (Software Project Management, Metrics, COCOMO, Rayleigh Staffing, Team Topologies, RMMM, CPM/PERT & Earned Value Analysis)** for `PEC-CSE-311G`.

- Full Unit 1 Notes: [unit1_introduction_and_project_management.md](./unit1_introduction_and_project_management.md)
- ASCII Lifecycle & SPM Diagrams: [unit1_sdlc_and_management_diagrams.md](../Diagrams/unit1_sdlc_and_management_diagrams.md)
- Solved Numericals & Case Studies: [unit1_solved_numericals_and_case_studies.md](../Case-Studies/unit1_solved_numericals_and_case_studies.md)
- Automated Verifier Script: [unit1_revision_verifier.py](../Case-Studies/unit1_revision_verifier.py)

---

## Part A: Introduction & SDLC Models

### 1. Core Definitions & Characteristics
- **Software =** Programs + Data Structures + Documentation.
- **Product Types:** **Generic** (vendor-owned specs, open market) vs. **Customized / Bespoke** (customer-owned specs, contract).
- **Software Characteristics (Pressman):**
  1. **Engineered, not manufactured** (cost is in design/complexity, not replication).
  2. **Does not wear out** (no physical bathtub wear-out; instead suffers **change-induced deterioration spikes**).
  3. **Mostly custom-built** (moving toward reusable components/APIs, yet business logic remains bespoke).
- **Software Crisis (1960s):** Schedule/cost overruns, low quality, unmaintainable spaghetti code, unmet requirements, growing backlog $\implies$ sparked **1968 NATO Conference** & structured SE discipline.
- **Process Framework (5 Activities):** **Communication $\to$ Planning $\to$ Modeling $\to$ Construction $\to$ Deployment** (+ Umbrella activities: SQA, FTR, SCM, Risk, Tracking, Metrics).

### 2. SDLC Model Selection Cheat Sheet

| SDLC Model | Core Idea | Key Advantage | Key Trap / Limitation | Choose When... |
| :--- | :--- | :--- | :--- | :--- |
| **Classical Waterfall** | Sequential gates, no backward loop | Simple milestones, strong docs | Late working product; rigid | Requirements 100% frozen & clear |
| **Iterative Waterfall** | Waterfall + backward feedback paths | Enables **phase containment of errors** | Still slow to deliver working build | Stable scope needing upstream fixes |
| **Prototyping** | Quick throwaway/evolved mockup | Clarifies vague UI/requirements | Mistaking prototype for final product | Customer unsure of exact needs |
| **Incremental** | Staged delivery of functional slices | Early core business value | Architecture must handle future slices | Urgent core launch + phased features |
| **RAD** | 60–90 day component assembly | Extreme speed for MIS apps | Needs parallel teams & modular reuse | Fast business app, low technical risk |
| **Spiral (Boehm)** | 4 quadrants: Obj $\to$ **Risk** $\to$ Engg $\to$ Plan | Explicit risk resolution every loop | Expensive, needs risk expertise | Huge, mission-critical, high-risk R&D |
| **Agile / Scrum** | Short sprints, backlog, continuous demo | Welcomes late requirement changes | Hard to predict fixed long-term budget | Evolving SaaS / commercial products |

---

## Part B: Software Project Management Cheat Sheet

### 1. Concepts, Metrics & Size Estimation
- **The 4 P's:** **People** (most vital), **Product**, **Process**, **Project**; **$W^5HH$:** Why, What, When, Who, Where, How, How much.
- **Defect Removal Efficiency:** $\text{DRE} = \dfrac{E}{E + D}$ ($E$ = pre-release errors caught, $D$ = post-release defects).
- **LOC vs. Function Point (FP):**
  - **LOC:** Fast to automate post-coding, but **language-dependent**, penalizes concise code, unusable at SRS stage.
  - **FP (Albrecht):** Language-independent, SRS-stage metric:
    $$\text{UFP} = \sum (\text{Count} \times \text{Weight}), \qquad \text{CAF} = 0.65 + 0.01 \sum_{i=1}^{14} F_i, \qquad \text{FP} = \text{UFP} \times \text{CAF}$$
  - **FP Weights (Simple / Avg / Complex):** `EI` (`3/4/6`), `EO` (`4/5/7`), `EQ` (`3/4/6`), `ILF` (`7/10/15`), `EIF` (`5/7/10`).
- **Halstead's Software Science ($n_1, n_2, N_1, N_2$):**
  - $n = n_1 + n_2$, $\ N = N_1 + N_2$, $\ \hat{N} = n_1\log_2 n_1 + n_2\log_2 n_2$, $\ V = N\log_2 n$
  - $D = \dfrac{n_1}{2}\cdot\dfrac{N_2}{n_2}$, $\ L = \dfrac{1}{D}$, $\ E = D \times V$, $\ T = \dfrac{E}{18}$ sec, $\ B = \dfrac{V}{3000}$
- **3-Point Size / PERT Expected Value:** $S = \dfrac{S_{\text{opt}} + 4 S_m + S_{\text{pess}}}{6}$.

### 2. COCOMO-81 Constants & Equations
- **Basic:** $E = a_b(\text{KLOC})^{b_b}$ PM, $\quad D = c_b E^{d_b}$ months, $\quad SS = \dfrac{E}{D}$, $\quad P = \dfrac{\text{KLOC}}{E}$
- **Intermediate:** $E = a_i(\text{KLOC})^{b_i} \times \text{EAF}$, $\quad \text{EAF} = \prod_{k=1}^{15} \text{EM}_k$ (Product `3`, Hardware `4`, Personnel `5`, Project `3`).

| Mode | Basic $(a_b, b_b)$ | Intermediate $(a_i, b_i)$ | Duration $(c, d)$ | Project Profile |
| :--- | :---: | :---: | :---: | :--- |
| **Organic** | `(2.4, 1.05)` | `(3.2, 1.05)` | `(2.5, 0.38)` | Small, familiar, flexible |
| **Semidetached** | `(3.0, 1.12)` | `(3.0, 1.12)` | `(2.5, 0.35)` | Mixed team & constraints |
| **Embedded** | `(3.6, 1.20)` | `(2.8, 1.20)` | `(2.5, 0.32)` | Tight hardware/real-time constraints |

### 3. Staffing, Teams, Risk & Scheduling Formulas

| Topic | Key Formula / Rule | Exam Trap / Takeaway |
| :--- | :--- | :--- |
| **Norden–Rayleigh** | $y(t) = \dfrac{K}{t_d^2} t \, e^{-t^2/(2t_d^2)}$ | Peak at $t=t_d$; **$39.35\%$** effort before peak, **$\sim 60\%$** after! |
| **Putnam (SLIM)** | $L = C_k K^{1/3} t_d^{4/3} \implies K \propto t_d^{-4}$ | Compressing $t_d$ explodes effort ($0.8\,t_d \implies 2.44\times$ effort!) |
| **Brooks' Law** | Comm links $= \dfrac{n(n-1)}{2}$ | Adding people late slows project via mentoring + quadratic links |
| **Team Structures** | **DD** (egoless) / **CD** (mixed) / **CC** (Chief Prog.) | DD = creative/small; CD = modular medium/large; CC = tight deadline |
| **Risk (RMMM)** | $\text{RE} = P \times C$ | **Mitigate** (before), **Monitor** (indicators), **Manage** (contingency) |
| **CPM** | $\text{EF} = \text{ES}+t$, $\text{LS} = \text{LF}-t$, $\text{Slack} = \text{LS}-\text{ES}$ | Critical Path = longest path, **all activities have $\text{Slack} = 0$** |
| **PERT** | $t_e = \dfrac{t_o + 4t_m + t_p}{6}$, $\sigma^2 = \left(\dfrac{t_p - t_o}{6}\right)^2$ | $\sigma_{\text{CP}} = \sqrt{\sum_{i \in \text{CP}} \sigma_i^2}$, $\ Z = \dfrac{T_s - T_e}{\sigma_{\text{CP}}}$ |
| **Earned Value** | $SV = EV - PV$, $\ CV = EV - AC$, $\ SPI = \dfrac{EV}{PV}$, $\ CPI = \dfrac{EV}{AC}$ | $EAC = \dfrac{BAC}{CPI}$; $SV<0 \implies$ late, $CV<0 \implies$ over budget |

---

## Part C: 2.5-Mark Rapid-Fire Exam Q&A

1. **Difference between Generic and Customized software products?**
   - Generic products are built for the open market with vendor-controlled requirements (e.g., MS Excel); customized products are built for one client under an SRS contract (e.g., hospital ERP).
2. **What is the "software crisis" and when was SE coined?**
   - The 1960s crisis of late, over-budget, buggy, unmaintainable software. "Software Engineering" was coined at the **1968 NATO Conference** in Garmisch.
3. **Why is Iterative Waterfall better than Classical Waterfall?**
   - It adds backward feedback loops between phases, enabling **phase containment of errors** instead of letting early requirements/design mistakes propagate into testing and maintenance.
4. **What distinguishes Boehm's Spiral Model from all earlier models?**
   - Every cycle contains a dedicated quadrant for **risk analysis and mitigation** (via prototyping/simulation) before committing to full engineering.
5. **What is Wideband Delphi estimation?**
   - An anonymous multi-round expert estimation method (coordinator aggregates estimates + discussion round) that removes dominance/bandwagon bias.
6. **What is the range of CAF (VAF) in Function Point analysis?**
   - Since $0 \le F_i \le 5$ across 14 factors ($0 \le \sum F_i \le 70$), $\text{CAF} = 0.65 + 0.01\sum F_i$ lies in **$[0.65,\ 1.35]$** ($\pm 35\%$ adjustment).
7. **Compare Chief Programmer (CC) vs. Democratic Decentralized (DD) teams.**
   - Chief Programmer centralizes architecture/decisions around one lead ($n-1$ links, fast for predictable deadlines); DD shares leadership peer-to-peer ($n(n-1)/2$ links, great for complex R&D, poor scalability).
8. **What is the CTC format in Risk Refinement?**
   - **Condition–Transition–Consequence:** *"Given that [condition], then there is concern that (possibly) [consequence]."*
