"""Software Engineering (PEC-CSE-311G) Unit 2-4 Revision Verifier.

Programmatically verifies every worked case study and numerical in
SE/Case-Studies/unit2_to_4_solved_numericals_and_case_studies.md:
1. Unit 2 DFD Level-0 vs Level-1 net boundary flow balancing.
2. Unit 3 White-Box Basis Path Testing: CFG node/edge/predicate/region counts,
   Connection Matrix row-weight formula, V(G) equivalence, 100% edge coverage across
   the 4 independent paths, and live execution of sum_positive_weighted().
3. Unit 3 Black-Box BVA/ECP (4n+1, 6n+1, 5^n, 7^n) & Architectural Complexity
   (Henry-Kafura and Card-Glass metrics).
4. Unit 4 Defect Amplification & Removal Model (Case A vs Case B DRE and costs).
5. Unit 4 Statistical SQA (Pareto 80/20, Defect Index), Availability (MTTF/MTTR/MTBF),
   Five-Nines downtime budget, and Musa Basic Execution Time reliability model.
"""

from __future__ import annotations

import math
from itertools import product


# ---------------------------------------------------------------------------
# 1. Unit 2: DFD Level-0 / Level-1 Boundary Flow Balancing
# ---------------------------------------------------------------------------

def verify_dfd_balancing() -> None:
    level0_external_in = {("Patient", "patient_info")}
    level0_external_out = {
        ("Patient", "appt_slip"),
        ("Patient", "invoice_bill"),
        ("Doctor", "daily_schedule"),
    }

    # Level-1 processes: (source, target, flow_name)
    level1_flows = [
        ("Patient", "1.0", "patient_info"),
        ("1.0", "D1", "patient_rec"),
        ("D1", "1.0", "patient_rec"),
        ("1.0", "2.0", "verified_id"),
        ("2.0", "Patient", "appt_slip"),
        ("2.0", "Doctor", "daily_schedule"),
        ("2.0", "D2", "slot_data"),
        ("D2", "2.0", "slot_data"),
        ("2.0", "3.0", "appt_details"),
        ("3.0", "Patient", "invoice_bill"),
    ]
    external_entities = {"Patient", "Doctor"}
    internal_nodes = {"1.0", "2.0", "3.0", "D1", "D2"}

    # Ensure zero illegal direct flows (External<->External, Store<->Store, External<->Store)
    stores = {"D1", "D2"}
    processes = {"1.0", "2.0", "3.0"}
    for src, dst, _ in level1_flows:
        assert not (src in external_entities and dst in external_entities)
        assert not (src in stores and dst in stores)
        assert not (src in external_entities and dst in stores)
        assert not (src in stores and dst in external_entities)
        assert (src in processes) or (dst in processes)

    level1_ext_in = {(src, name) for src, dst, name in level1_flows if src in external_entities and dst in internal_nodes}
    level1_ext_out = {(dst, name) for src, dst, name in level1_flows if src in internal_nodes and dst in external_entities}

    assert level0_external_in == level1_ext_in
    assert level0_external_out == level1_ext_out
    print(
        f"[Unit 2 - DFD Balancing] Verified: {len(level1_ext_in)} external IN, "
        f"{len(level1_ext_out)} external OUT match Level-0 exactly with 0 illegal flows."
    )


# ---------------------------------------------------------------------------
# 2. Unit 3: White-Box Basis Path Testing & Cyclomatic Complexity
# ---------------------------------------------------------------------------

def sum_positive_weighted(arr: list[int], n: int) -> int:
    total = 0
    i = 0
    while i < n:
        if arr[i] > 0:
            if arr[i] % 2 == 0:
                total += arr[i]
            else:
                total += arr[i] // 2
        i += 1
    return total


def verify_basis_path_testing() -> None:
    nodes = [1, 2, 3, 4, 5, 6, 7, 8]
    edges = [
        (1, 2),
        (2, 3),
        (2, 8),
        (3, 4),
        (3, 7),
        (4, 5),
        (4, 6),
        (5, 7),
        (6, 7),
        (7, 2),
    ]
    predicates = {2, 3, 4}
    regions = 4  # 3 bounded loops/branches + 1 outer region

    n_nodes = len(nodes)
    n_edges = len(edges)
    p_nodes = len(predicates)

    v_edges_nodes = n_edges - n_nodes + 2
    v_predicates = p_nodes + 1

    # Connection matrix row-weight check: sum(out_degree - 1 for non-exit nodes) + 1
    adj = {u: [v for src, v in edges if src == u] for u in nodes}
    v_conn_matrix = sum(len(adj[u]) - 1 for u in nodes if adj[u]) + 1

    assert (n_nodes, n_edges, p_nodes) == (8, 10, 3)
    assert v_edges_nodes == v_predicates == regions == v_conn_matrix == 4

    basis_paths = [
        ([1, 2, 8], ([], 0), 0),
        ([1, 2, 3, 7, 2, 8], ([-5], 1), 0),
        ([1, 2, 3, 4, 5, 7, 2, 8], ([4], 1), 4),
        ([1, 2, 3, 4, 6, 7, 2, 8], ([5], 1), 2),
    ]
    assert len(basis_paths) == v_edges_nodes

    covered_edges: set[tuple[int, int]] = set()
    for path, args, expected in basis_paths:
        path_edges = set(zip(path, path[1:]))
        assert path_edges.issubset(set(edges))
        # Independent path must introduce at least one previously unseen edge
        assert len(path_edges - covered_edges) >= 1
        covered_edges |= path_edges
        assert sum_positive_weighted(*args) == expected

    assert covered_edges == set(edges)
    print(
        f"[Unit 3 - Basis Path] N={n_nodes}, E={n_edges}, P={p_nodes}, R={regions} => "
        f"V(G)={v_edges_nodes} | All {len(edges)}/10 CFG edges covered across 4 independent paths."
    )


# ---------------------------------------------------------------------------
# 3. Unit 3: Black-Box BVA/ECP & Architectural Complexity Metrics
# ---------------------------------------------------------------------------

def generate_bva_cases(bounds: list[tuple[int, int]], robust: bool = False) -> list[tuple[int, ...]]:
    nominals = tuple((lo + hi) // 2 for lo, hi in bounds)
    cases: set[tuple[int, ...]] = {nominals}
    for idx, (lo, hi) in enumerate(bounds):
        vals = [lo, lo + 1, hi - 1, hi]
        if robust:
            vals.extend([lo - 1, hi + 1])
        for v in vals:
            case = list(nominals)
            case[idx] = v
            cases.add(tuple(case))
    return sorted(cases)


def verify_black_box_and_arch_complexity() -> None:
    bounds = [(1, 100), (18, 65)]
    n = len(bounds)
    std_bva = generate_bva_cases(bounds, robust=False)
    rob_bva = generate_bva_cases(bounds, robust=True)

    assert len(std_bva) == 4 * n + 1 == 9
    assert len(rob_bva) == 6 * n + 1 == 13

    worst_case_vals = [[lo, lo + 1, (lo + hi) // 2, hi - 1, hi] for lo, hi in bounds]
    rob_worst_vals = [[lo - 1, lo, lo + 1, (lo + hi) // 2, hi - 1, hi, hi + 1] for lo, hi in bounds]
    assert len(list(product(*worst_case_vals))) == 5 ** n == 25
    assert len(list(product(*rob_worst_vals))) == 7 ** n == 49

    # Henry-Kafura & Card-Glass on ProcessOrder
    length_loc = 60
    fan_in, fan_out, v_io = 2, 4, 8
    c_hk = length_loc * (fan_in * fan_out) ** 2
    s_cg = fan_out ** 2
    d_cg = v_io / (fan_out + 1)
    c_cg = s_cg + d_cg

    assert c_hk == 3840
    assert s_cg == 16
    assert math.isclose(d_cg, 1.6)
    assert math.isclose(c_cg, 17.6)

    print(
        f"[Unit 3 - Black-Box & Arch] BVA={len(std_bva)}, RobustBVA={len(rob_bva)}, "
        f"WorstCase=25, RobWC=49 | C_HK={c_hk}, CardGlass(S={s_cg}, D={d_cg:.1f}, C={c_cg:.1f})"
    )


# ---------------------------------------------------------------------------
# 4. Unit 4: Defect Amplification & Removal Model
# ---------------------------------------------------------------------------

def simulate_defect_amplification(
    review_efficiencies: tuple[float, float, float],
    test_efficiency: float = 0.75,
) -> dict[str, float]:
    eta_prelim, eta_detail, eta_code = review_efficiencies
    costs = {"prelim": 200, "detail": 400, "code": 600, "test": 1500, "field": 8000}

    # Phase 1: Preliminary Design (10 new)
    prelim_total = 10
    prelim_removed = round(prelim_total * eta_prelim)
    prelim_pass = prelim_total - prelim_removed

    # Phase 2: Detailed Design (k=2, 12 new)
    detail_total = prelim_pass * 2 + 12
    detail_removed = round(detail_total * eta_detail)
    detail_pass = detail_total - detail_removed

    # Phase 3: Coding (k=2, 20 new)
    code_total = detail_pass * 2 + 20
    code_removed = round(code_total * eta_code)
    code_pass = code_total - code_removed

    # Phase 4: Testing
    test_removed = round(code_pass * test_efficiency)
    escaped_field = code_pass - test_removed

    pre_release_caught = prelim_removed + detail_removed + code_removed + test_removed
    dre = pre_release_caught / (pre_release_caught + escaped_field)
    total_cost = (
        prelim_removed * costs["prelim"]
        + detail_removed * costs["detail"]
        + code_removed * costs["code"]
        + test_removed * costs["test"]
        + escaped_field * costs["field"]
    )
    return {
        "prelim_pass": prelim_pass,
        "detail_pass": detail_pass,
        "code_pass": code_pass,
        "test_removed": test_removed,
        "escaped": escaped_field,
        "pre_release": pre_release_caught,
        "dre": dre,
        "cost": total_cost,
    }


def verify_defect_amplification() -> None:
    case_a = simulate_defect_amplification((0.0, 0.0, 0.0))
    case_b = simulate_defect_amplification((0.60, 0.50, 0.50))

    assert (case_a["prelim_pass"], case_a["detail_pass"], case_a["code_pass"]) == (10, 32, 84)
    assert (case_a["test_removed"], case_a["escaped"], case_a["cost"]) == (63, 21, 262_500)
    assert math.isclose(case_a["dre"], 0.75)

    assert (case_b["prelim_pass"], case_b["detail_pass"], case_b["code_pass"]) == (4, 10, 20)
    assert (case_b["test_removed"], case_b["escaped"], case_b["cost"]) == (15, 5, 79_700)
    assert math.isclose(case_b["dre"], 51.0 / 56.0, rel_tol=1e-9)

    savings = case_a["cost"] - case_b["cost"]
    assert savings == 182_800
    print(
        f"[Unit 4 - Defect Amp] Case A (No FTR): DRE={case_a['dre']*100:.2f}%, "
        f"Escaped={case_a['escaped']}, Cost=${case_a['cost']:,.0f} | "
        f"Case B (With FTRs): DRE={case_b['dre']*100:.2f}%, "
        f"Escaped={case_b['escaped']}, Cost=${case_b['cost']:,.0f} | Savings=${savings:,.0f}"
    )


# ---------------------------------------------------------------------------
# 5. Unit 4: SSQA (Pareto & Defect Index) & Reliability / Availability
# ---------------------------------------------------------------------------

def verify_ssqa_and_reliability() -> None:
    defects_by_cause = {"IES": 44, "MCC": 36, "EL": 9, "VPL": 5, "ED": 4, "PLT": 2}
    total_defects = sum(defects_by_cause.values())
    assert total_defects == 100
    top_two_share = (defects_by_cause["IES"] + defects_by_cause["MCC"]) / total_defects
    assert math.isclose(top_two_share, 0.80)

    # Defect Index: w_s=10, w_m=3, w_t=1 over PS=20 KLOC
    di = (10 * 8 + 3 * 32 + 1 * 60) / 20.0
    assert math.isclose(di, 11.80)

    # Availability (720h window, 3 failures: 40, 50, 90 min repairs)
    total_hours = 720.0
    repairs_hours = (40 + 50 + 90) / 60.0
    uptime_hours = total_hours - repairs_hours
    failures = 3
    mttf = uptime_hours / failures
    mttr = repairs_hours / failures
    mtbf = mttf + mttr
    availability = (mttf / mtbf) * 100.0

    assert math.isclose(mttf, 239.0)
    assert math.isclose(mttr, 1.0)
    assert math.isclose(mtbf, 240.0)
    assert math.isclose(availability, (239.0 / 240.0) * 100.0, rel_tol=1e-9)

    # Five Nines (99.999%) over 365-day year
    five_nines_downtime_min = 365 * 24 * 60 * (1.0 - 0.99999)
    assert math.isclose(five_nines_downtime_min, 5.256, rel_tol=1e-9)

    # Musa Basic Execution Time model: lambda_0=10, nu_0=100, tau=20
    lambda_0, nu_0, tau = 10.0, 100.0, 20.0
    lambda_tau = lambda_0 * math.exp(-(lambda_0 / nu_0) * tau)
    mu_tau = nu_0 * (1.0 - math.exp(-(lambda_0 / nu_0) * tau))
    assert math.isclose(lambda_tau, 10.0 * math.exp(-2.0), rel_tol=1e-9)
    assert math.isclose(mu_tau, 100.0 * (1.0 - math.exp(-2.0)), rel_tol=1e-9)

    print(
        f"[Unit 4 - SSQA & Rel] ParetoTop2={top_two_share*100:.0f}% | DI={di:.2f} | "
        f"MTTF={mttf:.0f}h, MTTR={mttr:.0f}h, A={availability:.4f}% | "
        f"5-Nines={five_nines_downtime_min:.3f}m/yr | "
        f"Musa(t=20): lambda={lambda_tau:.4f}/hr, mu={mu_tau:.2f}"
    )


def main() -> None:
    verify_dfd_balancing()
    verify_basis_path_testing()
    verify_black_box_and_arch_complexity()
    verify_defect_amplification()
    verify_ssqa_and_reliability()
    print("ALL SE UNIT 2-4 CHECKS PASSED.")


if __name__ == "__main__":
    main()
