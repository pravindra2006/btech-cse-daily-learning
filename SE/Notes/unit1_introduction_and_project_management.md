# Software Engineering (`PEC-CSE-311G`): Unit 1 — Introduction & Software Project Management

Comprehensive syllabus notes for **Unit 1** of **Software Engineering (`PEC-CSE-311G`)**, aligned with **Pressman** (*Software Engineering: A Practitioner's Approach*) and **Rajib Mall** (*Fundamentals of Software Engineering*).

- Quick Pre-Exam Sheet: [unit1_revision_sheet.md](./unit1_revision_sheet.md)
- ASCII Lifecycle & SPM Diagrams: [unit1_sdlc_and_management_diagrams.md](../Diagrams/unit1_sdlc_and_management_diagrams.md)
- Solved Numericals & Case Studies: [unit1_solved_numericals_and_case_studies.md](../Case-Studies/unit1_solved_numericals_and_case_studies.md)
- Automated Numerical Verifier: [unit1_revision_verifier.py](../Case-Studies/unit1_revision_verifier.py)

---

## Syllabus Topics Covered

### Part A — Introduction
1. [Software, Software Products & Evolving Role of Software](#1-software-software-products-and-evolving-role)
2. [Software Characteristics (Hardware vs. Software)](#2-software-characteristics)
3. [Software Applications](#3-software-applications)
4. [The Software Crisis & Emergence of Software Engineering](#4-software-crisis-and-emergence-of-software-engineering)
5. [The Software Process (Generic Framework & Umbrella Activities)](#5-the-software-process)
6. [Software Life Cycle Models (SDLC)](#6-software-life-cycle-models-sdlc)

### Part B — Software Project Management (SPM)
7. [Project Management Concepts (The 4 P's & W5HH)](#7-project-management-concepts)
8. [Software Process and Project Metrics](#8-software-process-and-project-metrics)
9. [Project Planning & Scope Decomposition](#9-project-planning-and-scope-decomposition)
10. [Project Size Estimation Metrics (LOC, FP & Halstead)](#10-project-size-estimation-metrics)
11. [Project Estimation & Empirical Estimation Techniques](#11-project-estimation-and-empirical-techniques)
12. [COCOMO — A Heuristic Estimation Technique](#12-cocomo-heuristic-estimation-model)
13. [Staffing Level Estimation (Norden–Rayleigh & Putnam)](#13-staffing-level-estimation)
14. [Team Structures & Staffing](#14-team-structures-and-staffing)
15. [Risk Analysis and Management (RMMM)](#15-risk-analysis-and-management)
16. [Project Scheduling and Tracking (Gantt, CPM/PERT & EVA)](#16-project-scheduling-and-tracking)

### Exam Preparation
17. [High-Yield University Exam & Viva Q&A](#17-high-yield-exam--viva-qa)

---

# Part A: Introduction

## 1. Software, Software Products, and Evolving Role

### What is Software?
Software is more than just executable program code. According to **Roger Pressman**, software comprises three elements:
1. **Instructions (Computer Programs):** Executable logic that provides desired features, function, and performance when run.
2. **Data Structures:** Enable programs to store and manipulate information effectively.
3. **Documents (Documentation):** Descriptive information (SRS, design docs, user manuals, test logs) explaining operation and use.

### Software Products
Software products are generally classified into two categories (Ian Sommerville):

| Product Type | Definition | Specification Ownership | Examples |
| :--- | :--- | :--- | :--- |
| **Generic Products** | Stand-alone systems developed for the open market and sold to any customer | Owned by the **software vendor** (market-driven updates) | MS Word, Adobe Photoshop, Oracle DB, IntelliJ IDEA |
| **Customized (Bespoke) Products** | Commissioned by a specific customer to solve a specific business problem | Owned by the **customer** (contract/SRS-driven) | Hospital billing system, railway reservation, enterprise ERP module |

### Evolving Role of Software
Software plays a **dual role**:
- **As a Product:** Delivers computing potential across phones, PCs, and mainframes; transforms, produces, manages, and displays information.
- **As a Vehicle for Delivering a Product:** Acts as the control layer for hardware (operating systems), communication infrastructure (networks, routers), and other software creation tools (compilers, IDEs, cloud platforms).

**Historical Evolution (Four Eras — Pressman):**
1. **First Era (1950s–mid-1960s):** Batch orientation, limited distribution, custom software written by hardware engineers; hardware dominated cost.
2. **Second Era (mid-1960s–late 1970s):** Multiuser/real-time systems, DBMS, rise of **software products** and early **software crisis** as maintenance effort exploded.
3. **Third Era (late 1970s–late 1980s):** Distributed systems, embedded intelligence, low-cost PC hardware, wide commercial use of microprocessors.
4. **Fourth Era (1990s–Present):** Powerful desktop/cloud networks, object-oriented & agile methods, web/mobile apps, microservices, and AI-driven systems.

---

## 2. Software Characteristics

Software is **logical** rather than physical, giving it three defining characteristics (Pressman):

1. **Software is developed or engineered; it is not manufactured in the classical sense.**
   - Manufacturing introduces quality defects on an assembly line (material flaws, tooling drift). Software copies are identical; high costs concentrate in **engineering design and complexity**, not raw material replication.
2. **Software does not "wear out."**
   - Physical hardware follows the **Bathtub Curve**: high initial failure ("infant mortality"), low steady-state failure, then rising failure due to dust, friction, heat, and aging.
   - Software is immune to physical wear. Ideally, once early defects are fixed, failure rate flattens. In reality, **change requests introduce side-effect defects** (spikes in the actual failure curve), causing software to **deteriorate** over time until refactoring or replacement becomes necessary.
3. **Although the industry is moving toward component-based construction, most software continues to be custom-built.**
   - Hardware engineers assemble systems from standardized off-the-shelf ICs with well-defined interfaces. Software increasingly uses libraries/APIs/components, yet core business logic remains custom-built.

---

## 3. Software Applications

Pressman groups software applications into seven major domains:
1. **System Software:** Infrastructure programs servicing other programs — OS kernels, compilers, editors, device drivers, file utilities.
2. **Application Software:** Stand-alone programs solving specific business or user needs — payroll, POS, inventory, banking ledgers.
3. **Engineering & Scientific Software:** Number-crunching simulations — CAD/CAM, computational fluid dynamics, weather modeling, circuit simulation.
4. **Embedded Software:** Resides inside read-only memory/microcontrollers of non-PC products — automotive ABS, microwave timers, avionics, smart meters.
5. **Product-Line Software:** Focuses on limited capabilities for mass consumer/business markets — word processors, spreadsheets, multimedia tools, personal finance.
6. **Web / Cloud Applications:** Network-centric, browser/API-delivered distributed software integrating hypermedia, databases, and microservices.
7. **Artificial Intelligence Software:** Non-numerical heuristic/learning algorithms — expert systems, pattern recognition, NLP, robotics, neural networks.
8. **Real-Time Software *(often listed explicitly)*:** Monitors, analyzes, and controls real-world events within strict timing deadlines (**hard real-time** vs. **soft real-time**).

---

## 4. Software Crisis and Emergence of Software Engineering

### What is the Software Crisis?
During the late 1960s, hardware capacity grew exponentially (Moore's Law), enabling much larger software ambitions—but ad-hoc ("code-and-fix") programming broke down. The **Software Crisis** refers to the persistent inability to build reliable, maintainable software on time and within budget.

**Classic Symptoms:**
- **Schedule and cost overruns** (projects routinely finished years late or cancelled).
- **Unreliable, low-quality software** crashing in production.
- **Software often failed to meet user requirements.**
- **Software was unmaintainable** ("spaghetti code" with high coupling and no documentation).
- **Growing software backlog** (demand for software far outpaced skilled engineering supply).

**Root Causes:**
- Absence of systematic requirements engineering, modular design, or quantitative estimation.
- Rapid growth in problem size and complexity without matching engineering tools.
- Overemphasis on coding ("build-and-fix") while neglecting planning, reviews, and testing.
- Poor communication between customers and developers.

### Emergence of Software Engineering
- Coined at the **1968 NATO Software Engineering Conference** in Garmisch, Germany (chaired by F. L. Bauer).
- **IEEE Definition:** *Software Engineering is the application of a systematic, disciplined, quantifiable approach to the development, operation, and maintenance of software.*
- Transitioned development from **exploratory "build-and-fix" programming** to structured life-cycle models, modular/OO design, formal QA, metrics, and automated tooling.

---

## 5. The Software Process

A **software process** is a structured framework of activities, actions, and tasks required to build high-quality software.

### Pressman's Layered Technology View
```text
+-----------------------------------------------------+
|                       Tools                         |  <- Automated support (IDEs, Git, CASE)
+-----------------------------------------------------+
|                      Methods                        |  <- Technical "how-to" (Modeling, Design, Testing)
+-----------------------------------------------------+
|                      Process                        |  <- Glue: Framework activities, milestones, QA
+-----------------------------------------------------+
|                A Quality Focus                      |  <- Bedrock (TQM, Six Sigma, Continuous Improvement)
+-----------------------------------------------------+
```

### Generic Process Framework (5 Activities)
1. **Communication:** Stakeholder collaboration, requirements gathering, defining scope and features.
2. **Planning:** Work breakdown, technical tasks, risk identification, resource/cost/schedule estimation.
3. **Modeling:** Creating analysis (requirements) and design models to understand behavior and architecture before coding.
4. **Construction:** Code generation (manual or automated) and multi-level testing (unit, integration, system) to uncover errors.
5. **Deployment:** Delivery to customer, installation, training, feedback collection, and ongoing maintenance.

### Umbrella Activities (Applied Across the Entire Process)
- Software Project Tracking and Control
- Risk Management
- Software Quality Assurance (SQA)
- Formal Technical Reviews (FTR)
- Measurement & Metrics Collection
- Software Configuration Management (SCM)
- Reusability Management
- Work Product Preparation and Production

---

## 6. Software Life Cycle Models (SDLC)

An **SDLC (Software Development Life Cycle) Model** prescribes the sequence of phases, deliverables, entry/exit criteria, and feedback loops from inception to retirement.

### 6.1 Build-and-Fix (Exploratory) Model
- Write code immediately and patch until the customer is satisfied.
- **Verdict:** Works only for trivial throwaway scripts (< a few hundred lines); leads to unmaintainable architecture and exponential defect cost.

### 6.2 Classical Waterfall Model (Winston Royce, 1970)
Linear, sequential progression:
`Feasibility Study -> Requirements Analysis & SRS -> Design -> Coding & Unit Testing -> Integration & System Testing -> Maintenance`
- **Strengths:** Simple, disciplined milestones, clear documentation gates, works well when requirements are **stable and well-understood**.
- **Weaknesses:** **No backward feedback** to earlier phases; working software appears only very late; poor tolerance for changing requirements; "blocking states" leave specialists idle.

### 6.3 Iterative Waterfall Model
- Adds **feedback paths** from every phase back to preceding phases so defects discovered later (e.g., design flaws found during coding/testing) can be corrected cleanly in upstream documents.
- **Phase Containment of Errors:** Principle of detecting and fixing errors inside the same phase where they originate (because fixing a requirements defect in maintenance can cost $50\times$–$100\times$ more than fixing it during requirements review).

### 6.4 Prototyping Model
- Rapidly builds a **throwaway** or **evolutionary prototype** (UI mockups, core workflows) to elicit and validate unclear requirements with the customer before full construction.
- **Steps:** Communication $\to$ Quick Plan $\to$ Modeling Quick Design $\to$ Construction of Prototype $\to$ Deployment, Delivery & Feedback $\to$ Refined Requirements $\to$ Production Engineering.
- **Risk/Trap:** Customers may mistake a rough prototype for production-ready software; management may resist throwing away quick-and-dirty prototype code.

### 6.5 Incremental Process Model
- Combines linear sequences in staggered fashion: delivers software as a series of **increments** (Increment 1 = core product, Increment 2 = supplementary features, etc.).
- **Strengths:** Early operational capability for customers; manageable team size; lower initial risk; easy to prioritize core business value.

### 6.6 Evolutionary Process Models (Spiral & Concurrent)
#### Boehm's Spiral Model (1988)
Combines iterative prototyping with systematic waterfall control—driven explicitly by **risk analysis**. Each loop (spiral cycle) moves through **four quadrants**:
1. **Quadrant 1 — Determine Objectives, Alternatives & Constraints:** Identify functionality, performance, and candidate designs.
2. **Quadrant 2 — Evaluate Alternatives, Identify & Resolve Risks:** Perform risk analysis, build prototypes/simulations to mitigate key uncertainties.
3. **Quadrant 3 — Develop & Verify Next-Level Product:** Engineering phase (requirements, design, code, test) depending on remaining risk.
4. **Quadrant 4 — Plan Next Phase:** Review progress with customer and commit to the next spiral loop.
- **Best for:** Large, complex, mission-critical, high-risk systems.
- **Limitation:** Demands strong risk-assessment expertise; overkill for small low-risk projects.

### 6.7 Rapid Application Development (RAD) Model
- High-speed adaptation of the linear/incremental model using **component-based construction**, visual tools, and parallel teams to deliver business systems in **60–90 days**.
- **Phases:** Business Modeling $\to$ Data Modeling $\to$ Process Modeling $\to$ Application Generation $\to$ Testing & Turnover.
- **Limitations:** Requires modularizable problem + large enough staff for parallel teams + strong customer commitment; **unsuitable when high performance or non-standard technical risk is high**.

### 6.8 V-Model (Verification & Validation)
- Maps every left-side development phase directly to a corresponding right-side test planning/execution phase:
  - Requirements $\leftrightarrow$ Acceptance Testing
  - Architectural Design $\leftrightarrow$ System Testing
  - Component Design $\leftrightarrow$ Integration Testing
  - Coding (vertex of the V) $\leftrightarrow$ Unit Testing

### 6.9 Agile & Scrum (Modern Perspective)
- **Agile Manifesto Values:** Individuals & interactions over processes/tools; Working software over comprehensive documentation; Customer collaboration over contract negotiation; Responding to change over following a plan.
- **Scrum:** Fixed-length iterations (**Sprints**, 1–4 weeks), **Product Backlog**, **Sprint Backlog**, roles (**Product Owner, Scrum Master, Dev Team**), **Daily Standup**, **Sprint Review & Retrospective**.

### SDLC Model Comparison Matrix

| Model | Requirements Stability | Risk Handling | Early Working Product? | Ideal Project Type |
| :--- | :---: | :---: | :---: | :--- |
| **Classical Waterfall** | Very High (fixed) | Poor | No (very late) | Well-understood small/legacy projects |
| **Iterative Waterfall** | High | Moderate | No | Predictable enterprise projects needing feedback loops |
| **Prototyping** | Low / Unclear | Moderate | Prototype only | Novel UI/UX or vague customer needs |
| **Incremental** | Moderate–High | Moderate | **Yes (per increment)** | Staged rollouts needing early core value |
| **RAD** | High (modular) | Low | **Yes (60–90 days)** | Time-critical business MIS with reusable components |
| **Spiral (Boehm)** | Low–Moderate | **Excellent** | **Yes (prototypes/builds)** | Large, expensive, high-risk R&D / defense / critical systems |
| **Agile / Scrum** | **Dynamic / Changing** | High (continuous) | **Yes (every sprint)** | Fast-moving commercial/SaaS products |

---

# Part B: Software Project Management (SPM)

## 7. Project Management Concepts

Effective software project management focuses on **The 4 P's** (Pressman):
1. **People:** Most critical factor — stakeholders, project managers, team leads, engineers, end-users. (People Capability Maturity Model — **P-CMM**).
2. **Product:** Scope, objectives, context, alternatives, technical/management constraints, functional and non-functional decomposition.
3. **Process:** Framework activities, milestones, work products, SQA checkpoints tailored to product & team.
4. **Project:** Planning, tracking, risk management, and controlling schedules/budgets to avoid runaway failure.

### Barry Boehm's $W^5HH$ Principle
Seven management questions that define a complete project plan:
- **Why** is the system being developed? (Business justification)
- **What** will be done? (Tasks and deliverables)
- **When** will it be done? (Schedule and milestones)
- **Who** is responsible for each function? (Roles and ownership)
- **Where** are they organizationally located? (Team, customer, vendors)
- **How** will the job be done technically and managerially? (Strategy & tools)
- **How much** of each resource is needed? (Effort, budget, headcount)

---

## 8. Software Process and Project Metrics

- **Measure:** Quantitative indication of extent, amount, dimension, capacity, or size of an attribute.
- **Metric:** Quantitative measure of the degree to which a system, component, or process possesses a given attribute (e.g., defects per KLOC).
- **Indicator:** A metric or combination of metrics providing insight into the software process, project, or product to guide management decisions.

### Direct vs. Indirect Measures
- **Direct Measures:** Measured directly from the artifact/process — LOC produced, execution speed, memory usage, defects reported, cost, effort.
- **Indirect Measures:** Derived quality attributes — functionality, complexity, reliability, efficiency, maintainability.

### Process vs. Project vs. Product Metrics
- **Process Metrics:** Collected across **all projects** over long periods to improve the organization's software process (e.g., defect removal efficiency $\text{DRE} = \frac{E}{E + D}$, where $E$ = errors found before delivery, $D$ = defects found after delivery).
- **Project Metrics:** Tactical metrics used by a project manager **during a single project** to track progress, adjust schedules, and mitigate risks (e.g., effort variance, schedule slippage, cost variance).
- **Product Metrics:** Measure characteristics of the deliverables themselves (e.g., Function Points, Cyclomatic Complexity, CK OO metrics).

---

## 9. Project Planning and Scope Decomposition

Project planning begins **before technical work starts**, is refined iteratively as requirements clarify, and is documented in the **Software Project Management Plan (SPMP)**.

### Key Planning Steps
1. **Feasibility Study:**
   - **Technical Feasibility:** Do required technology, hardware, and skills exist?
   - **Economic Feasibility (Cost–Benefit Analysis):** Do projected benefits (ROI, payback period) justify development & maintenance costs?
   - **Operational Feasibility:** Will end-users accept and operate the system within organizational culture?
   - **Schedule Feasibility:** Can it be delivered within realistic market/contract deadlines?
2. **Scope Definition:** Bounds what the software *will* and *will not* do (context, information objectives, functions, performance).
3. **Problem & Process Decomposition (Work Breakdown Structure — WBS):**
   - **Product Decomposition:** Breaks software into major functional modules/subsystems.
   - **Process Decomposition:** Maps framework tasks onto functions via a **Task Matrix** (tasks $\times$ functions).
   - **WBS:** Hierarchical tree decomposing project deliverables into manageable **work packages** for estimation and scheduling.

---

## 10. Project Size Estimation Metrics

Accurate size estimation is the foundation of effort, cost, and schedule estimation.

### 10.1 Lines of Code (LOC / KLOC)
Counts non-comment, non-blank source lines (`KLOC = LOC / 1000`).
- **Size-Oriented Metrics Derived from LOC:**
  - Productivity $= \dfrac{\text{KLOC}}{\text{Effort (PM)}}$
  - Quality $= \dfrac{\text{Defects}}{\text{KLOC}}$
  - Cost $= \dfrac{\text{Total Cost}}{\text{KLOC}}$
  - Documentation $= \dfrac{\text{Pages of Docs}}{\text{KLOC}}$
- **Pros:** Easy to count automatically once code exists; intuitive physical unit.
- **Cons:** **Language-dependent** (100 lines of Python $\ne$ 100 lines of C/Assembly); **penalizes concise, well-factored code**; nearly impossible to estimate accurately before design/coding; ignores non-coding complexity (UI, DB schemas).

### 10.2 Function Point (FP) Metric (Allan Albrecht, 1979)
Measures **functional size delivered to the user** directly from requirements/SRS, independent of programming language!

#### Step 1: Count 5 Information Domain Values & Compute Unadjusted FP (UFP)

| Information Domain Parameter | Simple | Average | Complex |
| :--- | :---: | :---: | :---: |
| **External Inputs (EI)** — user/system data inputs altering internal data | 3 | 4 | 6 |
| **External Outputs (EO)** — reports, screens, error msgs with derived data | 4 | 5 | 7 |
| **External Inquiries (EQ)** — interactive input prompting immediate retrieval | 3 | 4 | 6 |
| **Internal Logical Files (ILF)** — logical data groups maintained inside app | 7 | 10 | 15 |
| **External Interface Files (EIF)** — data files referenced by app but owned externally | 5 | 7 | 10 |

$$\text{UFP} = \sum_{i=1}^{5} (\text{Count}_i \times \text{Weight}_i)$$

#### Step 2: Compute Value Adjustment Factor (VAF / CAF)
Rate **14 General System Characteristics ($F_1 \dots F_{14}$)** from `0` (not present) to `5` (essential):
*(Data communications, Distributed processing, Performance, Heavily used configuration, Transaction rate, Online data entry, End-user efficiency, Online update, Complex processing, Reusability, Installation ease, Operational ease, Multiple sites, Facilitate change)*

$$\text{CAF (VAF)} = 0.65 + 0.01 \sum_{i=1}^{14} F_i \qquad (\text{Range: } 0.65 \text{ to } 1.35)$$

#### Step 3: Adjusted Function Points
$$\text{FP} = \text{UFP} \times \text{CAF}$$

- **Pros:** **Language-independent**, computable early from SRS, aligns with user-visible value.
- **Cons:** Subjective weighting (`Simple/Avg/Complex`) and $F_i$ scoring; weaker for compute-heavy scientific/real-time systems (addressed by **Feature Points**, which add an *Algorithms* count).

### 10.3 Halstead's Software Science (1977)
Measures lexical size and cognitive complexity directly from **operators** and **operands** in source code:
- $n_1$: Number of **distinct operators** (keywords, `+`, `-`, `=`, `()`, `{}`, `;`, `,`, function calls)
- $n_2$: Number of **distinct operands** (variables, constants, literals)
- $N_1$: **Total occurrences** of operators
- $N_2$: **Total occurrences** of operands

| Metric | Formula | Meaning |
| :--- | :--- | :--- |
| **Program Vocabulary ($n$)** | $n = n_1 + n_2$ | Distinct tokens used |
| **Program Length ($N$)** | $N = N_1 + N_2$ | Total token count |
| **Estimated Length ($\hat{N}$)** | $\hat{N} = n_1 \log_2 n_1 + n_2 \log_2 n_2$ | Theoretical length estimate |
| **Program Volume ($V$)** | $V = N \log_2 n$ | Information content in bits |
| **Minimum / Potential Volume ($V^*$)** | $V^* = (2 + n_2^*) \log_2 (2 + n_2^*)$ | Minimal compact representation ($n_2^*$ = I/O parameters) |
| **Program Level ($L$)** | $L = \dfrac{V^*}{V} \approx \dfrac{2}{n_1} \cdot \dfrac{n_2}{N_2}$ | Abstraction level ($0 < L \le 1$) |
| **Difficulty ($D$)** | $D = \dfrac{1}{L} = \dfrac{n_1}{2} \cdot \dfrac{N_2}{n_2}$ | Proneness to errors / comprehension difficulty |
| **Effort ($E$)** | $E = D \times V = \dfrac{V}{L}$ | Elementary mental discriminations |
| **Coding Time ($T$)** | $T = \dfrac{E}{S}$ (Stroud number $S = 18$/sec) | Estimated development time in seconds |
| **Delivered Bugs ($B$)** | $B = \dfrac{V}{3000} \approx \dfrac{E^{2/3}}{3000}$ | Expected latent defects |

---

## 11. Project Estimation and Empirical Techniques

### 11.1 Decomposition Techniques
1. **LOC-Based & FP-Based Estimation:** Break software into functions; estimate **Optimistic ($S_{\text{opt}}$)**, **Most Likely ($S_m$)**, and **Pessimistic ($S_{\text{pess}}$)** size for each function:
   $$S = \frac{S_{\text{opt}} + 4 S_m + S_{\text{pess}}}{6}$$
   Sum across functions and divide by historical productivity (`LOC/PM` or `FP/PM`).
2. **Process-Based Estimation:** Decompose by framework/process tasks (Analysis, Design, Coding, Testing) $\times$ functions in a matrix and sum person-month cells.
3. **Estimation by Analogy:** Compare proposed project against completed historical projects of similar domain, size, and complexity.

### 11.2 Heuristic & Empirical Estimation Techniques
1. **Expert Judgment:** Experienced engineers estimate cost based on prior domain projects (fast, but subject to personal bias and optimism).
2. **Delphi & Wideband Delphi Technique (Rand / Boehm):**
   - Coordinator gives SRS + estimation form to a panel of experts.
   - Experts submit **anonymous** individual estimates + assumptions (avoids bandwagon / authority bias!).
   - Coordinator circulates summary statistics (median/range, anonymous rationale).
   - Experts iterate for 2–3 rounds until consensus converges. *(Wideband Delphi adds a group discussion meeting before independent re-estimation.)*
3. **Empirical Estimation Models:** Regression formulas calibrated from historical project databases, typically following the form:
   $$E = A + B \cdot (\text{ev})^C$$
   where $\text{ev}$ is the estimation variable (`KLOC` or `FP`), and $A, B, C$ are empirically fitted constants:
   - **Walston–Felix (IBM):** $E = 5.2 \, (\text{KLOC})^{0.91}$
   - **Bailey–Basili (NASA):** $E = 5.5 + 0.73 \, (\text{KLOC})^{1.16}$
   - **Doty (for KLOC > 9):** $E = 5.288 \, (\text{KLOC})^{1.047}$
   - **Albrecht–Gaffney (FP):** $E = -13.39 + 0.0545 \, \text{FP}$

---

## 12. COCOMO — A Heuristic Estimation Technique

Proposed by **Barry Boehm (1981)** based on 63 historical software projects (**CO**nstructive **CO**st **MO**del).

### 12.1 Three Project Modes (COCOMO-81)

| Mode | Team Size & Experience | Requirements & Environment | Typical Examples |
| :--- | :--- | :--- | :--- |
| **Organic** | Small, cohesive, experienced team | Familiar, stable, in-house, flexible | Payroll, inventory, simple data processing |
| **Semidetached** | Mixed experience levels | Intermediate complexity, mix of rigid & flexible rules | Compilers, database systems, transaction MIS |
| **Embedded** | Tightly coupled multidisciplinary teams | Stringent hardware/software/operational constraints, innovative | Avionics, OS kernels, real-time defense/telecom |

### 12.2 Three Levels of COCOMO-81

#### Level 1: Basic COCOMO
Uses **only program size (KLOC)** to compute quick rough estimates:
$$\text{Effort } (E) = a_b (\text{KLOC})^{b_b} \text{ person-months (PM)}$$
$$\text{Development Time } (D) = c_b (E)^{d_b} \text{ months}$$
$$\text{Average Staff Size } (SS) = \frac{E}{D} \text{ persons}, \qquad \text{Productivity } (P) = \frac{\text{KLOC}}{E} \text{ KLOC/PM}$$

| Mode | $a_b$ | $b_b$ | $c_b$ | $d_b$ |
| :--- | :---: | :---: | :---: | :---: |
| **Organic** | `2.4` | `1.05` | `2.5` | `0.38` |
| **Semidetached** | `3.0` | `1.12` | `2.5` | `0.35` |
| **Embedded** | `3.6` | `1.20` | `2.5` | `0.32` |

#### Level 2: Intermediate COCOMO
Adjusts nominal effort using an **Effort Adjustment Factor (EAF)** computed as the product of **15 Cost Drivers** grouped into 4 categories:
$$E = a_i (\text{KLOC})^{b_i} \times \text{EAF}, \qquad \text{EAF} = \prod_{k=1}^{15} \text{EM}_k$$

| Mode | $a_i$ | $b_i$ | $c_i$ | $d_i$ |
| :--- | :---: | :---: | :---: | :---: |
| **Organic** | `3.2` | `1.05` | `2.5` | `0.38` |
| **Semidetached** | `3.0` | `1.12` | `2.5` | `0.35` |
| **Embedded** | `2.8` | `1.20` | `2.5` | `0.32` |

**The 15 Cost Drivers (4 Categories):**
1. **Product Attributes:** `RELY` (Required Reliability), `DATA` (Database Size), `CPLX` (Product Complexity).
2. **Hardware Attributes:** `TIME` (Execution Time Constraint), `STOR` (Main Storage Constraint), `VIRT` (Virtual Machine Volatility), `TURN` (Computer Turnaround Time).
3. **Personnel Attributes:** `ACAP` (Analyst Capability), `AEXP` (Applications Experience), `PCAP` (Programmer Capability), `VEXP` (Virtual Machine Experience), `LEXP` (Language Experience).
4. **Project Attributes:** `MODP` (Modern Programming Practices), `TOOL` (Use of Software Tools), `SCED` (Required Development Schedule).
*(Nominal rating for every driver = `1.00`; Very Low/Low/High/Very High/Extra High scale multiplier accordingly.)*

#### Level 3: Complete / Detailed COCOMO
- Accounts for the influence of cost drivers across **individual SDLC phases** (Requirements, Product Design, Detailed Design, Coding/Unit Test, Integration/Test).
- Applies a **three-level product hierarchy**: **Module** $\to$ **Subsystem** $\to$ **System** (so different subsystems can use different driver ratings).

### 12.3 COCOMO II (Brief Overview, Boehm 1995/2000)
Updates COCOMO-81 for modern iterative, OO, COTS, and reuse-heavy software via **three stage models**:
1. **Application Composition Model:** Early GUI/prototype stage using **Object Points** (screens, reports, 3GL modules).
2. **Early Design Model:** Uses **Unadjusted Function Points (UFP)** converted to KLOC and **7 cost drivers**.
3. **Post-Architecture Model:** Detailed construction model using KLOC/FP, **5 Scale Factors** ($B$ exponent replaces fixed mode), and **17 Effort Multipliers**.

---

## 13. Staffing Level Estimation

Staffing on a software project is **not constant** (a flat rectangle wastes money early and creates bottlenecks late). It rises slowly during requirements, peaks during coding/integration, and tapers during maintenance.

### 13.1 Norden's Rayleigh Curve (1958)
Peter Norden observed that R&D manpower consumption follows a **Rayleigh probability density curve**:
$$y(t) = \frac{K}{t_d^2} \cdot t \cdot \exp\!\left(-\frac{t^2}{2 t_d^2}\right)$$
- $y(t)$: Staffing level (persons) at time $t$
- $K$: Total cumulative life-cycle effort (area under the Rayleigh curve from $t=0$ to $\infty$, in person-years or PM)
- $t_d$: Time at which staffing reaches its **peak** (roughly coincides with end of coding / start of system testing)

**Key Rayleigh Properties:**
- **Peak Staffing:** $y_{\max} = y(t_d) = \dfrac{K}{t_d \sqrt{e}} \approx \dfrac{0.6065 \, K}{t_d}$
- **Cumulative Effort up to $t$:** $E(t) = K \left(1 - e^{-t^2 / (2 t_d^2)}\right)$
- At peak time $t = t_d$: $E(t_d) = K(1 - e^{-0.5}) \approx \mathbf{39.35\%}$ of total life-cycle effort (remaining $\sim 60\%$ goes to testing, deployment, and maintenance!).

### 13.2 Putnam's Resource Allocation Model (SLIM, 1978)
Lawrence Putnam linked delivered size $L$ (LOC), total effort $K$ (person-years), and development time $t_d$ (years) via the **Software Equation**:
$$L = C_k \cdot K^{1/3} \cdot t_d^{4/3} \quad \Longleftrightarrow \quad K = \frac{L^3}{C_k^3 \cdot t_d^4}$$
where $C_k$ is the **technology/environment constant** (typically $\approx 2$ to $11$ in thousands depending on tools, language, and domain; e.g., $C_k = 2000$ poor, $8000$ good, $11000$ agile/mature environment).

**Crucial Insight — Effort vs. Schedule Compression Trade-off:**
- Because $K \propto t_d^{-4}$, compressing schedule $t_d$ by just **10%** ($0.9\,t_d$) increases required effort by $(1/0.9)^4 \approx \mathbf{52\%}$!
- **Putnam's Compression Limit (Impossible Region):** Compressing $t_d$ below $\approx 0.75\,t_{d,\text{min}}$ is impossible due to communication and coordination limits.
- **Jensen's Model (1983):** Less punishing schedule sensitivity: $L = C_{te} \cdot t_d \cdot K^{1/2}$ ($K \propto t_d^{-2}$).

### 13.3 Brooks' Law (Fred Brooks, *The Mythical Man-Month*)
> **"Adding manpower to a late software project makes it later."**
- **Why?** (1) New hires require **ramp-up/training** from existing productive engineers (temporarily *reducing* net output); (2) Communication paths explode quadratically as $\dfrac{n(n-1)}{2}$; (3) Sequential tasks (like "9 women cannot make a baby in 1 month") cannot be arbitrarily parallelized.

---

## 14. Team Structures and Staffing

### 14.1 Classic Team Organizations (Constantine / Mantei / Mall)

| Team Structure | Topology & Control | Communication Paths | Best Suited For | Weakness |
| :--- | :--- | :---: | :--- | :--- |
| **Democratic Decentralized (DD)** *(Egoless)* | No permanent leader; peer-to-peer consensus; rotating task coordinators | $\dfrac{n(n-1)}{2}$ (all-to-all) | Small, complex R&D problems requiring high creativity & morale | High communication overhead; poor scalability for large teams |
| **Controlled Decentralized (CD)** *(Mixed)* | Defined project leader coordinates problem-solving subgroups | Hierarchical + intra-group | Medium-to-large systems with modular separable subproblems | Cross-team interface friction if specs are weak |
| **Controlled Centralized (CC)** *(Chief Programmer)* | Senior Chief Programmer designs architecture & critical code; backup programmer, librarian & specialists support | Star topology ($n-1$ primary links) | Simple, well-understood, deadline-driven projects requiring tight uniformity | Single point of failure on Chief Programmer; low junior autonomy |

### 14.2 Weinberg's Egoless Programming
- Code belongs to the **team**, not an individual ego; encourages open peer reviews, walkthroughs, and constructive bug hunting without personal defensiveness.

### 14.3 Staffing & Factors Affecting Team Productivity
- **Best-Fit Staffing:** Match skills (domain, language, architecture, testing) to roles; balance senior architects with mid/junior engineers.
- **Key Productivity Factors (Boehm / Pressman):**
  1. **Individual Ability & Experience** (top engineers can be $5\times$–$10\times$ more productive than novices).
  2. **Team Communication & Size** (smaller cohesive teams outperform oversized teams).
  3. **Problem Complexity & Clarity of Requirements** (churn kills productivity).
  4. **Workspace, Tools & Modern Practices** (version control, CI, quiet environment).

---

## 15. Risk Analysis and Management

A **risk** is a potential future problem involving **uncertainty** (probability $< 100\%$) and **loss** (negative impact on schedule, cost, or quality).

### 15.1 Reactive vs. Proactive Risk Strategies
- **Reactive ("Firefighting"):** Monitor nothing until a failure occurs, then scramble resources ("crisis management"). High cost and frequent missed deadlines.
- **Proactive (RMMM):** Identify risks *before* technical work begins, assess likelihood & impact, establish contingency plans, and monitor risk indicators continuously.

### 15.2 Risk Categories
1. **By Impact Domain:**
   - **Project Risks:** Threaten project plan — budget cuts, staff turnover, unrealistic schedules, supplier delays.
   - **Technical Risks:** Threaten quality/timeliness — unproven tech, integration failures, scaling bottlenecks, ambiguous specs.
   - **Business Risks:** Threaten product viability — market shift, strategic realignment, loss of executive sponsorship, budget cancellation.
2. **By Predictability:**
   - **Known Risks:** Uncovered directly from project plan/specs (unrealistic delivery date, missing docs).
   - **Predictable Risks:** Extrapolated from past project experience (staff turnover, customer change requests).
   - **Unpredictable Risks:** Truly unforeseen shocks ("black swan" events — sudden regulatory change, hardware vendor bankruptcy).

### 15.3 Risk Management Steps & Risk Exposure
1. **Risk Identification:** Checklists across product size, business impact, customer characteristics, process definition, dev environment, technology, and staff size/experience.
2. **Risk Projection (Estimation):** For each risk $i$, estimate Probability $P_i \in [0, 1]$ and Consequence/Impact $C_i$ (cost/schedule loss):
   $$\text{Risk Exposure } (\text{RE}_i) = P_i \times C_i$$
   Sort risks in a **Risk Table** by $\text{RE}$ descending and draw a **cut-off line**: actively manage risks above the line; monitor low-impact risks below it.
3. **Risk Refinement:** Restate broad risks in **Condition–Transition–Consequence (CTC)** form (*"Given that [condition], then there is concern that [consequence]."*).
4. **RMMM Plan (Risk Mitigation, Monitoring, and Management):**
   - **Mitigation (Avoidance):** Proactive steps to reduce probability $P$ *before* the risk occurs (e.g., cross-training to prevent single-engineer bottleneck, prototyping risky UI).
   - **Monitoring:** Track **risk drivers / indicators** (e.g., overtime hours, defect backlog, attrition warning signs) to detect if risk is materializing.
   - **Management (Contingency):** Pre-planned recovery actions executed *if* mitigation fails and the risk becomes reality (e.g., activate pre-vetted contractor, drop low-priority scope).

---

## 16. Project Scheduling and Tracking

### 16.1 Six Basic Principles of Project Scheduling (Pressman)
1. **Compartmentalization:** Decompose project into distinct manageable activities and tasks (WBS).
2. **Interdependency:** Determine sequential vs. parallel dependencies among tasks.
3. **Time Allocation:** Assign start/end dates and effort units (`person-days`) to every task.
4. **Effort Validation:** Verify allocated people never exceed available staff capacity at any time point.
5. **Defined Responsibilities:** Every task must be assigned to a specific team member.
6. **Defined Outcomes & Milestones:** Every task ends in a tangible work product (code, doc, test report) verified by a **milestone review**.

### 16.2 Scheduling Tools & Techniques

#### A. Gantt Chart (Timeline Bar Chart)
- Visualizes tasks (rows) against calendar time (columns) showing start, duration, overlap, and milestones.
- **Limitation:** Pure Gantt charts do **not** clearly expose task interdependencies or slack/criticality (modern tools overlay arrows to fix this).

#### B. CPM (Critical Path Method) — Deterministic Durations
Models project as an Activity-on-Node (AON) or Activity-on-Arrow (AOA) DAG with fixed durations $t$:
- **Forward Pass** (start $\to$ finish):
  $$\text{ES}_i = \max_{p \in \text{pred}(i)} \text{EF}_p \ (\text{0 if no pred}), \qquad \text{EF}_i = \text{ES}_i + t_i$$
- **Project Duration:** $T_{\text{proj}} = \max_i \text{EF}_i$
- **Backward Pass** (finish $\to$ start):
  $$\text{LF}_i = \min_{s \in \text{succ}(i)} \text{LS}_s \ (T_{\text{proj}} \text{ if no succ}), \qquad \text{LS}_i = \text{LF}_i - t_i$$
- **Total Slack (Float):**
  $$\text{Slack}_i = \text{LS}_i - \text{ES}_i = \text{LF}_i - \text{EF}_i$$
- **Critical Path:** Longest path through the network made of activities with **$\text{Slack} = 0$**. Any delay on a critical activity directly delays the entire project!

#### C. PERT (Program Evaluation & Review Technique) — Probabilistic Durations
Used when task times are uncertain (R&D / novel software). Uses three estimates per task — Optimistic ($t_o$), Most Likely ($t_m$), Pessimistic ($t_p$):
- **Expected Duration:** $t_e = \dfrac{t_o + 4 t_m + t_p}{6}$
- **Standard Deviation & Variance:** $\sigma = \dfrac{t_p - t_o}{6}, \qquad \sigma^2 = \left(\dfrac{t_p - t_o}{6}\right)^2$
- **Project Variance along Critical Path (CP):** $\sigma_{\text{CP}}^2 = \sum_{i \in \text{CP}} \sigma_i^2, \qquad \sigma_{\text{CP}} = \sqrt{\sigma_{\text{CP}}^2}$
- **Probability of Completing by Target Date $T_s$:**
  $$Z = \frac{T_s - T_e}{\sigma_{\text{CP}}}, \qquad P(T \le T_s) = \Phi(Z)$$

### 16.3 Project Tracking & Earned Value Analysis (EVA / EVM)
Measures true progress by comparing **planned work**, **completed work**, and **actual spend**:
- **PV / BCWS** (*Budgeted Cost of Work Scheduled*): Planned value of work scheduled up to date $t$.
- **EV / BCWP** (*Budgeted Cost of Work Performed*): Budgeted value of work *actually completed* up to date $t$.
- **AC / ACWP** (*Actual Cost of Work Performed*): Actual money spent up to date $t$.
- **BAC** (*Budget at Completion*): Total original project budget.

| Metric | Formula | Healthy Condition | Meaning |
| :--- | :--- | :---: | :--- |
| **Schedule Variance ($SV$)** | $\text{EV} - \text{PV}$ | $\ge 0$ | Negative = behind schedule |
| **Cost Variance ($CV$)** | $\text{EV} - \text{AC}$ | $\ge 0$ | Negative = over budget |
| **Schedule Performance Index ($SPI$)** | $\dfrac{\text{EV}}{\text{PV}}$ | $\ge 1.0$ | $< 1$: progressing slower than planned |
| **Cost Performance Index ($CPI$)** | $\dfrac{\text{EV}}{\text{AC}}$ | $\ge 1.0$ | $< 1$: earning $< ₹1$ of value per ₹1 spent |
| **Estimate at Completion ($EAC$)** | $\dfrac{\text{BAC}}{\text{CPI}}$ | $\le \text{BAC}$ | Forecasted final total cost at current CPI |

---

## 17. High-Yield Exam & Viva Q&A

1. **Why is "software doesn't wear out" only half true in practice?**
   - Hardware wears out physically due to friction/heat (bathtub curve). Software does not suffer physical wear, so its theoretical failure rate plateaus after early defects are fixed. However, real-world software undergoes **constant changes**, and each change injects side-effect bugs (**deterioration spikes**), making software harder to maintain over time.
2. **How does the Spiral Model differ from the Iterative Waterfall Model?**
   - Iterative Waterfall runs through linear phases once with backward error-correction loops and has no explicit risk-analysis step. Boehm's **Spiral Model** iterates through multiple cycles, dedicating an explicit quadrant of *every* cycle to **risk identification, evaluation, and prototyping** before engineering commitment.
3. **Why are Function Points preferred over LOC for early estimation?**
   - LOC cannot be measured reliably before coding, varies drastically across programming languages, and penalizes concise, clean code. **Function Points (FP)** estimate functional size directly from SRS user inputs, outputs, inquiries, and logical files—making FP **language-independent** and available during requirements/planning.
4. **In COCOMO, what happens if an Organic project is falsely estimated as Embedded?**
   - Embedded mode uses larger scale multipliers and exponents ($3.6\,\text{KLOC}^{1.20}$ vs $2.4\,\text{KLOC}^{1.05}$), grossly **overestimating effort** while compressing nominal duration ($d_b = 0.32$ vs $0.38$), causing unnecessary staffing overhead.
5. **Explain Brooks' Law in terms of communication overhead and onboarding.**
   - Adding $k$ developers to a late team of $n$ people forces existing engineers to spend time mentoring (reducing short-term productivity) and increases communication links from $\frac{n(n-1)}{2}$ to $\frac{(n+k)(n+k-1)}{2}$, further delaying delivery.
6. **Distinguish between Risk Mitigation, Risk Monitoring, and Risk Management.**
   - **Mitigation** acts *before* trouble to lower probability (e.g., cross-training). **Monitoring** watches indicators during execution to see if a risk is rising. **Management** executes fallback contingency plans *after* the risk materializes.
7. **Compare PERT vs. CPM in one table.**
   - **CPM** is **deterministic** (single duration $t$), **activity-oriented**, optimized for time-cost trade-offs in predictable projects (construction/routine engineering). **PERT** is **probabilistic** ($t_o, t_m, t_p$), **event-oriented**, calculates variance and deadline probabilities, and suits uncertain R&D/novel software projects.
8. **If $SPI = 0.80$ and $CPI = 0.89$, what does management know immediately?**
   - The project is **both behind schedule** (completing only 80% of planned work per unit time) **and over budget** (getting ₹0.89 of budgeted work per ₹1 spent), projecting an overrun of $EAC = BAC / 0.89$.
