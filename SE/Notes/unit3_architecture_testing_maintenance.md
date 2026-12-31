# Software Engineering (`PEC-CSE-311G`): Unit 3 — Architectural Design, Testing & Maintenance

Comprehensive syllabus notes for **Unit 3** of **Software Engineering (`PEC-CSE-311G`)**, aligned with **Pressman** (*Software Engineering: A Practitioner's Approach*) and **Rajib Mall** (*Fundamentals of Software Engineering*).

- Unit 2–4 Quick Revision Sheet: [unit2_to_4_revision_sheet.md](./unit2_to_4_revision_sheet.md)
- Unit 1–4 Full Syllabus Summary: [unit1_to_4_full_revision_summary.md](./unit1_to_4_full_revision_summary.md)
- Unit 2–4 Diagrams: [unit2_to_4_design_testing_sqa_diagrams.md](../Diagrams/unit2_to_4_design_testing_sqa_diagrams.md)
- Unit 2–4 Case Studies & Numericals: [unit2_to_4_solved_numericals_and_case_studies.md](../Case-Studies/unit2_to_4_solved_numericals_and_case_studies.md)

---

## Syllabus Topics Covered

### Part A — Architectural Design
1. [Software Architecture & Why It Matters](#1-software-architecture)
2. [Data Design: Data Modeling, Data Structures, Databases & Data Warehouse](#2-data-design-databases-and-data-warehouse)
3. [Architectural Styles, Analyzing Alternatives & Architectural Complexity](#3-analyzing-alternative-architectural-designs-and-complexity)
4. [Mapping Requirements into Architecture: Transform Flow vs. Transaction Flow](#4-mapping-requirements-transform-flow-vs-transaction-flow)
5. [Transform Mapping & Refining the Architectural Design](#5-transform-mapping-and-refining-architectural-design)

### Part B — Testing and Maintenance
6. [Software Testing Fundamentals: Objectives, Principles & Testability](#6-software-testing-fundamentals)
7. [White-Box Testing: Basis Path Testing & Control Structure Testing](#7-white-box-testing-basis-path-and-control-structure)
8. [Black-Box Testing Techniques](#8-black-box-testing-techniques)
9. [Testing Specialized Environments, Architectures & Applications](#9-testing-specialized-environments)
10. [Software Testing Strategies: V&V, Unit, Integration, Validation & System Testing](#10-software-testing-strategies)
11. [The Art of Debugging: Process & Approaches](#11-the-art-of-debugging)
12. [Software Maintenance & Re-engineering (Reverse, Restructuring, Forward)](#12-software-maintenance-and-re-engineering)

### Exam Preparation
13. [High-Yield University Exam & Viva Q&A](#13-high-yield-exam--viva-qa)

---

# Part A: Architectural Design

## 1. Software Architecture

**Software Architecture** defines the high-level structure of a software system:
1. The **software components** (subsystems, services, modules, repositories).
2. The **externally visible properties** of those components.
3. The **relationships and communication mechanisms** (connectors) among them.

### Why Architecture Matters (Bass, Clements & Kazman)
- Enables clear **communication among stakeholders** (clients, managers, architects, developers).
- Highlights **early design decisions** that carry massive downstream impact on performance, security, scalability, and modifiability.
- Creates a **transferable, reusable abstraction** of a system across product lines.

---

## 2. Data Design: Databases and the Data Warehouse

Data design happens at two abstraction levels:
- **Component Level:** Selecting efficient internal **data structures** (arrays, hash maps, B-trees, graphs) for each module.
- **Architectural Level:** Translating the **ERD** and Data Dictionary into normalized **relational/NoSQL databases**, shared files, and analytical **Data Warehouses**.

### Wasserman's Data Design Principles
1. Systematic analysis principles apply equally to data and functions.
2. All data structures and operations acting on them must be identified together.
3. A **Data Dictionary** should establish exact content and structural constraints.
4. Low-level data design decisions should be **deferred until late** in design; representation details must be hidden behind **Information Hiding** access routines.
5. Libraries of reusable data structures/ADTs should be used wherever possible.

### Databases vs. Data Warehouses
| Dimension | Operational Database (OLTP) | Data Warehouse (OLAP) |
| :--- | :--- | :--- |
| **Purpose** | Day-to-day live transactions (`INSERT/UPDATE/DELETE`) | Historical business intelligence, analytics & trend queries |
| **Data Characteristics** | Current, mutable, normalized (3NF/BCNF) | **Subject-oriented, Integrated, Time-variant, Non-volatile** (Inmon) |
| **Schema Design** | ER normalized tables | **Star Schema** / **Snowflake Schema** (Fact + Dimension tables) |
| **Ingestion Pipeline** | Real-time user/app writes | **ETL** (*Extract, Transform, Load*) from heterogeneous OLTP sources |
| **Granularity** | Individual operational records | Summarized, aggregated, multi-dimensional cubes + **Data Marts** |

---

## 3. Analyzing Alternative Architectural Designs and Complexity

### 3.1 Major Architectural Styles (Shaw & Garlan / Pressman)
1. **Data-Centered (Repository) Architecture:** Central data store (DB/blackboard) accessed by independent client components; **high integrability**, easy to add new tools without altering peers.
2. **Data-Flow (Pipe-and-Filter) Architecture:** Sequential stream transformations where independent **filters** read streams via **pipes** and emit transformed streams (e.g., Unix shell pipelines, compilers). Easy to reuse/recombine; weak for interactive GUI apps.
3. **Call-and-Return Architecture:** Hierarchical program control via **Main-Program / Subprogram** structure charts or **Remote Procedure Call (RPC)** distributed components.
4. **Object-Oriented Architecture:** Components encapsulate private data + methods, communicating via message passing.
5. **Layered Architecture:** Concentric/stacked layers (e.g., UI $\to$ Application Logic $\to$ Domain Services $\to$ OS/Persistence), each layer serving only the layer directly above it (**clean separation of concerns**).

### 3.2 Analyzing Alternative Architectural Designs (ATAM)
The **Architecture Trade-off Analysis Method (ATAM)** systematically evaluates candidate architectures against quality goals:
1. Collect **scenarios** (normal usage, growth/change, failure scenarios).
2. Elicit **requirements, constraints, and environment**.
3. Describe candidate **architectural styles/views**.
4. Evaluate **quality attributes** (performance, reliability, modifiability, security) independently for each candidate.
5. Identify **sensitivity points** (decisions heavily affecting one quality) and **trade-off points** (decisions helping one attribute while hurting another, e.g., encryption improves security but hurts latency).
6. Critique candidates, refine architecture, and finalize selection.

### 3.3 Architectural Complexity Metrics
- **Structural / Morphological Metrics** (on the Structure Chart):
  - **Size** = Total nodes ($n$) + arcs ($a$); **Depth** = longest call chain from root; **Width** = max modules at any level.
  - **Arc-to-Node Ratio:** $r = \frac{a}{n}$ (exceeding $1.0$ indicates dense interconnections / higher complexity).
- **Coupling & Cohesion Complexity ($C_p$):** Measures direct data vs. control vs. global dependencies between modules.
- **Henry–Kafura Information Flow Complexity:**
  $$C_{\text{HK}}(m) = \text{length}(m) \times \bigl(\text{fan-in}(m) \times \text{fan-out}(m)\bigr)^2$$
  Flags bottleneck modules combining high input dependence and wide control spread.
- **Card–Glass Design Complexity:**
  $$S_i = \bigl(\text{fan-out}(i)\bigr)^2, \qquad D_i = \frac{V_i}{\text{fan-out}(i) + 1}, \qquad C_T = \sum (S_i + D_i)$$
  where $S_i$ measures **structural complexity** and $D_i$ measures **data complexity** ($V_i$ = I/O variables passed).

---

## 4. Mapping Requirements: Transform Flow vs. Transaction Flow

**Structured Design** (Yourdon & Constantine) translates the **Level-1/Level-2 DFD** into a **Program Structure Chart** by classifying the information flow pattern:

| Feature | Transform Flow | Transaction Flow |
| :--- | :--- | :--- |
| **Behavior** | Continuous sequential data processing along a pipeline | Single incoming item (**transaction**) triggers **one** of many possible action paths |
| **Topology** | Linear flow: **Incoming Flow $\to$ Transform Center $\to$ Outgoing Flow** | Star/fan-out flow: **Reception $\to$ Transaction Center (Dispatcher) $\to$ Multiple Action Paths** |
| **Mapping Method** | **Transform Mapping** | **Transaction Mapping** |
| **Typical Examples** | Payroll calculator, compiler phases, sensor telemetry smoothing | ATM menu handler, banking request router, REST API controller |

---

## 5. Transform Mapping and Refining Architectural Design

### Six Steps of Transform Mapping (DFD $\to$ Structure Chart)
1. **Step 1 — Review the Fundamental System Model:** Verify the Level-0 Context diagram and system spec.
2. **Step 2 — Review and Refine DFDs:** Expand bubbles down to single-purpose primitive processes.
3. **Step 3 — Determine Flow Type:** Confirm the DFD exhibits **Transform Flow** characteristics.
4. **Step 4 — Isolate the Transform Center (Draw Boundaries):**
   - Trace incoming flows forward until data shifts from external physical/raw format into abstract internal format $\implies$ **Incoming Flow Boundary**.
   - Trace outgoing flows backward until internal abstract results convert into formatted output/display/report data $\implies$ **Outgoing Flow Boundary**.
   - Bubbles between the two boundaries form the **Transform Center**.
5. **Step 5 — Perform First-Level Factoring:**
   - Create a top-level **Main Control Module** (`Executive`).
   - Attach **three immediate subordinate controllers**:
     - **Incoming Information Processing Controller**
     - **Transform Flow Controller**
     - **Outgoing Information Processing Controller**
6. **Step 6 — Perform Second-Level Factoring:**
   - Map each DFD bubble inside the incoming branch, transform center, and outgoing branch to corresponding subordinate worker modules under their respective controllers (moving outward from the boundary!).

*(Contrast — **Transaction Mapping**: Isolate the **Transaction Center** bubble $\to$ map to an Executive + Reception + Dispatcher controller $\to$ expand each outgoing action path as an independent subordinate branch using Transform Mapping if needed.)*

### Refining the Architectural Design
The initial "first-cut" Structure Chart mapped directly from a DFD is rarely optimal. **Refinement** improves quality before detailed coding:
1. **Apply Modularity & Factoring:** Merge tiny trivial modules (`1–3` lines) up into callers; split oversized multi-responsibility modules down.
2. **Minimize Coupling & Eliminate Tramp Data:** Ensure data flows only where genuinely needed rather than passing unneeded fields through intermediate controllers.
3. **Maximize Cohesion & Information Hiding:** Keep internal data structures hidden inside dedicated access modules.
4. **Check Fan-In / Fan-Out & Depth / Width:** Collapse redundant utility helpers into high fan-in shared modules; break flat ultra-wide fans (`> 7–9` children) with sub-controllers.
5. **Walk Through with Test Cases & Trace to SRS:** Confirm every functional requirement is covered before component-level design starts.

---

# Part B: Testing and Maintenance

## 6. Software Testing Fundamentals

### Objectives (Glen Myers)
1. **Testing is the process of executing a program with the explicit intent of finding an error.**
2. **A good test case** has a **high probability** of uncovering an as-yet-undiscovered error.
3. **A successful test** is one that **uncovers an as-yet-undiscovered error** *(NOT one that passes with zero bugs!)*.

### Core Testing Principles (Davis)
- All tests should be **traceable to customer requirements** (the gravest failures miss user needs).
- Tests should be **planned long before testing begins** (starting immediately after SRS/Design).
- **Pareto Principle** applies: ~80% of all errors typically originate in ~20% of program modules.
- Testing should begin **"in the small"** (unit) and progress **"in the large"** (integration $\to$ system).
- **Exhaustive testing is impossible** (even simple loops have astronomical input/path combinations).
- To be most effective, testing should be conducted by an **independent third party** (avoiding developer confirmation bias).

### Software Testability (James Bach — 7 Characteristics)
1. **Operability:** Clean builds with few blocking crashes allow uninterrupted test execution.
2. **Observability:** Distinct outputs, clear logs, and accessible internal states make failures easy to spot.
3. **Controllability:** All possible inputs and internal states can be driven deterministically by test tools.
4. **Decomposability:** Software is built from independent modules that can be tested in isolation.
5. **Simplicity:** Functional, structural, and code simplicity reduces test complexity.
6. **Stability:** Infrequent, controlled changes minimize invalidating existing test suites.
7. **Understandability:** Clear architecture, clean code, and accurate docs help testers design sharp tests.

---

## 7. White-Box Testing: Basis Path and Control Structure

**White-Box (Glass-Box / Structural) Testing** uses knowledge of the internal control structure, branches, loops, and data definitions of a module to design test cases.

### 7.1 Basis Path Testing (Tom McCabe)
Guarantees every **independent execution path** through a module is executed at least once.

#### Step 1: Draw the Control Flow Graph (CFG)
- **Nodes (circles):** Sequential basic blocks (no internal branches).
- **Edges (arrows):** Flow of control between nodes.
- **Regions:** Bounded areas enclosed by edges/nodes + **1 outer unbounded region**.
- **Predicate Node:** Node containing a condition with **out-degree $\ge 2$**. *(Compound boolean conditions like `if (A && B)` expand into **2 separate** predicate nodes!)*

#### Step 2: Compute Cyclomatic Complexity $V(G)$
Gives an exact upper bound on the number of linearly independent paths in the **basis set** using any of **three equivalent formulas**:
1. **Regions:** $V(G) = \text{Number of Regions } (R)$
2. **Nodes & Edges:** $V(G) = E - N + 2$ *(or $E - N + 2P$ for $P$ disconnected components)*
3. **Predicate Nodes:** $V(G) = P + 1$ *(where $P$ = number of simple binary predicate nodes)*

#### Step 3 & 4: Derive Basis Set & Construct Test Cases
- An **independent path** introduces at least one **new edge** (processing statement or condition) not traversed in any previously chosen path.
- Build **$V(G)$** test cases forcing execution down each independent path.

#### Graph Matrices & Connection Matrices
- A square $N \times N$ **Graph Matrix** lists nodes on rows/columns with edge labels in cells; replacing entries with `1` gives the **Connection Matrix**.
- Row sum minus `1` across non-empty rows $\sum (\text{row\_weight} - 1) + 1 = V(G)$ automates complexity computation!

### 7.2 Control Structure Testing
1. **Condition Testing:** Focuses on testing logical conditions (`rel-op`, `&&`, `||`, `!`) to catch relational, boolean operator, variable, or parenthesis errors:
   - *Branch Testing:* Every true/false outcome executed once.
   - *Domain Testing:* Tests relational expressions `E1 <op> E2` with `E1 > E2`, `E1 = E2`, `E1 < E2`.
   - *BRO (Branch and Relational Operator) Testing:* Uses **condition constraints** guaranteeing detection of single boolean/relational errors.
2. **Data Flow Testing:** Tracks variable **Definitions (`DEF(S)`)** and **Uses (`USE(S)` — c-use vs p-use)** along control paths (`DU chains`) to detect anomalies: defined-never-used, used-before-defined, or redefined-before-used.
3. **Loop Testing (4 Loop Classes):**
   - **Simple Loops** (max $n$ iterations): Test `0` passes (skip), `1` pass, `2` passes, $m$ typical passes ($2 < m < n$), $n-1$, $n$, and $n+1$ passes.
   - **Nested Loops:** Fix outer loops to minimum (`1` or `0`), test innermost loop thoroughly; then step outward holding inner loops at typical values.
   - **Concatenated Loops:** Test independently if loops are independent; otherwise treat like nested loops.
   - **Unstructured Loops:** Redesign/refactor into structured loops before testing!

---

## 8. Black-Box Testing Techniques

**Black-Box (Behavioral / Specification-Based) Testing** validates functional inputs and outputs against the SRS *without* inspecting internal source code. Targets: incorrect/missing functions, interface errors, data structure/DB access errors, performance errors, and initialization/termination errors.

1. **Equivalence Partitioning (ECP):**
   - Divides input domain into disjoint **equivalence classes** (valid & invalid) assuming all values in a class behave identically.
   - Rule: For range `[a, b]`, form **1 valid class** (`a <= x <= b`) and **2 invalid classes** (`x < a`, `x > b`).
2. **Boundary Value Analysis (BVA):**
   - Bugs cluster densely at input boundaries! Complements ECP by testing exact edge values:
   - For $n$ independent variables on $[a, b]$: choose **`min`**, **`min+1`**, **`nom`**, **`max-1`**, **`max`** while holding other $n-1$ variables at nominal $\implies \mathbf{4n + 1}$ test cases.
   - **Robust BVA** (adds `min-1` and `max+1`): $\mathbf{6n + 1}$ test cases.
   - **Worst-Case BVA** (Cartesian combination): $\mathbf{5^n}$ test cases (Robust Worst-Case: $\mathbf{7^n}$).
3. **Graph-Based Testing Methods:** Represent software objects as nodes and relationships/events as directed/undirected links; cover *transaction flows*, *finite state transitions*, *data flows*, and *timing links*.
4. **Cause-Effect Graphing & Decision Table Testing:** Maps combinations of input conditions (**causes**) to output actions (**effects**) via boolean graphs $\to$ compact **Decision Table** eliminating redundant cases.
5. **Orthogonal Array Testing (OATS):** Pairwise combinatorial testing when full Cartesian testing ($k^n$) is huge—guarantees every pair of input parameter values is tested together using far fewer test runs (e.g., $L_9$ array tests 4 3-valued factors in 9 cases instead of $3^4 = 81$).
6. **Comparison (Back-to-Back) Testing:** Runs identical inputs through independent implementations (or new vs legacy systems) for critical/fault-tolerant apps and checks output agreement.

---

## 9. Testing Specialized Environments

1. **GUI Testing:** Tests windows, mouse/keyboard events, menus, dialogs, scrollbars, focus/tab order, validation error dialogs, and screen resolutions (often automated with record/playback or UI DOM drivers).
2. **Client/Server Testing:** Tests application behavior across client UI, network transport, and server DB: client-only functionality, server-only functionality, load/concurrency on server, network outage/timeout recovery, and security.
3. **Documentation & Help Facilities:** Review docs for technical accuracy + live execution of every CLI example, tutorial step, and hypertext help link.
4. **Real-Time Systems:** Time-critical testing in 4 steps: **Task Testing** (individual tasks), **Behavioral Testing** (event simulation via CASE/oscilloscopes), **Intertask Testing** (async synchronization, race conditions, deadlocks), and **System Testing** (full hardware-in-the-loop timing verification).
5. **Object-Oriented & Web Testing:** Tests encapsulated classes (state transitions across methods), inheritance hierarchies (re-testing overridden methods under **Liskov Substitution**), dynamic binding, and cross-browser/API/load security on web stacks.

---

## 10. Software Testing Strategies

### Verification vs. Validation (V&V — Barry Boehm)
- **Verification:** *"Are we building the product **right**?"* — Checks consistency against design specs and standards via **static reviews/inspections + unit/integration checks**.
- **Validation:** *"Are we building the **right product**?"* — Ensures the finished software meets real customer requirements via **dynamic system/acceptance tests**.

### The Testing Strategy Spiral (Small $\to$ Large)

```text
Unit Testing -> Integration Testing -> Validation Testing -> System Testing
(Module/Class)    (Design / Arch)        (SRS / Customer)     (Full System)
```

1. **Unit Testing:** Verifies each individual module in isolation (interface integrity, local data, boundary conditions, basis paths, error paths). Requires temporary test scaffolding:
   - **Driver:** Dummy main program calling the module under test with test data and printing results.
   - **Stub:** Dummy subprogram simulating subordinate modules called by the module under test.
2. **Integration Testing:** Combines tested units systematically to uncover **interfacing errors**:
   - **Big-Bang (Non-Incremental):** Combine everything at once $\implies$ chaotic fault localization!
   - **Top-Down Integration:** Start at main control module, plug in **stubs** downward (depth-first or breadth-first). Verifies high-level control early; delays low-level I/O.
   - **Bottom-Up Integration:** Start at leaf worker modules using **drivers** and cluster upward. No stubs needed; top-level control verified last.
   - **Sandwich (Modified Top-Down) Integration:** Combines Top-Down for upper control layers and Bottom-Up for lower worker layers, meeting at a target middle layer.
   - **Regression Testing:** Re-running a curated subset of previously passed tests after any code fix/change to confirm no unintended **side-effect defects** were introduced.
   - **Smoke Testing:** Daily/build-level quick "sanity check" exercising end-to-end critical paths ("does it catch fire when powered on?") before deeper QA.
3. **Validation Testing:** Confirms all SRS functional, behavioral, and performance criteria pass; ends with a **Configuration Review (Audit)** verifying complete docs.
   - **Alpha Testing:** Conducted at the **developer's site** by representative end-users in a controlled environment while developers observe and record bugs.
   - **Beta Testing:** Conducted at **real customer sites** by end-users in live environments *without* developers present; customers log issues back for final fixes before GA release.
4. **System Testing:** Evaluates software alongside hardware, people, and external databases:
   - **Recovery Testing:** Forces failures (power loss, DB crash, network drop) and checks data integrity, checkpoint restoration, and $MTTR$ targets.
   - **Security Testing:** Attempts unauthorized access, privilege escalation, SQL/code injection, buffer overflows, and sniffing to verify protection mechanisms.
   - **Stress Testing:** Drives abnormal **quantity, frequency, or volume** (e.g., $10\times$ spike, zero disk space, max connections) to observe breaking points and **graceful degradation** (*Sensitivity Testing* finds narrow input combinations causing instability).
   - **Performance Testing:** Measures response time, throughput, CPU/memory footprint across **load**, **spike**, and **soak (endurance)** profiles against real-time SLAs.

---

## 11. The Art of Debugging

**Testing** detects the *symptom* (a failure); **Debugging** locates and removes the *root cause* (the defect/bug).

### The Debugging Process
1. Run failing test case $\to$ observe unexpected results.
2. Analyze symptoms $\to$ formulate hypothesis on suspected cause (or run additional diagnostic tests).
3. Narrow down to root cause $\to$ apply minimal clean fix.
4. Run **Regression Tests** to verify the fix works and breaks nothing else!

### Why Debugging Is Hard (Psychological & Technical Factors)
Symptoms may appear geographically far from the bug (high coupling), disappear intermittently (race conditions/timing bugs), stem from non-errors (rounding drift), or be masked by other bugs.

### Three Classical Debugging Approaches
1. **Brute Force:** Scatter `print`/log statements, take memory dumps, inspect core files. Most common, **least efficient**—only useful when all clues fail.
2. **Backtracking:** Start at the exact line where the wrong output appeared and manually trace execution **backward** until the point where data first went bad. Effective for small/medium programs; explodes on huge call trees.
3. **Cause Elimination (Induction / Deduction & Binary Partitioning):** List all plausible hypotheses, collect evidence to prune impossible causes, and isolate the bug systematically—including **Binary Partitioning** (dividing code or commit history in half repeatedly like `git bisect` to isolate the exact fault region in $O(\log n)$ steps).

---

## 12. Software Maintenance and Re-engineering

Maintenance typically consumes **60%–75%** of total software lifecycle cost.

### Four Types of Software Maintenance (Lientz & Swanson)
| Type | Share | Purpose | Example |
| :--- | :---: | :--- | :--- |
| **Corrective** | ~20% | Fix residual bugs discovered post-release | Patching a null-pointer crash in billing |
| **Adaptive** | ~25% | Adapt software to changed environment (OS, hardware, APIs, tax laws) | Migrating DB driver from Python 3.9 to 3.13 or new GST slab |
| **Perfective** | ~50%+ | Add new user-requested features, improve UX or performance | Adding dark mode, faster search indexing, PDF export |
| **Preventive** | ~5% | Proactively improve maintainability & prevent future failures (**re-engineering**) | Refactoring spaghetti modules before adding new features |

### Software Re-engineering Process Model (Pressman)
When legacy software is mission-critical yet too brittle/expensive to maintain ("software aging"), **Re-engineering** rebuilds maintainability systematically in a 6-step cyclic model:

1. **Inventory Analysis:** Rank legacy applications by *business criticality* vs *current maintainability* to pick high-ROI candidates.
2. **Document Restructuring:** Update missing/stale documentation (minimally for stable code, completely for active modules).
3. **Reverse Engineering:** Analyze existing legacy code/binaries to **recover high-level abstractions** — data structures, control flow, architectural design, and business logic — *without modifying the software*.
4. **Code Restructuring:** Transform messy unstructured code ("spaghetti code" with `goto`s and deep nesting) into clean structured blocks **at the same abstraction level**, preserving exact external behavior.
5. **Data Restructuring:** Clean up legacy file formats/unnormalized schemas, standardize Data Dictionary names, and migrate into modern relational/object DBs.
6. **Forward Engineering:** Apply conventional software engineering principles to build the modernized target system **starting from recovered + enhanced abstractions** (adding new features, modern UI, security, and performance).

### Chikofsky & Cross Re-engineering Taxonomy (One-Line Summary)
- **Reverse Engineering:** Code $\longrightarrow$ Design / Spec *(Abstraction UP, behavior unchanged)*.
- **Restructuring:** Code $\longrightarrow$ Cleaner Code (or Design $\longrightarrow$ Cleaner Design) *(Same abstraction level, behavior unchanged)*.
- **Forward Engineering:** Design / Spec (often + new requirements) $\longrightarrow$ New Code *(Abstraction DOWN, improved functionality)*.
- **Re-engineering (Renovation):** $\text{Reverse Engineering} + \Delta \text{ (Restructuring / New Reqs)} + \text{Forward Engineering}$.

---

## 13. High-Yield Exam & Viva Q&A

1. **Compare Transform Flow vs. Transaction Flow in Structured Design.**
   - **Transform Flow** moves data sequentially along a pipeline (`Input -> Transform Center -> Output`) and maps via **Transform Mapping** to a 3-branch Structure Chart. **Transaction Flow** dispatches a single incoming transaction along one of several mutually exclusive action paths via a **Transaction Center** and maps via **Transaction Mapping**.
2. **State the three equivalent formulas for McCabe's Cyclomatic Complexity $V(G)$.**
   - $V(G) = R$ (number of regions in the planar flow graph), $V(G) = E - N + 2$ (edges minus nodes plus 2), and $V(G) = P + 1$ (binary predicate nodes plus 1). It determines the exact size of the independent basis path set.
3. **Why do we combine Equivalence Partitioning (ECP) with Boundary Value Analysis (BVA)?**
   - ECP prevents redundant test cases by grouping equivalent inputs into classes, while BVA targets the off-by-one/comparison errors (`<` vs `<=`) that cluster densely on partition boundaries.
4. **Distinguish Alpha Testing vs. Beta Testing.**
   - **Alpha testing** occurs at the *developer's site* by representative users in a controlled environment with developer supervision. **Beta testing** occurs at *customer sites* in uncontrolled real-world environments without developers present.
5. **Contrast Driver vs. Stub in Unit and Integration Testing.**
   - A **Driver** is a dummy *calling* module used in **Bottom-Up** testing to invoke the module under test. A **Stub** is a dummy *called* subprogram used in **Top-Down** testing to simulate missing subordinate modules.
6. **Differentiate Reverse Engineering, Restructuring, and Forward Engineering.**
   - **Reverse Engineering** goes *up* in abstraction (code $\to$ design) without altering behavior. **Restructuring** stays at the *same* abstraction level (spaghetti code $\to$ structured code) preserving behavior. **Forward Engineering** goes *down* in abstraction (recovered/updated design $\to$ modernized production code).
