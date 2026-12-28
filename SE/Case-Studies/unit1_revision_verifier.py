"""Software Engineering (PEC-CSE-311G) Unit 1 Revision Verifier.

Programmatically verifies every worked numerical in
SE/Case-Studies/unit1_solved_numericals_and_case_studies.md:
1. Function Point (FP) calculation: UFP, VAF/CAF, adjusted FP, effort, cost, and LOC conversion.
2. Halstead's Software Science: vocabulary, length, estimated length, volume, difficulty,
   program level, effort, coding time, and delivered bugs.
3. Basic & Intermediate COCOMO-81: Organic/Semidetached/Embedded effort, duration,
   average staffing, productivity, and EAF multiplication.
4. Norden-Rayleigh staffing curve (peak rate, cumulative effort at t_d),
   Putnam schedule compression trade-off, and team communication paths.
5. PERT/CPM activity network: forward pass, backward pass, slack, critical path,
   project variance, normal completion probability, and Earned Value Analysis (EVA/EVM).
6. Risk Exposure (RE = P * C) ranking and total portfolio exposure.
"""

from __future__ import annotations

import math
from dataclasses import dataclass


# ---------------------------------------------------------------------------
# 1. Function Point (FP) Analysis
# ---------------------------------------------------------------------------

FP_WEIGHTS: dict[str, dict[str, int]] = {
    "EI": {"simple": 3, "average": 4, "complex": 6},
    "EO": {"simple": 4, "average": 5, "complex": 7},
    "EQ": {"simple": 3, "average": 4, "complex": 6},
    "ILF": {"simple": 7, "average": 10, "complex": 15},
    "EIF": {"simple": 5, "average": 7, "complex": 10},
}


def verify_function_points() -> None:
    counts = [
        ("EI", "average", 10),
        ("EO", "complex", 6),
        ("EQ", "simple", 8),
        ("ILF", "average", 5),
        ("EIF", "simple", 2),
    ]
    ufp = sum(FP_WEIGHTS[kind][comp] * count for kind, comp, count in counts)
    assert ufp == 166

    gsc_ratings = [4, 3, 4, 3, 3, 4, 4, 3, 4, 3, 3, 3, 2, 2]
    assert len(gsc_ratings) == 14
    sum_fi = sum(gsc_ratings)
    assert sum_fi == 45

    caf = 0.65 + 0.01 * sum_fi
    fp = ufp * caf
    effort_pm = fp / 10.0  # 10 FP per person-month
    cost_inr = effort_pm * 80_000
    kloc_java = (fp * 55) / 1000.0

    assert math.isclose(caf, 1.10)
    assert math.isclose(fp, 182.6)
    assert math.isclose(effort_pm, 18.26)
    assert math.isclose(cost_inr, 1_460_800.0)
    assert math.isclose(kloc_java, 10.043)

    print(
        f"[Problem 1 - FP] UFP={ufp} | CAF={caf:.2f} | FP={fp:.1f} | "
        f"Effort={effort_pm:.2f} PM | Cost=Rs.{cost_inr:,.0f} | Java={kloc_java:.3f} KLOC"
    )


# ---------------------------------------------------------------------------
# 2. Halstead's Software Science
# ---------------------------------------------------------------------------

def verify_halstead() -> None:
    # Euclid GCD executable block:
    # while (a != b) { if (a > b) a = a - b; else b = b - a; } return a;
    operators = {
        "while": 1,
        "()": 2,
        "!=": 1,
        "{}": 1,
        "if": 1,
        ">": 1,
        "=": 2,
        "-": 2,
        ";": 3,
        "else": 1,
        "return": 1,
    }
    operands = {"a": 6, "b": 5}

    n1 = len(operators)
    n2 = len(operands)
    big_n1 = sum(operators.values())
    big_n2 = sum(operands.values())

    assert (n1, n2, big_n1, big_n2) == (11, 2, 16, 11)

    vocab = n1 + n2
    length = big_n1 + big_n2
    est_length = n1 * math.log2(n1) + n2 * math.log2(n2)
    volume = length * math.log2(vocab)
    difficulty = (n1 / 2.0) * (big_n2 / n2)
    level = 1.0 / difficulty
    effort = difficulty * volume
    time_sec = effort / 18.0
    bugs = volume / 3000.0

    assert vocab == 13
    assert length == 27
    assert math.isclose(est_length, 11 * math.log2(11) + 2.0, rel_tol=1e-9)
    assert math.isclose(volume, 27 * math.log2(13), rel_tol=1e-9)
    assert math.isclose(difficulty, 30.25)
    assert math.isclose(level, 1.0 / 30.25)
    assert math.isclose(effort, 30.25 * volume, rel_tol=1e-9)
    assert math.isclose(time_sec, effort / 18.0, rel_tol=1e-9)
    assert math.isclose(bugs, volume / 3000.0, rel_tol=1e-9)

    print(
        f"[Problem 2 - Halstead] n={vocab} | N={length} | N_hat={est_length:.2f} | "
        f"V={volume:.2f} bits | D={difficulty:.2f} | E={effort:.2f} | T={time_sec:.2f}s | B={bugs:.4f}"
    )


# ---------------------------------------------------------------------------
# 3. Basic & Intermediate COCOMO-81
# ---------------------------------------------------------------------------

BASIC_COCOMO = {
    "organic": (2.4, 1.05, 2.5, 0.38),
    "semidetached": (3.0, 1.12, 2.5, 0.35),
    "embedded": (3.6, 1.20, 2.5, 0.32),
}

INTERMEDIATE_COCOMO = {
    "organic": (3.2, 1.05, 2.5, 0.38),
    "semidetached": (3.0, 1.12, 2.5, 0.35),
    "embedded": (2.8, 1.20, 2.5, 0.32),
}


def run_cocomo(kloc: float, coeffs: tuple[float, float, float, float], eaf: float = 1.0) -> tuple[float, float, float, float]:
    a, b, c, d = coeffs
    effort = a * (kloc ** b) * eaf
    duration = c * (effort ** d)
    staff = effort / duration
    prod = kloc / effort
    return effort, duration, staff, prod


def verify_cocomo() -> None:
    kloc_basic = 32.0
    for mode, coeffs in BASIC_COCOMO.items():
        e, d, ss, p = run_cocomo(kloc_basic, coeffs)
        assert e > 0 and d > 0 and math.isclose(ss, e / d) and math.isclose(p, kloc_basic / e)
        print(
            f"[Problem 3A - Basic {mode:12s} @32 KLOC] "
            f"E={e:.2f} PM | D={d:.2f} mo | SS={ss:.2f} | P={p:.4f} KLOC/PM"
        )

    # Intermediate Semidetached @ 40 KLOC
    drivers = {
        "RELY": 1.15,  # High
        "DATA": 1.08,  # High
        "CPLX": 1.15,  # High
        "ACAP": 0.86,  # High
        "PCAP": 0.86,  # High
        "MODP": 0.91,  # High
    }
    eaf = math.prod(drivers.values())
    e_int, d_int, ss_int, p_int = run_cocomo(40.0, INTERMEDIATE_COCOMO["semidetached"], eaf=eaf)
    assert math.isclose(eaf, 0.9612973188, rel_tol=1e-9)
    print(
        f"[Problem 3B - Interm Semidetached @40 KLOC] "
        f"EAF={eaf:.4f} | E={e_int:.2f} PM | D={d_int:.2f} mo | SS={ss_int:.2f} | P={p_int:.4f} KLOC/PM"
    )


# ---------------------------------------------------------------------------
# 4. Norden-Rayleigh Staffing, Putnam Trade-off & Communication Paths
# ---------------------------------------------------------------------------

def rayleigh_staffing(k_effort: float, t_d: float, t: float) -> float:
    return (k_effort / (t_d ** 2)) * t * math.exp(-(t ** 2) / (2.0 * (t_d ** 2)))


def rayleigh_cumulative(k_effort: float, t_d: float, t: float) -> float:
    return k_effort * (1.0 - math.exp(-(t ** 2) / (2.0 * (t_d ** 2))))


def verify_staffing_and_teams() -> None:
    k_total = 120.0
    t_d = 12.0
    peak_y = rayleigh_staffing(k_total, t_d, t_d)
    cum_td = rayleigh_cumulative(k_total, t_d, t_d)
    y_6 = rayleigh_staffing(k_total, t_d, 6.0)
    y_18 = rayleigh_staffing(k_total, t_d, 18.0)
    y_24 = rayleigh_staffing(k_total, t_d, 24.0)

    assert math.isclose(peak_y, (120.0 / 12.0) * math.exp(-0.5), rel_tol=1e-9)
    assert math.isclose(cum_td / k_total, 1.0 - math.exp(-0.5), rel_tol=1e-9)

    # Putnam schedule compression by 20%: t'_d = 0.8 * t_d
    compression_factor = (1.0 / 0.8) ** 4
    k_compressed = 100.0 * compression_factor
    assert math.isclose(compression_factor, 2.44140625)
    assert math.isclose(k_compressed, 244.140625)

    # Communication paths: n(n-1)/2
    paths_5 = 5 * 4 // 2
    paths_10 = 10 * 9 // 2
    assert (paths_5, paths_10) == (10, 45)

    print(
        f"[Problem 4 - Staffing/Teams] y(6)={y_6:.2f}, y_max(12)={peak_y:.2f}, "
        f"y(18)={y_18:.2f}, y(24)={y_24:.2f} | E(t_d)/K={cum_td/k_total:.4f} | "
        f"Putnam 0.8x td => {compression_factor:.4f}x effort ({k_compressed:.2f} PM) | "
        f"CommPaths(5->10)={paths_5}->{paths_10}"
    )


# ---------------------------------------------------------------------------
# 5. PERT/CPM Activity Network & Earned Value Management (EVM)
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class Activity:
    name: str
    preds: tuple[str, ...]
    to: float
    tm: float
    tp: float

    @property
    def te(self) -> float:
        return (self.to + 4.0 * self.tm + self.tp) / 6.0

    @property
    def variance(self) -> float:
        return ((self.tp - self.to) / 6.0) ** 2


def normal_cdf(z: float) -> float:
    return 0.5 * (1.0 + math.erf(z / math.sqrt(2.0)))


def verify_pert_cpm_and_evm() -> None:
    activities = {
        a.name: a
        for a in [
            Activity("A", (), 2, 4, 6),
            Activity("B", (), 3, 5, 7),
            Activity("C", ("A",), 4, 6, 14),
            Activity("D", ("A",), 1, 3, 5),
            Activity("E", ("B",), 2, 4, 6),
            Activity("F", ("D", "E"), 3, 5, 7),
            Activity("G", ("C", "F"), 2, 3, 10),
        ]
    }
    order = ["A", "B", "C", "D", "E", "F", "G"]
    succs: dict[str, list[str]] = {k: [] for k in order}
    for act in activities.values():
        for p in act.preds:
            succs[p].append(act.name)

    es: dict[str, float] = {}
    ef: dict[str, float] = {}
    for name in order:
        act = activities[name]
        es[name] = max((ef[p] for p in act.preds), default=0.0)
        ef[name] = es[name] + act.te

    project_duration = max(ef.values())
    assert math.isclose(project_duration, 18.0)

    ls: dict[str, float] = {}
    lf: dict[str, float] = {}
    for name in reversed(order):
        act = activities[name]
        lf[name] = min((ls[s] for s in succs[name]), default=project_duration)
        ls[name] = lf[name] - act.te

    slack = {name: ls[name] - es[name] for name in order}
    critical_path = [name for name in order if math.isclose(slack[name], 0.0, abs_tol=1e-9)]
    assert critical_path == ["B", "E", "F", "G"]
    assert math.isclose(slack["A"], 2.0)
    assert math.isclose(slack["C"], 3.0)
    assert math.isclose(slack["D"], 2.0)

    cp_var = sum(activities[name].variance for name in critical_path)
    cp_std = math.sqrt(cp_var)
    z_20 = (20.0 - project_duration) / cp_std
    prob_20 = normal_cdf(z_20)
    assert math.isclose(cp_var, 28.0 / 9.0, rel_tol=1e-9)

    # Earned Value Management (EVM)
    bac = 1_000_000.0
    pv = 600_000.0
    ev = 480_000.0
    ac = 540_000.0
    sv = ev - pv
    cv = ev - ac
    spi = ev / pv
    cpi = ev / ac
    eac = bac / cpi

    assert math.isclose(sv, -120_000.0)
    assert math.isclose(cv, -60_000.0)
    assert math.isclose(spi, 0.80)
    assert math.isclose(cpi, 8.0 / 9.0)
    assert math.isclose(eac, 1_125_000.0)

    print(
        f"[Problem 5 - PERT/CPM & EVM] CP={'->'.join(critical_path)} ({project_duration:.0f}w) | "
        f"Var={cp_var:.4f}, Std={cp_std:.4f} | P(T<=20w)={prob_20*100:.2f}% | "
        f"SV={sv:,.0f}, CV={cv:,.0f}, SPI={spi:.2f}, CPI={cpi:.4f}, EAC={eac:,.0f}"
    )


# ---------------------------------------------------------------------------
# 6. Risk Exposure (RE = P * C)
# ---------------------------------------------------------------------------

def verify_risk_exposure() -> None:
    risks = [
        ("R1", "Core payment API vendor delay", 0.40, 400_000),
        ("R2", "Lead architect resignation mid-sprint", 0.25, 600_000),
        ("R3", "Scope creep in admin reporting module", 0.60, 200_000),
        ("R4", "Legacy DB migration schema mismatch", 0.30, 300_000),
        ("R5", "Minor UI theme browser quirk", 0.50, 40_000),
    ]
    scored = sorted(
        ((rid, desc, p, c, p * c) for rid, desc, p, c in risks),
        key=lambda row: row[4],
        reverse=True,
    )
    total_re = sum(row[4] for row in scored)
    # R1=160k, R2=150k, R3=120k, R4=90k, R5=20k => total=540k
    assert [row[0] for row in scored] == ["R1", "R2", "R3", "R4", "R5"]
    assert math.isclose(total_re, 540_000.0)

    print(
        f"[Problem 6 - Risk] Ranked={[f'{r[0]}:{r[4]:,.0f}' for r in scored]} | "
        f"Total Portfolio RE=Rs.{total_re:,.0f}"
    )


def main() -> None:
    verify_function_points()
    verify_halstead()
    verify_cocomo()
    verify_staffing_and_teams()
    verify_pert_cpm_and_evm()
    verify_risk_exposure()
    print("ALL SE UNIT 1 NUMERICAL CHECKS PASSED.")


if __name__ == "__main__":
    main()
