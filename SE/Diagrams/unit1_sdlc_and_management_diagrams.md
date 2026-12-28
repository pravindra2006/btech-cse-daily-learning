# Software Engineering: Unit 1 — SDLC & Project Management Diagrams

Exam-ready ASCII reference diagrams for **Unit 1** (`PEC-CSE-311G`) covering software failure curves, SDLC models, staffing curves, team topologies, risk management, and CPM/PERT activity networks.

- Full Notes: [unit1_introduction_and_project_management.md](../Notes/unit1_introduction_and_project_management.md)
- Quick Revision Sheet: [unit1_revision_sheet.md](../Notes/unit1_revision_sheet.md)
- Solved Numericals & Case Studies: [unit1_solved_numericals_and_case_studies.md](../Case-Studies/unit1_solved_numericals_and_case_studies.md)

---

## 1. Hardware Bathtub Curve vs. Software Failure Curve

```text
HARDWARE (Physical Wear-Out: Bathtub Curve)
Failure
Rate ^
     | \                                        /
     |  \  Infant                            /  Wear Out
     |   \ Mortality                       /
     |    \______________________________/
     |        Useful Life (Steady State)
     +----------------------------------------------> Time

SOFTWARE (Idealized vs. Actual Change-Induced Deterioration)
Failure
Rate ^
     | \
     |  \             /\      /\      /\   Actual Curve (Spikes from changes /
     |   \           /  \    /  \    /  \  side-effect defects -> Deterioration)
     |    \_________/____\__/____\__/____\________
     |     \______________________________________ Idealized Curve (No wear-out)
     +----------------------------------------------> Time
                    ^ Change 1  ^ Change 2  ^ Change 3
```

---

## 2. Iterative Waterfall Model (with Feedback Loops)

```text
+-------------------+
| Feasibility Study |
+-------------------+
          |  ^
          v  |
+---------------------------+
| Requirements & SRS        |
+---------------------------+
          |  ^
          v  |
+---------------------------+
| Software Design           |
+---------------------------+
          |  ^
          v  |
+---------------------------+
| Coding & Unit Testing     |
+---------------------------+
          |  ^
          v  |
+---------------------------+
| Integration & System Test |
+---------------------------+
          |  ^
          v  |
+---------------------------+
| Maintenance (~60% effort) |
+---------------------------+
```

---

## 3. V-Model (Verification & Validation Mapping)

```text
Requirements Analysis  ==============================>  Acceptance Testing
     \                                                        /
      v                                                      ^
   Architectural Design  =========================>  System Testing
           \                                              /
            v                                            ^
         Component Design  ================>  Integration Testing
                 \                                    /
                  v                                  ^
               Coding  ====================>  Unit Testing
                       (Implementation Base)
```

---

## 4. Boehm's Spiral Model (Four Quadrants)

```text
           Q1: Determine Objectives,           Q2: Evaluate Alternatives,
               Alternatives & Constraints          Identify & Resolve Risks
                         \                            /
                          \     +--------------+     /
                           \    | Risk Analysis|    /
                            \   | & Prototype  |   /
               - - - - - - - - -+--------------+- - - - - - - - -
                            /   ^              v   \
                           /    |  Review &    |    \
                          /     |  Commit      |     \
                         /      +--------------+      \
           Q4: Plan Next Phase                 Q3: Develop & Verify
               (Customer Review)                   Next-Level Product

   * Radial distance from origin = Cumulative Cost ($)
   * Angular progress           = Progress through one spiral cycle
```

---

## 5. Norden–Rayleigh Staffing Curve & Putnam Trade-Off

```text
Staffing
y(t) ^              Peak Staffing at t = t_d
     |                  * *
     |                *     *
     |              *   |     *
     |            *     |       *
     |          *  39.35% | ~60.65% *     (Coding ends ~ t_d;
     |        *    effort |  effort   *    Test + Maint follow)
     |      *             |              * *
     +----+---------------+--------------------+---------> Time (t)
          0              t_d                Delivery / Maintenance

Putnam Effort-Schedule Law:   K = L^3 / (C_k^3 * t_d^4)
  * Compressing t_d by 20% (0.8 t_d) => Effort multiplies by (1/0.8)^4 = 2.44x!
  * Below ~0.75 * t_d(min) lies the IMPOSSIBLE REGION (Brooks' Law kicks in).
```

---

## 6. Software Team Structures

```text
(a) Democratic Decentralized (DD)       (b) Controlled Centralized (CC / Chief Prog.)
    All-to-all: n(n-1)/2 paths              Star topology: (n-1) primary paths

         [Dev 1] --- [Dev 2]                         [Chief Programmer]
          |   \     /   |                           /        |         \
          |    \   /    |                          v         v          v
          |     \ /     |                     [Backup]  [Librarian]  [Specialists]
          |     / \     |
         [Dev 4] --- [Dev 3]

(c) Controlled Decentralized (CD / Mixed)

                     [Project Leader]
                      /            \
            [Subteam Lead A]   [Subteam Lead B]
              /        \         /        \
           [Dev]      [Dev]   [Dev]      [Dev]
```

---

## 7. Risk Management (RMMM) & Risk Table Cut-Off

```text
Risk Identification (Checklist)
        |
        v
Risk Projection: RE = Probability (P) x Consequence (C)
        |
        v
Sort Risk Table descending by RE  --->  Draw Cut-Off Line
   | Above Cut-Off: Execute RMMM (Mitigate + Monitor + Manage)
   | Below Cut-Off: Watchlist only (low expected impact)
```

---

## 8. CPM / PERT Activity Network (Worked Example Topology)

Corresponds directly to Problem 5 in [unit1_solved_numericals_and_case_studies.md](../Case-Studies/unit1_solved_numericals_and_case_studies.md):

```text
                    +---[C (t=7)]-------------------+
                   /    ES=4,EF=11 | LS=7,LF=14     \
                  /     Slack = 3                    v
       +---[A (t=4)]                               [G (t=4)]---> [END: 18w]
      /    ES=0,EF=4    \                          ^   ES=14,EF=18
     /     Slack=2       v                        /    Slack=0 [CP]
[START]                 [D (t=3)] ---+           /
     \                  Slack=2      |          /
      \                              v         /
       +===[B (t=5)]===>[E (t=4)]===>[F (t=5)]+
           ES=0,EF=5    ES=5,EF=9    ES=9,EF=14
           Slack=0 [CP] Slack=0 [CP] Slack=0 [CP]

Legend:  ===>  Critical Path (B -> E -> F -> G = 5 + 4 + 5 + 4 = 18 weeks, Slack = 0)
         --->  Non-critical path with Slack > 0
```
