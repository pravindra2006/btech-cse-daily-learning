# Software Engineering: Unit 2–4 — Design, Testing, Maintenance, SQA, SCM & CASE Diagrams

Exam-ready ASCII reference diagrams for **Units 2, 3, and 4** (`PEC-CSE-311G`), covering Structured Analysis (ERD, DFD, CFD/CSPEC/PSPEC), Cohesion & Coupling spectra, Transform vs. Transaction Mapping, Basis Path Control Flow Graph, Testing Strategy, Re-engineering Process, Defect Amplification Model, SCM Change Control, and I-CASE Repository Architecture.

- Unit 2 Notes: [unit2_requirements_and_system_design.md](../Notes/unit2_requirements_and_system_design.md)
- Unit 3 Notes: [unit3_architecture_testing_maintenance.md](../Notes/unit3_architecture_testing_maintenance.md)
- Unit 4 Notes: [unit4_sqa_reliability_scm_case.md](../Notes/unit4_sqa_reliability_scm_case.md)
- Solved Numericals & Case Studies: [unit2_to_4_solved_numericals_and_case_studies.md](../Case-Studies/unit2_to_4_solved_numericals_and_case_studies.md)

---

## 1. Unit 2: Structured Analysis Modeling Triangle

```text
                       +--------------------------+
                       |     Data Dictionary      |
                       | (Central Meta-Repository)|
                       +--------------------------+
                      /             |              \
                     v              v               v
    +-------------------+   +---------------+   +-------------------+
    |    ERD (Data)     |   | DFD / CFD     |   |  STD (Behavioral) |
    | Entities, Attrs,  |   | Processes &   |   | States, Events &  |
    | Cardinality (1:N) |   | Data Flows    |   | Transitions       |
    +-------------------+   +---------------+   +-------------------+
                               /          \
                              v            v
                      +------------+   +------------+
                      |   PSPEC    |   |   CSPEC    |
                      | Struct Eng |   | STD / PAT  |
                      | Dec Tables |   | Triggers   |
                      +------------+   +------------+
```

---

## 2. Unit 2: Context (Level-0) & Level-1 DFD Balancing Example

Corresponds to Problem 1 in [unit2_to_4_solved_numericals_and_case_studies.md](../Case-Studies/unit2_to_4_solved_numericals_and_case_studies.md):

```text
LEVEL 0 (CONTEXT DIAGRAM: 1 Bubble, ZERO Data Stores)
+---------+  patient_info   +------------------------+  appt_slip   +---------+
| Patient | --------------> |      0.0 Hospital      | -----------> | Patient |
+---------+                 |   Appointment & Bill   |              +---------+
     ^                      |         System         |                   ^
     |      invoice_bill    +------------------------+   daily_schedule  |
     +-----------------------------------+            \-------------> [Doctor]

LEVEL 1 DFD (Decomposed into 3 Processes + 2 Data Stores; external flows match Level 0!)
             patient_info
[Patient] -----------------> (1.0 Register / Verify Patient) <====> [D1: Patients]
                                        |
                                  verified_id
                                        v
[Patient] <-- appt_slip ---- (2.0 Schedule Appointment) ----------> [Doctor]
                                  ^           ^                 daily_schedule
                                  |           |
                         slot_data|           |appt_details
                                  v           |
                           [D2: Appointments] |
                                              v
[Patient] <-- invoice_bill -- (3.0 Generate Bill)
```

---

## 3. Unit 2: Modularity Cost Curve, Cohesion & Coupling Spectra

```text
Cost ^
     | \      Total Software Cost        /
     |  \          * * * *             /  Integration / Interface Cost
     |   \      *           *        /
     |    \  *                 *   /
     |     *                     *
     |   /   \                 /   \
     |  /      \             /       \  Module Development Cost
     +------------+---------------+--------------------> Number of Modules (M)
                 M_opt (Optimal Modularity)

COHESION (Intra-Module Strength):
  Worst  Coincidental -> Logical -> Temporal -> Procedural -> Communicational -> Sequential -> Functional  Best

COUPLING (Inter-Module Dependence):
  Best   No Direct -> Data -> Stamp -> Control -> External -> Common (Global) -> Content  Worst
```

---

## 4. Unit 3: Transform Mapping vs. Transaction Mapping

```text
(a) TRANSFORM FLOW  --->  TRANSFORM MAPPING
    DFD: [In1] -> (P1) -> (P2) | (T1) -> (T2) | (O1) -> (O2) -> [Out]
                         Incoming  Transform   Outgoing
                         Boundary   Center     Boundary

    Structure Chart:
                         [Executive Control]
                    /             |             \
          [Input Ctrl]     [Transform Ctrl]    [Output Ctrl]
           /      \           /       \          /      \
        [P1]     [P2]       [T1]     [T2]      [O1]    [O2]

(b) TRANSACTION FLOW  --->  TRANSACTION MAPPING
    DFD: [Input] -> (Receive) -> ((Transaction Center)) ---> (Action A) -> [Out A]
                                           |--------------> (Action B) -> [Out B]
                                           +--------------> (Action C) -> [Out C]

    Structure Chart:
                         [Executive Control]
                         /                 \
                  [Receive]            [Dispatcher]
                                      /     |      \
                              [Action A] [Action B] [Action C]
```

---

## 5. Unit 3: Control Flow Graph (CFG) for Cyclomatic Complexity $V(G)$

Corresponds directly to Problem 2 in [unit2_to_4_solved_numericals_and_case_studies.md](../Case-Studies/unit2_to_4_solved_numericals_and_case_studies.md):

```text
          (1) sum=0; i=0
           |
           v
   +----->(2) while (i < n)? ---- False ----> (8) return sum [EXIT]
   |       |
   |      True
   |       v
   |      (3) if (arr[i] > 0)? ---- False ----+
   |       |                                  |
   |      True                                |
   |       v                                  |
   |      (4) if (arr[i] % 2 == 0)?           |
   |       /              \                   |
   |     True            False                |
   |      v                v                  |
   |     (5) sum+=x       (6) sum+=x//2       |
   |       \              /                   |
   |        v            v                    |
   |       (7) i += 1 <-----------------------+
   |        |
   +--------+  (Loop Back-Edge: 7 -> 2)

   * Nodes N = 8, Edges E = 10, Predicates P = 3, Regions R = 4
   * V(G) = E - N + 2 = 10 - 8 + 2 = 4  |  P + 1 = 4  |  Regions = 4
```

---

## 6. Unit 3: Integration Strategies & Software Re-engineering Model

```text
TOP-DOWN INTEGRATION (Uses Stubs)      BOTTOM-UP INTEGRATION (Uses Drivers)
            [Main]                                 [Driver 1]    [Driver 2]
           /      \                                     |            |
       [Sub A]  [Stub B]                            [Worker 1]   [Worker 2]
       /     \                                          \          /
  [Stub C] [Stub D]                                   (Cluster upward)

SOFTWARE RE-ENGINEERING PROCESS MODEL (Pressman 6 Cyclic Activities):
  +--------------------+     +-----------------------+     +--------------------+
  | 1. Inventory       | --> | 2. Document           | --> | 3. Reverse         |
  |    Analysis        |     |    Restructuring      |     |    Engineering     |
  +--------------------+     +-----------------------+     +--------------------+
            ^                                                        |
            |                                                        v
  +--------------------+     +-----------------------+     +--------------------+
  | 6. Forward         | <-- | 5. Data               | <-- | 4. Code            |
  |    Engineering     |     |    Restructuring      |     |    Restructuring     |
  +--------------------+     +-----------------------+     +--------------------+
```

---

## 7. Unit 4: Defect Amplification Model (With vs. Without Reviews)

Corresponds to Problem 4 in [unit2_to_4_solved_numericals_and_case_studies.md](../Case-Studies/unit2_to_4_solved_numericals_and_case_studies.md):

```text
CASE A (NO REVIEWS):
  [Prelim Design: 10] --(0% caught)--> [10 * 2 + 12 = 32] --(0% caught)--> [32 * 2 + 20 = 84]
                                                                                 |
                                             Testing (75%): 63 fixed, 21 ESCAPED v

CASE B (WITH FTRs: 60% Prelim, 50% Detail, 50% Code):
  [Prelim: 10] --(6 fixed)--> [4 * 2 + 12 = 20] --(10 fixed)--> [10 * 2 + 20 = 40] --(20 fixed)--> [20]
                                                                                                     |
                                                                Testing (75%): 15 fixed, 5 ESCAPED   v
```

---

## 8. Unit 4: SCM Change Control Workflow & I-CASE Architecture

```text
SCM CHANGE CONTROL WORKFLOW:
  [Developer / Client] ---> [Engineering Change Request (ECR)]
                                        |
                                        v
                            [Impact & Cost Evaluation]
                                        |
                                        v
                       [Change Control Board (CCB) Review]
                          /                           \
                     Rejected                       Approved
                        |                              |
                        v                              v
                   [Close ECR]             [Engineering Change Order (ECO)]
                                                       |
                                                       v
                                          [Check-Out -> Modify -> QA]
                                                       |
                                                       v
                                         [Check-In & Audit -> New Baseline]

I-CASE 5-LAYER ARCHITECTURE:
  +-------------------------------------------------------------------+
  |               User Interface Layer (Presentation Integration)     |
  +-------------------------------------------------------------------+
  |               Tools Layer: Upper / Lower / Cross-CASE (Control)   |
  +-------------------------------------------------------------------+
  |               Object Management Layer (Versioning, Locking, SCM)  |
  +-------------------------------------------------------------------+
  |               Shared CASE Repository (Data & Process Integration) |
  +-------------------------------------------------------------------+
  |               Portability Services / OS / Hardware Platform       |
  +-------------------------------------------------------------------+
```
