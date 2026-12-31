# Software Engineering (`PEC-CSE-311G`): Unit 2 — Requirements Analysis & System Design

Comprehensive syllabus notes for **Unit 2** of **Software Engineering (`PEC-CSE-311G`)**, aligned with **Pressman** (*Software Engineering: A Practitioner's Approach*) and **Rajib Mall** (*Fundamentals of Software Engineering*).

- Unit 2–4 Quick Revision Sheet: [unit2_to_4_revision_sheet.md](./unit2_to_4_revision_sheet.md)
- Unit 1–4 Full Syllabus Summary: [unit1_to_4_full_revision_summary.md](./unit1_to_4_full_revision_summary.md)
- Unit 2–4 Diagrams: [unit2_to_4_design_testing_sqa_diagrams.md](../Diagrams/unit2_to_4_design_testing_sqa_diagrams.md)
- Unit 2–4 Case Studies & Numericals: [unit2_to_4_solved_numericals_and_case_studies.md](../Case-Studies/unit2_to_4_solved_numericals_and_case_studies.md)

---

## Syllabus Topics Covered

### Part A — Requirements Analysis and Specification
1. [Requirements Engineering](#1-requirements-engineering)
2. [System Modeling and Simulation](#2-system-modeling-and-simulation)
3. [Analysis Principles, Modeling, and Partitioning Software](#3-analysis-principles-modeling-and-partitioning)
4. [Prototyping: Methods and Tools](#4-prototyping-methods-and-tools)
5. [Specification Principles and Representation](#5-specification-principles-and-representation)
6. [The Software Requirements Specification (SRS) and Reviews](#6-the-software-requirements-specification-srs-and-reviews)
7. [Analysis Modeling: Data, Functional (DFD) & Behavioral Modeling](#7-analysis-modeling-data-functional-and-behavioral)
8. [The Mechanics of Structured Analysis (ERD, DFD, CFD, CSPEC, PSPEC)](#8-mechanics-of-structured-analysis)
9. [The Data Dictionary](#9-the-data-dictionary)
10. [Other Classical Analysis Methods](#10-other-classical-analysis-methods)

### Part B — System Design
11. [Design Process, Software Quality & Design Principles](#11-design-process-software-quality-and-design-principles)
12. [Core Design Concepts (Abstraction to Information Hiding)](#12-core-design-concepts)
13. [Effective Modular Design: Functional Independence, Cohesion & Coupling](#13-effective-modular-design-cohesion-and-coupling)

### Exam Preparation
14. [High-Yield University Exam & Viva Q&A](#14-high-yield-exam--viva-qa)

---

# Part A: Requirements Analysis and Specification

## 1. Requirements Engineering

**Requirements Engineering (RE)** bridges the gap between system engineering and software design. It establishes a clear, complete, and unambiguous understanding of **what** the system must do before **how** it will be built is decided.

### Seven RE Tasks (Pressman)
1. **Inception:** Establish basic understanding of the problem, stakeholders, business need, and rough solution scope.
2. **Elicitation:** Gather requirements from stakeholders via interviews, questionnaires, workshops (JAD/FAST), observation, and document study.
3. **Elaboration:** Refine elicited info into an **analysis model** (scenarios, use cases, data/functional/behavioral models).
4. **Negotiation:** Resolve conflicting stakeholder priorities, trade off scope vs. cost/schedule, and agree on realistic baselines.
5. **Specification:** Document requirements formally as a written **SRS**, graphical models, mathematical specs, or prototypes.
6. **Validation:** Verify specifications against customer intent and quality criteria (consistency, completeness, testability) via reviews.
7. **Requirements Management:** Identify, control, and track changes to requirements throughout the project lifecycle (**Traceability Matrix**).

### Classification of Requirements
- **Functional Requirements:** Specific inputs, processing rules, outputs, and behaviors the system must exhibit (e.g., *"System shall authenticate users via OTP within 3 attempts"*).
- **Non-Functional Requirements (NFRs):** Quality attributes and constraints on the system/process:
  - *Product requirements:* Performance (latency < 200 ms), reliability, security, usability, portability.
  - *Organizational requirements:* Coding standards, delivery language, methodology.
  - *External requirements:* Legal compliance (GDPR, HIPAA), interoperability, safety rules.
- **Domain Requirements:** Derived from the application domain itself (e.g., railway braking physics, double-entry accounting formulas).

---

## 2. System Modeling and Simulation

Before isolating software alone, **Computer-Based System Engineering** examines how hardware, software, people, databases, and procedures interact.

- **System Model Template (Hatley–Pirbhai):** Structures a system into **User Interface Processing**, **Input Processing**, **Process & Control** (core logic), **Maintenance & Self-Test Processing**, and **Output Processing** around shared storage.
- **System Modeling:** Builds abstract representations (block diagrams, Architecture Flow Diagrams, queuing networks) to validate interfaces and allocate requirements across hardware vs. software components.
- **System Simulation:** Executes an executable mathematical or discrete-event model over simulated workloads before building real software/hardware.
  - **Why simulate?** Validates performance bottlenecks, buffer sizing, real-time deadlines, network contention, and failure recovery cheaply when physical prototypes are too expensive or hazardous (e.g., avionics, traffic networks, ATM switches).
  - **Simulation Types:** *Continuous simulation* (differential equations for physical control loops) vs. *Discrete-event simulation* (state changes at discrete timestamps for queues, networks, and OS schedulers).

---

## 3. Analysis Principles, Modeling, and Partitioning

Every analysis method rests on **five fundamental operational principles** (Davis / Pressman):

1. **Understand the Information Domain:** Model three distinct views of data:
   - **Information Content:** Individual data & control objects transformed by the software.
   - **Information Flow:** How data and control change as they move through system transforms.
   - **Information Structure:** Internal organization of data items and hierarchical relationships.
2. **Build Models of Function and Behavior:** Define *what* functions transform information and *how* the system reacts to external/internal events.
3. **Partition the Models:** Complex problems cannot be solved monolithically—decompose into layered hierarchies exposing finer detail cleanly.
4. **Move from Essential View toward Implementation View:**
   - **Essential (Logical) Model:** Represents *what* the software must do irrespective of hardware, OS, or UI layout.
   - **Implementation (Physical) Model:** Maps logical needs onto real-world UI screens, databases, networks, and hardware constraints.
5. **Use Abstraction and Projection:** Focus on one view at a time (data view, functional view, or behavioral view) while suppressing irrelevant detail.

### Partitioning Software
- **Horizontal Partitioning:** Divides a problem by functional branches at a given level (e.g., *Input validation*, *Core calculation*, *Report generation*).
- **Vertical Partitioning (Hierarchy / Leveling):** Breaks a complex function downward from high-level abstract summary (Context / Level-0 DFD) into progressively detailed sub-functions (Level-1, Level-2 DFDs).

---

## 4. Prototyping: Methods and Tools

When requirements are fuzzy, novel, or hard to visualize, **prototyping** replaces guesswork with tangible feedback.

### Prototyping Approaches
1. **Throwaway (Rapid / Close-Ended) Prototyping:**
   - Quickly construct a rough mockup focusing *only* on poorly understood requirements (UI flow, algorithm feasibility).
   - Validate with the user, extract crisp requirements, **discard the prototype**, and build production software rigorously.
2. **Evolutionary (Breadboard / Open-Ended) Prototyping:**
   - Start with well-understood core features, gather user feedback, and continuously refine the *same* codebase into the final production system (requires solid architecture and coding quality from day one).

### Prototyping Methods and Tools
- **Paper & Storyboard Prototypes:** Low-cost sketches/wireframes validating navigation and layout in hours.
- **Fourth-Generation Techniques (4GT) & Screen Painters:** GUI builders, form generators, report writers, and database query languages for rapid data-entry/MIS screens.
- **Reusable Component Libraries & Frameworks:** Assembling pre-tested UI widgets, auth modules, and APIs.
- **Executable Specification / Simulation Tools:** State-chart simulators, MATLAB/Simulink, or interactive web mockups (Figma/React) verifying workflows early.

> **Common Trap:** Never ship a quick-and-dirty throwaway prototype as production code—undocumented shortcuts create severe maintenance debt.

---

## 5. Specification Principles and Representation

### Balzer & Goldman's Eight Specification Principles
1. **Separate Functionality from Implementation:** Specify *what*, not *how*.
2. **Use a Process-Oriented System Language:** Describe behavior in terms of active processes interacting with an environment.
3. **Encompass the System Environment:** Explicitly model external sensors, users, and interacting systems alongside the software.
4. **Treat the Spec as a Cognitive Model:** Optimize readability for human stakeholders, not just machines.
5. **Maintain Operational Precision:** Avoid vague adjectives (*"fast"*, *"user-friendly"*)—state measurable thresholds (*"95th-percentile response $\le 300\text{ ms}$"*).
6. **Allow Incompleteness Without Ambiguity:** Leave undecided parts explicitly marked (`TBD`) rather than hiding assumptions.
7. **Support Localization and Loose Coupling:** Keep specification sections modular so a single requirement change stays localized.
8. **Make the Spec Extensible:** Structure documents cleanly to accommodate future additions.

### Specification Representations
| Representation Style | Examples | Strengths | Weaknesses |
| :--- | :--- | :--- | :--- |
| **Informal (Natural Language)** | Plain English prose | Accessible to all stakeholders | Ambiguity, verbosity, inconsistency |
| **Structured / Semi-Formal** | IEEE SRS templates, DFDs, ERDs, Decision Tables, Structured English | Visual clarity, clear structure, moderate rigor | Cannot mathematically prove completeness |
| **Formal (Mathematical)** | Z notation, VDM, Petri Nets, Finite State Machines | Zero ambiguity, mathematically verifiable | Steep learning curve for clients |

---

## 6. The Software Requirements Specification (SRS) and Reviews

The **SRS** is the formal contract between the customer and the development team defining functional behavior, performance constraints, external interfaces, and quality attributes.

### Desirable Characteristics of a Good SRS (IEEE Std 830 / ISO/IEC/IEEE 29148)
1. **Correct:** Every stated requirement reflects an actual user/system need.
2. **Unambiguous:** Every requirement has **one and only one** interpretation.
3. **Complete:** Includes all required functions, responses to valid *and invalid* inputs, constraints, and full labels/figures (`no hidden TBDs`).
4. **Consistent:** No internal conflict in terminology, timing, or behavior between two clauses.
5. **Ranked for Importance and Stability:** Tags requirements as *Essential*, *Conditional*, or *Optional*.
6. **Verifiable:** Possible to test or inspect objectively (e.g., *"handle 500 concurrent users"* vs *"handle heavy traffic"*).
7. **Modifiable:** Well-indexed with minimal redundancy so changes remain consistent.
8. **Traceable:** Both **backward traceable** (to stakeholder source) and **forward traceable** (via unique IDs like `FR-12` to design modules & test cases).

### Standard IEEE 830 SRS Outline
1. **Introduction:** Purpose, Scope, Definitions/Acronyms, References, Overview.
2. **Overall Description:** Product perspective, Product functions, User characteristics, Constraints, Assumptions & dependencies.
3. **Specific Requirements:** External interface requirements (UI, HW, SW, Comm), Functional requirements, Performance requirements, Design constraints, Software system attributes (Reliability, Security, Maintainability, Portability), Logical database requirements.
4. **Appendices & Index.**

### Requirements Reviews (Validation)
A formal joint review by analysts, developers, QA, and customers checking every SRS item for:
- **Validity** (Does it reflect true user needs?)
- **Consistency & Completeness** (Are edge cases, error states, and interfaces covered?)
- **Realism** (Is it achievable within budget, technology, and schedule?)
- **Verifiability** (Can QA write an unambiguous pass/fail test case for it?)

---

## 7. Analysis Modeling: Data, Functional, and Behavioral

Structured Analysis models a software system from **three complementary perspectives** surrounding the **Data Dictionary**:

1. **Data Modeling (Entity-Relationship Diagram — ERD):** Focuses on *data objects*, their *attributes*, and *relationships*.
2. **Functional Modeling & Information Flow (Data Flow Diagram — DFD):** Shows *how data flows* through the system and *what processes transform* it from inputs to outputs.
3. **Behavioral Modeling (State Transition Diagram — STD / Control Flow Diagram — CFD):** Shows *how the system responds to external events* by transitioning between states over time.

---

## 8. Mechanics of Structured Analysis

### 8.1 Creating the Entity-Relationship Diagram (ERD)
- **Data Object (Entity):** Any real-world thing or concept about which data is stored (`Student`, `Order`, `Account`). Drawn as a **rectangle**.
- **Attributes:** Properties characterizing an entity (`RollNo`, `Name`, `Balance`) — key attributes uniquely identify an instance (`PK`). Drawn as **ellipses** (or listed inside entity box).
- **Relationships:** Associations between entities (`Enrolls_In`, `Places`). Drawn as **diamonds** (or labeled connectors).
- **Cardinality & Modality:**
  - *Cardinality:* Maximum occurrences (`1:1`, `1:N`, `M:N`).
  - *Modality:* Minimum occurrences — **`0` (Optional)** vs **`1` (Mandatory)**.

### 8.2 Creating the Data Flow Model (DFD)
Four standard symbols (Yourdon/DeMarco or Gane & Sarson):
1. **External Entity (Source/Sink):** Outside system boundary (`Customer`, `Bank Gateway`) — **Rectangle**.
2. **Process (Bubble):** Transforms incoming data flows into outgoing flows (always named with a strong **Verb + Noun**, e.g., `Validate Payment`) — **Circle / Rounded Rectangle**.
3. **Data Flow:** Packet of data in motion — **Labeled Arrow**.
4. **Data Store:** Data at rest (`Orders DB`, `User File`) — **Parallel Lines / Open Rectangle**.

#### Hierarchical Leveling & DFD Balancing Rules
- **Level 0 (Context Diagram):** Entire system shown as a **single bubble** interacting only with external entities (no data stores!).
- **Level 1 DFD:** Decomposes Level-0 bubble into 4–7 major sub-processes and introduces internal data stores.
- **Level 2+ DFDs:** Further decompose complex Level-1 bubbles until each bottom-level ("primitive") bubble fits a concise ~1-page **PSPEC**.
- **Balancing Rule:** Net external inputs and outputs entering/leaving a parent bubble at Level $k$ **must exactly match** the inputs/outputs of its expanded Level $k+1$ diagram!
- **Illegal DFD Constructs (Classic Exam Traps!):**
  - Data store $\to$ Data store directly (must go through a process).
  - External entity $\to$ External entity directly (outside our software!).
  - External entity $\leftrightarrow$ Data store directly without a mediating process.
  - "Black hole" process (inputs only, zero outputs) or "Miracle" process (outputs with zero inputs).

### 8.3 Creating the Control Flow Model (CFD) — Ward–Mellor / Hatley–Pirbhai Extensions
Standard DFDs omit timing and control signals (critical in embedded/real-time systems). **CFDs** extend DFDs by adding:
- **Control Flow (Dashed Arrow):** Boolean/event signals (`Start_Motor`, `Sensor_Timeout`, `Stop_Flag`) carrying *no* bulk data.
- **Control Process / Control Bar (`CSPEC`):** Solid vertical bar or dashed bubble where control flows enter and exit to trigger/disable data processes.

### 8.4 Control Specification (CSPEC) and Process Specification (PSPEC)
- **CSPEC (Control Specification):** Describes *behavioral dynamics* of a CFD control bar using:
  - **State Transition Diagram (STD):** Boxes = system states; arrows = `Event / Action` (e.g., `Button_Pressed / Start_Pump`).
  - **Process Activation Table (PAT):** Truth-table mapping input control events to which DFD processes turn `ON (1)` or `OFF (0)`.
- **PSPEC (Process Specification):** Describes the internal algorithmic logic of every **primitive (leaf) DFD process** using:
  - **Structured English** (restricted vocabulary: `IF-THEN-ELSE`, `DO-WHILE`, `READ/WRITE`, data-dictionary names).
  - **Decision Tables** (conditions vs actions matrix for complex multi-rule logic).
  - **Decision Trees** (visual branching for sequential conditions).

---

## 9. The Data Dictionary

The **Data Dictionary (DD)** is an organized repository containing precise definitions of *every* data flow, data store, and data element referenced across DFDs, CFDs, and ERDs.

### Standard Data Dictionary Operators (Yourdon / Pressman)
| Symbol | Meaning | Example |
| :---: | :--- | :--- |
| `=` | Is composed of / is defined as | `Full_Name = First_Name + [Middle_Name] + Last_Name` |
| `+` | And (sequence / concatenation) | `Address = Street + City + Pin_Code` |
| `[ \| ]` | Selection (either–or among alternatives) | `Payment_Mode = [ Card \| UPI \| NetBanking ]` |
| `{ }` | Iteration (zero or more repetitions; bounds optional) | `Order_Items = 1{ Item_Line }50` |
| `( )` | Optional element | `Phone = (Country_Code) + Mobile_Number` |
| `* ... *` | Comment / semantic constraint | `* 6-digit numeric Indian postal code *` |

**Why DD matters:** Eliminates naming ambiguity, enforces data-type/size validation across team members, and links directly into automated CASE repositories and database schema generation.

---

## 10. Other Classical Analysis Methods

Besides Yourdon/DeMarco Structured Analysis, three classical methods appear in university syllabi:

1. **SADT (Structured Analysis and Design Technique — Ross, 1977 / IDEF0):**
   - Hierarchical activity diagrams using **ICOM boxes**: **Inputs** (left), **Controls** (top), **Outputs** (right), **Mechanisms** (bottom). Strong for complex enterprise/defense systems.
2. **DSSD (Data Structured Systems Development — Warnier–Orr):**
   - Derives program structure directly from hierarchical **input/output data structures** using Warnier–Orr bracket diagrams (sequence, selection, repetition).
3. **JSD (Jackson System Development — Michael Jackson, 1983):**
   - Models the real-world entities as concurrent **sequential processes** over time (Entity Action $\to$ Entity Structure $\to$ Initial Model $\to$ Function $\to$ System Timing $\to$ Implementation). Bridges structured analysis toward concurrent & object-oriented thinking.

---

# Part B: System Design

## 11. Design Process, Software Quality, and Design Principles

Software design transforms the **Analysis Model** (SRS, ERD, DFD, STD) into an engineering blueprint ready for coding:
- **Four Design Models (Pressman):**
  1. **Data / Class Design:** Transforms ERD/data objects into data structures and DB schemas.
  2. **Architectural Design:** Defines top-level subsystems, styles, and relationships between structural elements.
  3. **Interface Design:** Specifies how software communicates with external systems, hardware, and human users (UI).
  4. **Component-Level (Procedural) Design:** Translates architectural blocks into detailed algorithms, data structures, and interfaces.

### Design and Software Quality (McGlaughlin's 3 Characteristics & FURPS)
- **McGlaughlin's Three Characteristics of a Good Design:**
  1. Implements **all explicit requirements** from the analysis model and accommodates **all implicit requirements** desired by the user.
  2. Serves as a **readable, understandable guide** for programmers and testers.
  3. Provides a **complete picture** of data, functional, and behavioral domains from an implementation perspective.
- **FURPS Quality Attributes (Hewlett-Packard):** **F**unctionality, **U**sability, **R**eliability, **P**erformance, **S**upportability.

### Davis's Design Principles
1. Design should **not suffer from "tunnel vision"** (consider alternative approaches).
2. Design should be **traceable to the analysis model**.
3. Design should **not reinvent the wheel** (maximize reuse of proven components/patterns).
4. Design should **minimize the intellectual distance** between software and the real-world problem.
5. Design should exhibit **uniformity and integration** (look as if designed by one mind).
6. Design should be **structured to accommodate change** and **degrade gently** on abnormal inputs/faults.
7. **Design is not coding, coding is not design.**
8. **Assess quality as design is created**, not afterward; **review** to eliminate conceptual errors early.

---

## 12. Core Design Concepts

Pressman's foundational design concepts (every item listed in the syllabus):

1. **Abstraction:** Suppressing low-level implementation detail to highlight essential external behavior at a given level:
   - *Procedural Abstraction:* Named sequence of instructions performing a specific function (`sort(list)`).
   - *Data Abstraction:* Named collection of data objects + legal operations hiding internal representation (`Stack` with `push/pop`).
   - *Control Abstraction:* Implied synchronization/control mechanism without specifying exact scheduling mechanics (e.g., semaphore, `synchronized`).
2. **Refinement (Stepwise Refinement — Niklaus Wirth):** Top-down design strategy starting from a high-level macroscopic statement of function and decomposing it iteratively into more concrete procedural statements until code-level detail is reached. *Abstraction and refinement are complementary!*
3. **Modularity:** Dividing software into separately named and addressable components (**modules**) integrated to satisfy system requirements.
   - *Why not 1 giant module or 1,000 tiny 1-line modules?* Total software cost = **Individual module development cost** (falls as modules get smaller) + **Inter-module integration cost** (rises as number of modules increases). Optimal modularity minimizes their sum around **$M_{\text{opt}}$**!
   - **Bertrand Meyer's 5 Modularity Criteria:** *Modular Decomposability, Modular Composability, Modular Understandability, Modular Continuity (localized change), Modular Protection (fault containment).*
4. **Software Architecture:** Overall structural hierarchy of modules, how components interact, and the structure of data shared across components.
5. **Control Hierarchy (Program Structure):** Tree-like representation of module invocation (**Structure Chart**):
   - **Depth:** Number of levels of control (top to leaf).
   - **Width:** Overall span of control across a level.
   - **Fan-Out:** Number of modules directly *controlled (called) by* a given module (high fan-out = complex orchestration).
   - **Fan-In:** Number of modules that *call* a given module (high fan-in = high **reuse** of a utility module!).
   - **Superordinate vs. Subordinate:** Calling module vs called module; **Visibility** (modules connected by control) vs **Connectivity** (all referenced modules).
6. **Structural Partitioning:**
   - **Horizontal Partitioning:** Separate major system branches cleanly — typically **Input**, **Data Transformation (Processing)**, and **Output** branches (eases testing, extensions, and maintenance).
   - **Vertical Partitioning (Factoring):** Distribute control top-down: high-level modules perform **control/decision logic** (few details), while low-level worker modules perform **actual I/O and computation**.
7. **Data Structure:** Representation of logical relationships among individual data elements (scalar, sequential vector/array, linked list, stack/queue, tree, graph, hash table). Poor data structure choice ruins even clean algorithms.
8. **Software Procedure:** Focuses on processing details of *each individual module* independently (precise sequence of steps, condition tests, repetition loops, data transformations).
9. **Information Hiding (David Parnas, 1972):** Each module should encapsulate a difficult or likely-to-change design decision (e.g., internal file format, hardware register layout, sorting strategy) behind a narrow stable interface so changing that secret affects **no other module**.

---

## 13. Effective Modular Design: Cohesion and Coupling

**Functional Independence** is achieved by developing modules with "single-minded" function and minimal aversion/interaction with other modules. It is evaluated qualitatively using two complementary criteria: **Cohesion** and **Coupling**.

> **Golden Rule of Modular Design:** **Maximize Cohesion** (high intra-module strength) and **Minimize Coupling** (low inter-module dependence).

### 13.1 Cohesion (Strength *Within* a Single Module)
Measures how strongly related the responsibilities inside one module are. Ranked from **Worst (1)** to **Best (7)**:

| Rank | Cohesion Type | Description | Example |
| :---: | :--- | :--- | :--- |
| **1 (Worst)** | **Coincidental** | Elements grouped arbitrarily with no meaningful relationship | `misc_utils()` containing `printBanner()`, `calcTax()`, `resetPort()` |
| **2** | **Logical** | Logically similar operations placed together; caller selects one via flag | `handle_all_IO(mode)` doing keyboard, disk, OR printer I/O via `if-else` |
| **3** | **Temporal** | Elements grouped only because they run at the same time | `startup_init()` opening DB, clearing screen, loading fonts together |
| **4** | **Procedural** | Elements grouped solely because they execute in a fixed sequence | `read_and_validate_and_print()` sharing control flow only |
| **5** | **Communicational** | Elements operate on the **same input or output data structure** | `update_and_print_student(student_record)` |
| **6** | **Sequential** | Output of one element serves directly as input to the next (pipeline) | `parse_csv() -> normalize_rows() -> compute_totals()` in one module |
| **7 (Best)** | **Functional** | Every element contributes to **one single well-defined task** | `compute_cosine(x)` or `verify_jwt_signature(token)` |

### 13.2 Coupling (Interdependence *Between* Modules)
Measures the degree of connectivity between two modules. Ranked from **Best (1)** to **Worst (7)**:

| Rank | Coupling Type | Description | Example |
| :---: | :--- | :--- | :--- |
| **1 (Best)** | **No Direct Coupling** | Modules operate completely independently without interaction | Isolated standalone helper modules |
| **2** | **Data Coupling** | Modules communicate **only via primitive/necessary scalar parameters** | `calc_area(length, width)` |
| **3** | **Stamp (Data-Structured)** | Passing an entire composite record/struct when module needs only part of it | Passing full `Employee` object to `get_tax_id(emp)` |
| **4** | **Control Coupling** | One module passes a **control flag** dictating internal execution path of another | `process_order(order, is_express_flag)` switching logic inside callee |
| **5** | **External Coupling** | Modules share dependence on an externally imposed protocol/format/device | Two modules hardcoded to the same raw OS port or CSV column layout |
| **6** | **Common (Global) Coupling** | Multiple modules read and mutate **shared global data** | Unrestricted global variables `g_user_state` mutated everywhere |
| **7 (Worst)** | **Content (Pathological)** | One module directly modifies internal data or branches into the middle of another | Accessing private fields directly or jumping via `goto` into another routine |

---

## 14. High-Yield Exam & Viva Q&A

1. **Distinguish between Functional and Non-Functional Requirements with examples.**
   - Functional requirements specify *services/behaviors* (e.g., "System shall calculate GST at 18%"). Non-functional requirements specify *system constraints and quality attributes* (e.g., "Checkout API latency < 300 ms, 99.9% uptime").
2. **What is DFD Balancing? Give two examples of illegal DFD connections.**
   - Balancing guarantees that inputs and outputs of a parent bubble equal the net external inputs/outputs of its child DFD decomposition. Illegal constructs: (1) direct flow between two data stores without a process; (2) direct flow between an external entity and a data store without a process.
3. **Compare PSPEC and CSPEC in Structured Analysis.**
   - **PSPEC** defines *what* data transformation happens inside a primitive DFD process (using Structured English, decision tables, or trees). **CSPEC** defines *when* processes activate and how the system changes state in response to control events (using STDs or Process Activation Tables).
4. **Why is Information Hiding essential for maintainability?**
   - By hiding volatile design secrets (data layout, hardware protocols, algorithms) inside a module behind a stable interface, future changes remain localized—preventing ripple effects across dependent modules.
5. **Why is Stamp Coupling worse than Data Coupling, and why is Content Coupling unacceptable?**
   - Stamp coupling exposes unnecessary fields of a composite struct, so changing an unused field forces recompilation/testing of the callee (whereas Data coupling passes only needed primitives). Content coupling violates module boundaries entirely (mutating internal state or branching inside another module), destroying modularity.
6. **What does high Fan-In vs high Fan-Out indicate in a Structure Chart?**
   - **High Fan-In** at lower levels indicates good **reusability** of utility modules (`log_error`, `validate_date`). **High Fan-Out** at upper levels is acceptable for a dispatcher/coordinator, while excessive fan-out in mid-level modules signals missing intermediate factoring.
