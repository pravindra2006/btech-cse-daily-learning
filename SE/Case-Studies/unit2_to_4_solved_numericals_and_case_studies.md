# Software Engineering: Unit 2–4 — Solved Numericals & Case Studies

Worked university-exam numericals and scenario case studies spanning **Units 2, 3, and 4** of `PEC-CSE-311G`, verified end-to-end by [unit2_to_4_revision_verifier.py](./unit2_to_4_revision_verifier.py).

- Notes: [Unit 2](../Notes/unit2_requirements_and_system_design.md) · [Unit 3](../Notes/unit3_architecture_testing_maintenance.md) · [Unit 4](../Notes/unit4_sqa_reliability_scm_case.md)
- Quick Revision Sheet: [unit2_to_4_revision_sheet.md](../Notes/unit2_to_4_revision_sheet.md)
- Reference Diagrams: [unit2_to_4_design_testing_sqa_diagrams.md](../Diagrams/unit2_to_4_design_testing_sqa_diagrams.md)

---

## Problem 1 (Unit 2): Structured Analysis & Modular Design Refactoring

### Part A: Data Dictionary & DFD Balancing Check
For a **Hospital Appointment & Billing System**:
- **Level-0 Context Diagram** has 1 bubble (`0.0 Hospital Appointment & Bill System`) with `1` incoming external flow (`patient_info` from `Patient`) and `3` outgoing external flows (`appt_slip -> Patient`, `invoice_bill -> Patient`, `daily_schedule -> Doctor`).
- **Level-1 DFD** splits `0.0` into `1.0 Register / Verify Patient`, `2.0 Schedule Appointment`, `3.0 Generate Bill` plus two internal stores (`D1: Patients`, `D2: Appointments`).
- **Balancing Check:** Net external boundary flows of Level-1 (`1` incoming from `Patient`, `2` outgoing to `Patient`, `1` outgoing to `Doctor`) match Level-0 (`1` in, `3` out) **100%**. Internal flows (`verified_id`, `slot_data`, `appt_details`) stay hidden inside Level-1.

**Sample Data Dictionary Entries:**
```text
Patient_Record   = Patient_ID + Full_Name + Phone + [ Male | Female | Other ] + (Blood_Group)
Full_Name        = First_Name + (Middle_Name) + Last_Name
Appointment_Slip = Appt_ID + Patient_ID + Doctor_Name + Appt_Date + Slot_Time
Bill_Statement   = Bill_ID + Patient_ID + 1{ Charge_Line }20 + Total_Amount
```

### Part B: Cohesion & Coupling Classification and Refactoring
**Problematic Legacy Module:**
```c
// Global state shared across files
extern struct HospitalConfig g_config;

void handle_patient_ops(struct Patient p, int mode_flag) {
    if (mode_flag == 1) {
        printf("Patient: %s\n", p.name);        // Only uses p.name
    } else if (mode_flag == 2) {
        g_config.active_patients += 1;          // Mutates global config
        save_to_db(p);
    } else {
        reset_printer_buffer();                 // Unrelated hardware reset
    }
}
```
1. **Diagnosis:**
   - **Cohesion:** Combines unrelated `reset_printer_buffer()` with logically similar UI/DB operations switched via `mode_flag` $\implies$ **Coincidental / Logical Cohesion** (worst tier!).
   - **Coupling:** Passes entire `struct Patient` when mode 1 needs only `name` (**Stamp Coupling**); relies on `mode_flag` to control branch execution (**Control Coupling**); mutates `g_config` directly (**Common / Global Coupling**).
2. **Clean Refactored Design (Functional Cohesion + Data Coupling):**
   - `print_patient_badge(const char *patient_name)` $\to$ **Functional Cohesion**, **Data Coupling**
   - `register_patient(const struct Patient *p)` + `increment_active_count()` $\to$ **Functional Cohesion**, **Data/Encapsulated access**
   - `reset_printer_buffer()` $\to$ separate hardware utility module (**Functional Cohesion**)

---

## Problem 2 (Unit 3): White-Box Basis Path Testing & McCabe Cyclomatic Complexity

**Question:** Draw the Control Flow Graph (CFG), calculate Cyclomatic Complexity $V(G)$ using all three methods, construct the Connection Matrix, and list an independent basis set with concrete test inputs for:

```python
def sum_positive_weighted(arr, n):
    total = 0                  # Node 1
    i = 0                      # Node 1
    while i < n:               # Node 2 (Predicate P1)
        if arr[i] > 0:         # Node 3 (Predicate P2)
            if arr[i] % 2 == 0:# Node 4 (Predicate P3)
                total += arr[i]      # Node 5
            else:
                total += arr[i] // 2 # Node 6
        i += 1                 # Node 7
    return total               # Node 8
```

**Solution:**
1. **CFG Counts:**
   - **Nodes ($N$):** `{1, 2, 3, 4, 5, 6, 7, 8}` $\implies \mathbf{N = 8}$
   - **Edges ($E$):** `(1,2), (2,3), (2,8), (3,4), (3,7), (4,5), (4,6), (5,7), (6,7), (7,2)` $\implies \mathbf{E = 10}$
   - **Predicate Nodes ($P$):** Nodes `2`, `3`, `4` $\implies \mathbf{P = 3}$
   - **Regions ($R$):** Inner diamond `(4->5->7->6->4)`, `if` bypass `(3->4->6->7->3)`, `while` back-edge loop `(2->3->7->2)`, plus outer unbounded region $\implies \mathbf{R = 4}$

2. **Cyclomatic Complexity $V(G)$ (All Methods Agree):**
   - $V(G) = E - N + 2 = 10 - 8 + 2 = \mathbf{4}$
   - $V(G) = P + 1 = 3 + 1 = \mathbf{4}$
   - $V(G) = R = \mathbf{4}$

3. **Connection Matrix Row-Weight Check:**
   Out-degrees of nodes `1..8` are `[1, 2, 2, 2, 1, 1, 1, 0]`:
   $$V(G) = \sum_{\text{non-exit rows}} (\text{row\_weight} - 1) + 1 = (0 + 1 + 1 + 1 + 0 + 0 + 0) + 1 = \mathbf{4}$$

4. **Independent Basis Set (4 Paths) & Concrete Test Cases:**

   | Path # | Execution Path | New Edge(s) Covered | Input `(arr, n)` | Expected Output |
   | :---: | :--- | :--- | :--- | :---: |
   | **Path 1** | `1 -> 2 -> 8` | `(1,2), (2,8)` | `([], 0)` | `0` |
   | **Path 2** | `1 -> 2 -> 3 -> 7 -> 2 -> 8` | `(2,3), (3,7), (7,2)` | `([-5], 1)` | `0` |
   | **Path 3** | `1 -> 2 -> 3 -> 4 -> 5 -> 7 -> 2 -> 8` | `(3,4), (4,5), (5,7)` | `([4], 1)` | `4` |
   | **Path 4** | `1 -> 2 -> 3 -> 4 -> 6 -> 7 -> 2 -> 8` | `(4,6), (6,7)` | `([5], 1)` | `2` |

---

## Problem 3 (Unit 3): Black-Box BVA/ECP & Architectural Complexity Metrics

### Part A: Black-Box Equivalence Partitioning & Boundary Value Analysis
A discount-eligibility function accepts `Quantity q` $\in [1, 100]$ and `Age a` $\in [18, 65]$ ($n = 2$ independent integer inputs).

1. **Equivalence Classes (ECP):**
   - `q`: Valid `1 <= q <= 100`; Invalid `q < 1`, `q > 100`
   - `a`: Valid `18 <= a <= 65`; Invalid `a < 18`, `a > 65`
   - Minimum weak/robust ECP suite: `1` valid case `(50, 41)` + `4` single-fault invalid cases `(0, 41)`, `(101, 41)`, `(50, 17)`, `(50, 66)` = **5 test cases**.
2. **Standard Boundary Value Analysis ($4n + 1 = 4(2) + 1 = \mathbf{9}$ cases):**
   - Boundary points for `q`: `{1, 2, 50, 99, 100}`; for `a`: `{18, 19, 41, 64, 65}`.
   - Test suite (holding non-varied input at nominal `50` / `41`):
     `(1,41), (2,41), (99,41), (100,41), (50,18), (50,19), (50,64), (50,65), (50,41)` $\implies \mathbf{9\text{ cases}}$.
3. **Robust BVA ($6n + 1 = 6(2) + 1 = \mathbf{13}$ cases):** Adds `(0,41), (101,41), (50,17), (50,66)`.
4. **Worst-Case BVA ($5^n = 5^2 = \mathbf{25}$ cases)** and **Robust Worst-Case ($7^n = 7^2 = \mathbf{49}$ cases)**.

### Part B: Architectural Complexity (Henry–Kafura & Card–Glass)
Consider module `ProcessOrder` in a Structure Chart with `length = 60` LOC, `fan-in = 2`, `fan-out = 4`, and I/O variables `V_i = 8`:
- **Henry–Kafura Information Flow Complexity:**
  $$C_{\text{HK}} = \text{length} \times (\text{fan-in} \times \text{fan-out})^2 = 60 \times (2 \times 4)^2 = 60 \times 64 = \mathbf{3{,}840}$$
- **Card–Glass Design Complexity:**
  - Structural complexity: $S_i = (\text{fan-out})^2 = 4^2 = \mathbf{16}$
  - Data complexity: $D_i = \dfrac{V_i}{\text{fan-out} + 1} = \dfrac{8}{4 + 1} = \mathbf{1.6}$
  - Total module complexity: $C_i = S_i + D_i = 16 + 1.6 = \mathbf{17.6}$

---

## Problem 4 (Unit 4): Defect Amplification & Removal Model (FTR Cost-Benefit)

**Question:** A project generates `10` errors during **Preliminary Design**, `12` new errors during **Detailed Design** (amplification $k_2 = 2$), and `20` new errors during **Coding** (amplification $k_3 = 2$). Integration/System Testing removes $\eta_4 = 75\%$ of remaining errors. Compare:
- **Case A (No Reviews):** $\eta_1 = \eta_2 = \eta_3 = 0\%$.
- **Case B (With FTRs):** Preliminary Design Review ($\eta_1 = 60\%$), Detailed Design Review ($\eta_2 = 50\%$), Code Inspection ($\eta_3 = 50\%$).

Defect fix costs are: Prelim Design `$200`, Detailed Design `$400`, Coding `$600`, Testing `$1,500`, Post-Release Field `$8,000`. Compute **DRE**, **escaped field defects**, and **total defect cost**.

**Solution:**

| Phase | Case A (No Reviews) | Case B (With FTRs) |
| :--- | :--- | :--- |
| **1. Preliminary Design** (`10` new) | `0` removed $\to$ **`10`** pass | `60%` of `10` = **`6` removed** ($1,200) $\to$ **`4`** pass |
| **2. Detailed Design** ($k_2=2$, `12` new) | $10(2)+12 = 32$; `0` removed $\to$ **`32`** pass | $4(2)+12 = 20$; `50%` = **`10` removed** ($4,000) $\to$ **`10`** pass |
| **3. Coding** ($k_3=2$, `20` new) | $32(2)+20 = 84$; `0` removed $\to$ **`84`** enter test | $10(2)+20 = 40$; `50%` = **`20` removed** ($12,000) $\to$ **`20`** enter test |
| **4. Testing** ($\eta_4 = 75\%$) | **`63` removed** ($94,500) $\to$ **`21` escape** | **`15` removed** ($22,500) $\to$ **`5` escape** |
| **5. Field Maintenance** | `21` escaped $\times$ `$8,000` = `$168,000` | `5` escaped $\times$ `$8,000` = `$40,000` |

- **Case A Totals:**
  - Pre-release caught $E_A = 63$, Escaped $D_A = 21 \implies \text{DRE}_A = \dfrac{63}{63 + 21} = \mathbf{75.00\%}$
  - Total Cost $A = 94{,}500 + 168{,}000 = \mathbf{\$262{,}500}$
- **Case B Totals:**
  - Pre-release caught $E_B = 6 + 10 + 20 + 15 = 51$, Escaped $D_B = 5 \implies \text{DRE}_B = \dfrac{51}{51 + 5} = \mathbf{91.07\%}$
  - Total Cost $B = 1{,}200 + 4{,}000 + 12{,}000 + 22{,}500 + 40{,}000 = \mathbf{\$79{,}700}$
- **Impact of FTRs:** Saves **$\$182{,}800$ ($69.64\%$)** in defect rework cost while reducing customer-facing defects from **`21` down to `5` ($76.19\%$ reduction)**!

---

## Problem 5 (Unit 4): Statistical SQA (Pareto + Defect Index) & Software Reliability

### Part A: Statistical SQA — Pareto Analysis & Defect Index ($DI$)
In a `20 KLOC` release, `100` defects are categorized by root cause:
- `IES` (Incomplete/Erroneous Spec): `44`
- `MCC` (Misinterpretation of Customer Comm): `36`
- `EL` (Error in Logic): `9`
- `VPL` (Violation of Programming Standards): `5`
- `ED` (Error in Data Representation): `4`
- `PLT` (Poor/Incomplete Testing): `2`

1. **Pareto 80/20 Identification:** Top `2` categories (`IES + MCC = 44 + 36 = 80`) account for **`80%`** of all errors—management should mandate SRS checklists and customer review sign-offs first!
2. **Defect Index ($DI$):** Given severity counts `Serious = 8` ($w_s = 10$), `Moderate = 32` ($w_m = 3$), `Trivial = 60` ($w_t = 1$) across $PS = 20\text{ KLOC}$:
   $$DI = \frac{10(8) + 3(32) + 1(60)}{20} = \frac{80 + 96 + 60}{20} = \frac{236}{20} = \mathbf{11.80}$$

### Part B: Availability, Downtime SLA & Musa Reliability Growth Model
1. **Service Availability ($720\text{ hours}$ in 30 days; `3` failures with repairs `40`, `50`, `90` min):**
   - Total downtime $= 40 + 50 + 90 = 180\text{ min} = \mathbf{3\text{ hours}}$; Uptime $= 720 - 3 = \mathbf{717\text{ hours}}$.
   - $\text{MTTF} = \dfrac{717}{3} = \mathbf{239\text{ hours}}$, $\quad \text{MTTR} = \dfrac{3}{3} = \mathbf{1\text{ hour}}$, $\quad \text{MTBF} = 239 + 1 = \mathbf{240\text{ hours}}$.
   - $\text{Availability } (A) = \dfrac{239}{240} \times 100\% = \mathbf{99.5833\%}$.
2. **"Five Nines" (`99.999%`) Annual Downtime Budget** (`365 days = 525,600 min`):
   $$\text{Max Downtime} = 525{,}600 \times (1 - 0.99999) = \mathbf{5.256\text{ minutes/year}}$$
3. **Musa Basic Execution Time Model ($\lambda_0 = 10\text{ failures/CPU hr},\ \nu_0 = 100,\ \tau = 20\text{ CPU hrs}$):**
   - $\lambda(20) = 10 \cdot e^{-(10/100)\cdot 20} = 10 \, e^{-2} \approx \mathbf{1.3534\text{ failures/CPU hr}}$
   - $\mu(20) = 100 \cdot (1 - e^{-2}) \approx \mathbf{86.47\text{ cumulative failures experienced}}$
