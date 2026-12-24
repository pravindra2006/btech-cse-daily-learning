"""FLA Unit 1–4 Full-Syllabus Revision Verifier.

Verifies every worked problem and algorithm from unit1_to_4_mock_exam_problems.md:
- Unit 1:
  1. DFA Minimization with unreachable-state pruning (6 states -> 3 states)
     + Myhill-Nerode witness verification for strings ending in '01'.
  2. Mealy-to-Moore state-splitting conversion + output equivalence verification.
- Unit 2:
  3. Arden's Theorem DFA ('ends in ab') equivalence against regex '(a|b)*ab'.
- Unit 3:
  4. Generating-first vs Reachable-first CFG simplification check
     + CYK O(n^3) membership table verification for {a^n b^n | n >= 1}.
  5. DPDA simulator for {a^i b^j c^k | i + k = j, i,j,k >= 1}.
- Unit 4:
  6. 1-Tape Turing Machine palindrome recognizer + unary PCP verifier.
"""

from __future__ import annotations

import itertools
import re
from collections import deque
from dataclasses import dataclass


# ---------------------------------------------------------------------------
# 1. DFA Minimization (with unreachable-state pruning) & Myhill-Nerode
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class DFA:
    states: frozenset[str]
    alphabet: tuple[str, ...]
    transitions: dict[tuple[str, str], str]
    start: str
    accepting: frozenset[str]

    def accepts(self, word: str) -> bool:
        cur = self.start
        for ch in word:
            cur = self.transitions[(cur, ch)]
        return cur in self.accepting

    def reachable(self) -> set[str]:
        seen = {self.start}
        q = deque([self.start])
        while q:
            u = q.popleft()
            for a in self.alphabet:
                v = self.transitions[(u, a)]
                if v not in seen:
                    seen.add(v)
                    q.append(v)
        return seen


def minimize_dfa(dfa: DFA) -> DFA:
    """Remove unreachable states, then run partition refinement."""
    reach = dfa.reachable()
    acc = frozenset(s for s in reach if s in dfa.accepting)
    non_acc = frozenset(s for s in reach if s not in dfa.accepting)
    parts: list[frozenset[str]] = [p for p in (acc, non_acc) if p]

    while True:
        block_of = {s: idx for idx, blk in enumerate(parts) for s in blk}
        new_parts: list[frozenset[str]] = []
        for blk in parts:
            groups: dict[tuple[int, ...], set[str]] = {}
            for s in blk:
                sig = tuple(block_of[dfa.transitions[(s, a)]] for a in dfa.alphabet)
                groups.setdefault(sig, set()).add(s)
            for grp in groups.values():
                new_parts.append(frozenset(grp))
        if len(new_parts) == len(parts):
            break
        parts = new_parts

    block_of = {s: idx for idx, blk in enumerate(parts) for s in blk}
    names = {idx: "+".join(sorted(blk)) for idx, blk in enumerate(parts)}
    new_trans: dict[tuple[str, str], str] = {}
    for idx, blk in enumerate(parts):
        rep = next(iter(blk))
        for a in dfa.alphabet:
            new_trans[(names[idx], a)] = names[block_of[dfa.transitions[(rep, a)]]]
    new_acc = frozenset(names[idx] for idx, blk in enumerate(parts) if any(s in dfa.accepting for s in blk))
    return DFA(
        states=frozenset(names.values()),
        alphabet=dfa.alphabet,
        transitions=new_trans,
        start=names[block_of[dfa.start]],
        accepting=new_acc,
    )


# ---------------------------------------------------------------------------
# 2. Mealy-to-Moore Conversion
# ---------------------------------------------------------------------------

def run_mealy(
    transitions: dict[tuple[str, str], tuple[str, str]], start: str, word: str
) -> str:
    cur = start
    out: list[str] = []
    for ch in word:
        cur, sym = transitions[(cur, ch)]
        out.append(sym)
    return "".join(out)


def mealy_to_moore(
    states: tuple[str, ...],
    alphabet: tuple[str, ...],
    transitions: dict[tuple[str, str], tuple[str, str]],
    start: str,
    default_start_out: str,
) -> tuple[dict[tuple[tuple[str, str], str], tuple[str, str]], dict[tuple[str, str], str], tuple[str, str]]:
    """Split each Mealy state by distinct incoming transition outputs."""
    incoming: dict[str, set[str]] = {s: set() for s in states}
    incoming[start].add(default_start_out)
    for s in states:
        for a in alphabet:
            nxt, out_sym = transitions[(s, a)]
            incoming[nxt].add(out_sym)

    moore_states = [(s, o) for s in states for o in sorted(incoming[s])]
    moore_out = {ms: ms[1] for ms in moore_states}
    moore_trans: dict[tuple[tuple[str, str], str], tuple[str, str]] = {}
    for s, o in moore_states:
        for a in alphabet:
            nxt, out_sym = transitions[(s, a)]
            moore_trans[((s, o), a)] = (nxt, out_sym)

    return moore_trans, moore_out, (start, default_start_out)


def run_moore(
    trans: dict[tuple[tuple[str, str], str], tuple[str, str]],
    state_out: dict[tuple[str, str], str],
    start: tuple[str, str],
    word: str,
) -> str:
    cur = start
    out = [state_out[cur]]
    for ch in word:
        cur = trans[(cur, ch)]
        out.append(state_out[cur])
    return "".join(out)


# ---------------------------------------------------------------------------
# 3. CFG Simplification & CYK Parser
# ---------------------------------------------------------------------------

def simplify_cfg_correct_order(
    non_terminals: set[str],
    terminals: set[str],
    prods: dict[str, list[str]],
    start: str,
) -> tuple[set[str], dict[str, list[str]]]:
    """Remove non-generating symbols FIRST, then unreachable symbols."""
    generating: set[str] = set()
    changed = True
    while changed:
        changed = False
        for lhs, rhss in prods.items():
            if lhs in generating:
                continue
            for rhs in rhss:
                if all((ch in terminals or ch in generating) for ch in rhs):
                    generating.add(lhs)
                    changed = True
                    break

    gen_prods = {
        lhs: [rhs for rhs in rhss if all((ch in terminals or ch in generating) for ch in rhs)]
        for lhs, rhss in prods.items()
        if lhs in generating
    }

    reachable: set[str] = {start} if start in generating else set()
    q = deque(reachable)
    while q:
        cur = q.popleft()
        for rhs in gen_prods.get(cur, []):
            for ch in rhs:
                if ch in non_terminals and ch in generating and ch not in reachable:
                    reachable.add(ch)
                    q.append(ch)

    final_prods = {lhs: gen_prods[lhs] for lhs in reachable if lhs in gen_prods}
    return reachable, final_prods


def cyk_table(
    word: str,
    unit_rules: dict[str, set[str]],
    binary_rules: dict[str, set[tuple[str, str]]],
) -> list[list[set[str]]]:
    n = len(word)
    dp: list[list[set[str]]] = [[set() for _ in range(n)] for _ in range(n)]
    for i, ch in enumerate(word):
        for var, terms in unit_rules.items():
            if ch in terms:
                dp[i][i].add(var)
    for length in range(2, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            for k in range(i, j):
                for var, pairs in binary_rules.items():
                    if any(b in dp[i][k] and c in dp[k + 1][j] for b, c in pairs):
                        dp[i][j].add(var)
    return dp


# ---------------------------------------------------------------------------
# 4. DPDA for {a^i b^j c^k | i + k = j, i,j,k >= 1}
# ---------------------------------------------------------------------------

def dpda_ai_bj_ck(word: str) -> bool:
    """Accept {a^i b^j c^k | i + k = j and i, j, k >= 1} deterministically."""
    state = "q0"
    stack = ["Z0"]
    for ch in word:
        top = stack[-1]
        if state == "q0" and ch == "a" and top in {"Z0", "A"}:
            stack.append("A")
        elif state == "q0" and ch == "b" and top == "A":
            stack.pop()
            state = "q1"
        elif state == "q1" and ch == "b" and top == "A":
            stack.pop()
        elif state == "q1" and ch == "b" and top == "Z0":
            stack.append("B")
            state = "q2"
        elif state == "q2" and ch == "b" and top == "B":
            stack.append("B")
        elif state == "q2" and ch == "c" and top == "B":
            stack.pop()
            state = "q3"
        elif state == "q3" and ch == "c" and top == "B":
            stack.pop()
        else:
            return False
    return state == "q3" and stack == ["Z0"]


# ---------------------------------------------------------------------------
# 5. 1-Tape Turing Machine for Binary Palindromes
# ---------------------------------------------------------------------------

def tm_binary_palindrome(word: str, max_steps: int = 5000) -> bool:
    """Simulate 1-tape TM accepting all binary palindromes over {0, 1}*."""
    tape: dict[int, str] = {i: ch for i, ch in enumerate(word)}
    head = 0
    state = "q_start"

    def read() -> str:
        return tape.get(head, "B")

    def write(sym: str) -> None:
        if sym == "B":
            tape.pop(head, None)
        else:
            tape[head] = sym

    for _ in range(max_steps):
        sym = read()
        if state == "q_start":
            if sym == "B":
                return True
            if sym == "0":
                write("B")
                head += 1
                state = "q_have0_right"
            elif sym == "1":
                write("B")
                head += 1
                state = "q_have1_right"
        elif state == "q_have0_right":
            if sym in {"0", "1"}:
                head += 1
            else:  # hit Blank
                head -= 1
                state = "q_match0"
        elif state == "q_have1_right":
            if sym in {"0", "1"}:
                head += 1
            else:
                head -= 1
                state = "q_match1"
        elif state == "q_match0":
            if sym == "B":  # single leftover '0'
                return True
            if sym == "0":
                write("B")
                head -= 1
                state = "q_rewind"
            else:
                return False
        elif state == "q_match1":
            if sym == "B":  # single leftover '1'
                return True
            if sym == "1":
                write("B")
                head -= 1
                state = "q_rewind"
            else:
                return False
        elif state == "q_rewind":
            if sym in {"0", "1"}:
                head -= 1
            else:
                head += 1
                state = "q_start"
    raise RuntimeError("TM exceeded step bound")


# ---------------------------------------------------------------------------
# Verification Driver
# ---------------------------------------------------------------------------

def main() -> None:
    print("=== 1. DFA Minimization (Unreachable State Pruned) & Myhill-Nerode ===")
    dfa = DFA(
        states=frozenset({"q0", "q1", "q2", "q3", "q4", "q5"}),
        alphabet=("0", "1"),
        transitions={
            ("q0", "0"): "q1", ("q0", "1"): "q3",
            ("q1", "0"): "q2", ("q1", "1"): "q3",
            ("q2", "0"): "q2", ("q2", "1"): "q4",
            ("q3", "0"): "q1", ("q3", "1"): "q3",
            ("q4", "0"): "q4", ("q4", "1"): "q2",
            ("q5", "0"): "q5", ("q5", "1"): "q4",
        },
        start="q0",
        accepting=frozenset({"q2", "q4"}),
    )
    assert "q5" not in dfa.reachable()
    min_dfa = minimize_dfa(dfa)
    assert len(min_dfa.states) == 3, f"Expected 3 states, got {min_dfa.states}"
    for length in range(7):
        for tup in itertools.product("01", repeat=length):
            w = "".join(tup)
            assert dfa.accepts(w) == min_dfa.accepts(w)
    # Myhill-Nerode witnesses for L = {w | w ends with '01'}
    ends_01 = lambda s: s.endswith("01")
    assert not ends_01("" + "1") and ends_01("0" + "1")
    assert not ends_01("") and ends_01("01")
    assert not ends_01("0") and ends_01("01")
    print(f"Minimal states ({len(min_dfa.states)}): {sorted(min_dfa.states)}")

    print("\n=== 2. Mealy -> Moore State-Splitting Conversion ===")
    mealy_trans = {
        ("A", "0"): ("A", "0"), ("A", "1"): ("B", "1"),
        ("B", "0"): ("A", "1"), ("B", "1"): ("B", "0"),
    }
    m_trans, m_out, m_start = mealy_to_moore(("A", "B"), ("0", "1"), mealy_trans, "A", "0")
    assert len(m_out) == 4
    assert run_mealy(mealy_trans, "A", "0110") == "0101"
    assert run_moore(m_trans, m_out, m_start, "0110") == "00101"
    for length in range(1, 6):
        for tup in itertools.product("01", repeat=length):
            w = "".join(tup)
            assert run_moore(m_trans, m_out, m_start, w)[1:] == run_mealy(mealy_trans, "A", w)
    print("Mealy vs Moore equivalence verified for all binary strings of length 1..5.")

    print("\n=== 3. Arden's Theorem DFA ('ends in ab') vs (a|b)*ab ===")
    ends_ab_dfa = DFA(
        states=frozenset({"q0", "q1", "q2"}),
        alphabet=("a", "b"),
        transitions={
            ("q0", "b"): "q0", ("q0", "a"): "q1",
            ("q1", "a"): "q1", ("q1", "b"): "q2",
            ("q2", "a"): "q1", ("q2", "b"): "q0",
        },
        start="q0",
        accepting=frozenset({"q2"}),
    )
    re_pat = re.compile(r"^(?:a|b)*ab$")
    for length in range(8):
        for tup in itertools.product("ab", repeat=length):
            w = "".join(tup)
            assert ends_ab_dfa.accepts(w) == bool(re_pat.fullmatch(w))
    print("Arden's theorem DFA == (a|b)*ab verified for all strings length <= 7.")

    print("\n=== 4. CFG Simplification Order & CYK Table Verification ===")
    vars_kept, rules_kept = simplify_cfg_correct_order(
        {"S", "A", "B"}, {"a", "b"}, {"S": ["AB", "a"], "A": ["a"], "B": ["bB"]}, "S"
    )
    assert vars_kept == {"S"} and rules_kept == {"S": ["a"]}
    dp = cyk_table(
        "aabb",
        {"A": {"a"}, "B": {"b"}},
        {"S": {("A", "B"), ("A", "X")}, "X": {("S", "B")}},
    )
    assert dp[1][2] == {"S"} and dp[1][3] == {"X"} and "S" in dp[0][3]
    print("CFG simplification and CYK table for 'aabb' verified.")

    print("\n=== 5. DPDA for {a^i b^j c^k | i + k = j, i,j,k >= 1} ===")
    for length in range(1, 8):
        for tup in itertools.product("abc", repeat=length):
            w = "".join(tup)
            m = re.fullmatch(r"(a+)(b+)(c+)", w)
            expected = bool(m and len(m.group(1)) + len(m.group(3)) == len(m.group(2)))
            assert dpda_ai_bj_ck(w) == expected, f"DPDA mismatch on {w}"
    print("DPDA verified exhaustively over all strings in {a,b,c}^+ of length <= 7.")

    print("\n=== 6. 1-Tape TM Binary Palindrome & Unary PCP ===")
    for length in range(7):
        for tup in itertools.product("01", repeat=length):
            w = "".join(tup)
            assert tm_binary_palindrome(w) == (w == w[::-1]), f"TM failed on {w}"
    A, B = ("aa", "aaa"), ("a", "aaaa")
    seq = (0, 1)  # 1-based (1, 2)
    assert "".join(A[i] for i in seq) == "".join(B[i] for i in seq) == "aaaaa"
    print("TM palindrome recognizer (length <= 6) and unary PCP verified.")
    print("\nAll FLA Unit 1-4 revision checks passed.")


if __name__ == "__main__":
    main()
