# Software Engineering: Unit 1 — Solved Numericals & Case Studies

Worked university-exam numericals and scenario case studies spanning **Unit 1** of `PEC-CSE-311G`, verified end-to-end by [unit1_revision_verifier.py](./unit1_revision_verifier.py).

- Full Unit 1 Notes: [unit1_introduction_and_project_management.md](../Notes/unit1_introduction_and_project_management.md)
- Quick Revision Sheet: [unit1_revision_sheet.md](../Notes/unit1_revision_sheet.md)
- Activity Network & Diagrams: [unit1_sdlc_and_management_diagrams.md](../Diagrams/unit1_sdlc_and_management_diagrams.md)

---

## Problem 1: Function Point (FP) Size, Effort, Cost & LOC Conversion

**Question:** A web-based inventory management module has the following functional counts:
- External Inputs (`EI`): `10` Average
- External Outputs (`EO`): `6` Complex
- External Inquiries (`EQ`): `8` Simple
- Internal Logical Files (`ILF`): `5` Average
- External Interface Files (`EIF`): `2` Simple

The 14 General System Characteristics ($F_1 \dots F_{14}$) are rated `[4, 3, 4, 3, 3, 4, 4, 3, 4, 3, 3, 3, 2, 2]`.
If historical team productivity is `10 FP / person-month`, monthly loaded cost is `₹80,000 / PM`, and language conversion for Java is `55 LOC / FP`, calculate: (a) UFP, (b) CAF, (c) Adjusted FP, (d) Effort & Cost, and (e) Estimated Java KLOC.

**Solution:**
1. **Unadjusted Function Points (UFP):**

   | Component | Count | Complexity Weight | Total |
   | :--- | :---: | :---: | :---: |
   | `EI` | 10 | 4 (Average) | `40` |
   | `EO` | 6 | 7 (Complex) | `42` |
   | `EQ` | 8 | 3 (Simple) | `24` |
   | `ILF` | 5 | 10 (Average) | `50` |
   | `EIF` | 2 | 5 (Simple) | `10` |
   | **Total UFP** | | | **`166`** |

2. **Complexity Adjustment Factor (CAF / VAF):**
   $$\sum_{i=1}^{14} F_i = 4+3+4+3+3+4+4+3+4+3+3+3+2+2 = 45$$
   $$\text{CAF} = 0.65 + 0.01 \times 45 = \mathbf{1.10}$$

3. **Adjusted Function Points (FP):**
   $$\text{FP} = \text{UFP} \times \text{CAF} = 166 \times 1.10 = \mathbf{182.6}$$

4. **Effort, Cost & Java Size:**
   - $\text{Effort} = \dfrac{182.6}{10} = \mathbf{18.26\text{ person-months}}$
   - $\text{Cost} = 18.26 \times 80{,}000 = \mathbf{₹14{,}60{,}800}$
   - $\text{Estimated Size} = \dfrac{182.6 \times 55}{1000} = \mathbf{10.043\text{ KLOC}}$

---

## Problem 2: Halstead's Software Science Metrics

**Question:** Compute Halstead's Vocabulary ($n$), Program Length ($N$), Estimated Length ($\hat{N}$), Volume ($V$), Difficulty ($D$), Program Level ($L$), Effort ($E$), Coding Time ($T$), and Delivered Bugs ($B$) for the following executable C block:

```c
while (a != b) {
    if (a > b)
        a = a - b;
    else
        b = b - a;
}
return a;
```

**Solution:**
Count distinct and total operators/operands (treating paired `()` and `{}` as one operator occurrence per pair):

| Operators ($n_1 = 11$) | Count | Operands ($n_2 = 2$) | Count |
| :--- | :---: | :--- | :---: |
| `while` | 1 | `a` | 6 |
| `()` | 2 | `b` | 5 |
| `!=` | 1 | | |
| `{}` | 1 | | |
| `if` | 1 | | |
| `>` | 1 | | |
| `=` | 2 | | |
| `-` | 2 | | |
| `;` | 3 | | |
| `else` | 1 | | |
| `return` | 1 | | |
| **Total $N_1$** | **16** | **Total $N_2$** | **11** |

- **Vocabulary:** $n = n_1 + n_2 = 11 + 2 = \mathbf{13}$
- **Length:** $N = N_1 + N_2 = 16 + 11 = \mathbf{27}$
- **Estimated Length:** $\hat{N} = 11 \log_2 11 + 2 \log_2 2 = 11(3.4594) + 2(1) \approx \mathbf{40.05}$
- **Volume:** $V = 27 \log_2 13 = 27(3.7004) \approx \mathbf{99.91\text{ bits}}$
- **Difficulty:** $D = \dfrac{n_1}{2} \cdot \dfrac{N_2}{n_2} = \dfrac{11}{2} \cdot \dfrac{11}{2} = \mathbf{30.25}$
- **Program Level:** $L = \dfrac{1}{D} = \dfrac{1}{30.25} \approx \mathbf{0.0331}$
- **Effort:** $E = D \times V = 30.25 \times 99.91 \approx \mathbf{3022.33\text{ mental discriminations}}$
- **Coding Time (Stroud $S = 18$):** $T = \dfrac{3022.33}{18} \approx \mathbf{167.91\text{ seconds}}$
- **Estimated Delivered Bugs:** $B = \dfrac{V}{3000} = \dfrac{99.91}{3000} \approx \mathbf{0.0333\text{ bugs}}$

---

## Problem 3: Basic & Intermediate COCOMO-81

### Part A: Basic COCOMO Comparison on `32 KLOC`
Compare Effort ($E$), Development Time ($D$), Average Staff ($SS$), and Productivity ($P$) across all three modes for $\text{KLOC} = 32$:

1. **Organic** ($a_b=2.4, b_b=1.05, c_b=2.5, d_b=0.38$):
   - $E = 2.4 \times 32^{1.05} = 2.4 \times 38.0546 = \mathbf{91.33\text{ PM}}$
   - $D = 2.5 \times (91.33)^{0.38} = \mathbf{13.90\text{ months}}$
   - $SS = \dfrac{91.33}{13.90} = \mathbf{6.57\text{ persons}}$, $\quad P = \dfrac{32}{91.33} = \mathbf{0.3504\text{ KLOC/PM}}$

2. **Semidetached** ($a_b=3.0, b_b=1.12, c_b=2.5, d_b=0.35$):
   - $E = 3.0 \times 32^{1.12} = 3.0 \times 48.5029 = \mathbf{145.51\text{ PM}}$
   - $D = 2.5 \times (145.51)^{0.35} = \mathbf{14.29\text{ months}}$
   - $SS = \dfrac{145.51}{14.29} = \mathbf{10.18\text{ persons}}$, $\quad P = \dfrac{32}{145.51} = \mathbf{0.2199\text{ KLOC/PM}}$

3. **Embedded** ($a_b=3.6, b_b=1.20, c_b=2.5, d_b=0.32$):
   - $E = 3.6 \times 32^{1.20} = 3.6 \times 64.0000 = \mathbf{230.40\text{ PM}}$
   - $D = 2.5 \times (230.40)^{0.32} = \mathbf{14.25\text{ months}}$
   - $SS = \dfrac{230.40}{14.25} = \mathbf{16.16\text{ persons}}$, $\quad P = \dfrac{32}{230.40} = \mathbf{0.1389\text{ KLOC/PM}}$

### Part B: Intermediate COCOMO on `40 KLOC` Semidetached Project
All 15 cost drivers are Nominal (`1.00`) except:
- `RELY` = High (`1.15`), `DATA` = High (`1.08`), `CPLX` = High (`1.15`)
- `ACAP` = High (`0.86`), `PCAP` = High (`0.86`), `MODP` = High (`0.91`)

1. **Effort Adjustment Factor (EAF):**
   $$\text{EAF} = 1.15 \times 1.08 \times 1.15 \times 0.86 \times 0.86 \times 0.91 = \mathbf{0.9613}$$
2. **Nominal & Adjusted Effort** ($a_i = 3.0, b_i = 1.12, c_i = 2.5, d_i = 0.35$):
   - $E_{\text{nom}} = 3.0 \times 40^{1.12} = 3.0 \times 62.2741 = 186.82\text{ PM}$
   - $E = 186.8222 \times 0.961297 = \mathbf{179.59\text{ PM}}$
3. **Duration, Staff & Productivity:**
   - $D = 2.5 \times (179.59)^{0.35} = \mathbf{15.38\text{ months}}$
   - $SS = \dfrac{179.59}{15.38} = \mathbf{11.68\text{ persons}}$, $\quad P = \dfrac{40}{179.59} = \mathbf{0.2227\text{ KLOC/PM}}$

---

## Problem 4: Norden–Rayleigh Staffing, Putnam Trade-off & Communication Paths

1. **Norden–Rayleigh Staffing Curve ($K = 120\text{ PM},\ t_d = 12\text{ months}$):**
   $$y(t) = \frac{120}{12^2} \cdot t \cdot e^{-t^2 / (2 \times 12^2)}$$
   - At $t = 6\text{ mo}$: $y(6) = \mathbf{4.41\text{ persons}}$
   - Peak staffing at $t = t_d = 12\text{ mo}$: $y_{\max} = \dfrac{120}{12} e^{-0.5} = \mathbf{6.07\text{ persons}}$
   - At $t = 18\text{ mo}$: $y(18) = \mathbf{4.87\text{ persons}}$; at $t = 24\text{ mo}$: $y(24) = \mathbf{2.71\text{ persons}}$
   - Cumulative effort delivered by peak time $t_d$: $E(12) = 120(1 - e^{-0.5}) = \mathbf{47.22\text{ PM}}$ ($\mathbf{39.35\%}$ of total life-cycle effort; remaining $60.65\%$ occurs after coding peaks).

2. **Putnam Schedule Compression:**
   A project requires $K = 100\text{ PM}$ over $t_d = 12\text{ months}$. If management compresses schedule by $20\%$ ($t'_d = 0.8\,t_d = 9.6\text{ months}$), since $K \propto t_d^{-4}$:
   $$K' = 100 \times \left(\frac{1}{0.8}\right)^4 = 100 \times 2.4414 = \mathbf{244.14\text{ PM}}$$
   *(A $20\%$ schedule cut more than doubles required effort!)*

3. **Team Communication Overhead:**
   In a Democratic Decentralized team, communication paths $= \dfrac{n(n-1)}{2}$:
   - For $n = 5$: $\dfrac{5 \times 4}{2} = \mathbf{10\text{ paths}}$
   - Doubling team to $n = 10$: $\dfrac{10 \times 9}{2} = \mathbf{45\text{ paths}}$ ($4.5\times$ coordination overhead for $2\times$ headcount).

---

## Problem 5: PERT/CPM Activity Network & Earned Value Management (EVM)

### Part A: PERT/CPM Schedule Analysis
Activities with durations $(t_o, t_m, t_p)$ in weeks:

| Activity | Preds | $(t_o, t_m, t_p)$ | $t_e = \frac{t_o+4t_m+t_p}{6}$ | $\sigma^2 = \left(\frac{t_p-t_o}{6}\right)^2$ | `ES` | `EF` | `LS` | `LF` | Slack | Critical? |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `A` | `—` | `(2, 4, 6)` | `4` | `4/9` | `0` | `4` | `2` | `6` | `2` | No |
| `B` | `—` | `(3, 5, 7)` | `5` | `4/9` | `0` | `5` | `0` | `5` | **`0`** | **Yes** |
| `C` | `A` | `(4, 6, 14)` | `7` | `25/9` | `4` | `11` | `7` | `14` | `3` | No |
| `D` | `A` | `(1, 3, 5)` | `3` | `4/9` | `4` | `7` | `6` | `9` | `2` | No |
| `E` | `B` | `(2, 4, 6)` | `4` | `4/9` | `5` | `9` | `5` | `9` | **`0`** | **Yes** |
| `F` | `D, E` | `(3, 5, 7)` | `5` | `4/9` | `9` | `14` | `9` | `14` | **`0`** | **Yes** |
| `G` | `C, F` | `(2, 3, 10)` | `4` | `16/9` | `14` | `18` | `14` | `18` | **`0`** | **Yes** |

- **Critical Path:** **`B -> E -> F -> G`**, Expected Duration **$T_e = 5 + 4 + 5 + 4 = \mathbf{18\text{ weeks}}$**.
- **Critical Path Variance:** $\sigma_{\text{CP}}^2 = \dfrac{4}{9} + \dfrac{4}{9} + \dfrac{4}{9} + \dfrac{16}{9} = \dfrac{28}{9} \approx \mathbf{3.1111} \implies \sigma_{\text{CP}} \approx \mathbf{1.7638\text{ weeks}}$.
- **Probability of Completion within $T_s = 20\text{ weeks}$:**
  $$Z = \frac{20 - 18}{1.7638} \approx 1.1339 \implies P(T \le 20) = \Phi(1.1339) \approx \mathbf{87.16\%}$$

### Part B: Earned Value Analysis (EVM)
At Week 6, `BAC = ₹10,00,000`, `PV = ₹6,00,000`, `EV = ₹4,80,000`, `AC = ₹5,40,000`:
- **Schedule Variance:** $SV = EV - PV = 4{,}80{,}000 - 6{,}00{,}000 = \mathbf{-₹1{,}20{,}000}$ *(behind schedule)*
- **Cost Variance:** $CV = EV - AC = 4{,}80{,}000 - 5{,}40{,}000 = \mathbf{-₹60{,}000}$ *(over budget)*
- **Schedule Performance Index:** $SPI = \dfrac{4{,}80{,}000}{6{,}00{,}000} = \mathbf{0.80}$ *(completing 80% of planned pace)*
- **Cost Performance Index:** $CPI = \dfrac{4{,}80{,}000}{5{,}40{,}000} = \dfrac{8}{9} \approx \mathbf{0.8889}$
- **Estimate at Completion:** $EAC = \dfrac{BAC}{CPI} = \dfrac{10{,}00{,}000}{8/9} = \mathbf{₹11{,}25{,}000}$ *(projected ₹1,25,000 cost overrun)*

---

## Problem 6: Risk Exposure Table & SDLC Selection Case Study

### Part A: Risk Table & RMMM Prioritization
Five identified project risks ranked by **Risk Exposure** ($\text{RE} = P \times C$):

| Rank | Risk ID & Description | Category | Probability ($P$) | Impact ($C$) | Risk Exposure ($\text{RE}$) | Action |
| :---: | :--- | :--- | :---: | :---: | :---: | :--- |
| 1 | `R1`: Core payment API vendor delay | Project / Technical | `0.40` | `₹4,00,000` | **`₹1,60,000`** | Above cut-off $\to$ RMMM |
| 2 | `R2`: Lead architect resignation mid-sprint | Project | `0.25` | `₹6,00,000` | **`₹1,50,000`** | Above cut-off $\to$ RMMM |
| 3 | `R3`: Scope creep in admin reporting module | Project / Business | `0.60` | `₹2,00,000` | **`₹1,20,000`** | Above cut-off $\to$ RMMM |
| 4 | `R4`: Legacy DB migration schema mismatch | Technical | `0.30` | `₹3,00,000` | **`₹90,000`** | Monitor / Sandbox test |
| 5 | `R5`: Minor UI theme browser quirk | Technical | `0.50` | `₹40,000` | **`₹20,000`** | Watchlist (below cut-off) |

- **Total Portfolio Exposure:** $\sum \text{RE} = \mathbf{₹5{,}40{,}000}$.
- **Sample RMMM for `R1` (Payment API Delay):**
  - *Mitigation:* Build an adapter interface (`PaymentGateway`) + sandbox stub early so checkout testing proceeds independently; pre-qualify secondary gateway.
  - *Monitoring:* Track weekly vendor sandbox SLA milestones and API contract freezes.
  - *Management:* Switch adapter implementation to secondary pre-approved gateway if vendor misses milestone by > 1 week.

### Part B: SDLC Model Selection Case Study

| Scenario | Recommended SDLC Model | Justification |
| :--- | :--- | :--- |
| **1. University Payroll System** (stable government rules, clear specs, fixed scope) | **Iterative Waterfall / V-Model** | Requirements are well-understood and stable; strong phase documentation & verification mapping reduce rework. |
| **2. Startup AI Healthcare App** (unclear UI workflows, high regulatory & ML accuracy risk) | **Spiral Model** *(or Prototyping + Agile)* | Explicit risk-analysis quadrant handles regulatory/accuracy risks via prototypes before heavy construction. |
| **3. Enterprise CRM Suite** (client needs working core billing in 1 month, analytics later) | **Incremental Model** | Delivers critical working core early (Increment 1) and layers secondary modules incrementally. |
| **4. Internal Inventory Portal** needed in 75 days using pre-built UI/ORM components | **RAD Model** | Modular business domain + component reuse + parallel teams enable 60–90 day delivery with low technical risk. |
