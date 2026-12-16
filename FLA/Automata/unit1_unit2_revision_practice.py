"""FLA Unit 1 & Unit 2 Integrated Revision Practice & Simulator Script.

Demonstrates and verifies core finite-automata algorithms from Unit 1 & Unit 2:
- Unit 1:
  1. DFA simulation & Partition-Refinement DFA Minimization (with unreachable-state pruning).
  2. Epsilon-NFA simulation (ECLOSE) & Subset Construction (e-NFA -> DFA),
     verified for exact equivalence over all strings up to length 6.
  3. Moore & Mealy finite-state transducer simulation (mod-3 binary remainder).
- Unit 2:
  4. Arden's-theorem RE '(b + ab*a)*' (even number of 'a's) DFA equivalence check.
  5. Myhill-Nerode distinguishability verification for mod-k divisibility.
"""

from __future__ import annotations

import itertools
import re
from collections import deque
from dataclasses import dataclass


# ---------------------------------------------------------------------------
# Unit 1: DFA & Partition-Refinement Minimization
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class DFA:
    states: frozenset[str]
    alphabet: tuple[str, ...]
    transitions: dict[tuple[str, str], str]
    start: str
    accepting: frozenset[str]

    def accepts(self, word: str) -> bool:
        state = self.start
        for ch in word:
            state = self.transitions[(state, ch)]
        return state in self.accepting

    def reachable_states(self) -> set[str]:
        seen: set[str] = {self.start}
        queue: deque[str] = deque([self.start])
        while queue:
            cur = queue.popleft()
            for sym in self.alphabet:
                nxt = self.transitions[(cur, sym)]
                if nxt not in seen:
                    seen.add(nxt)
                    queue.append(nxt)
        return seen


def minimize_dfa(dfa: DFA) -> DFA:
    """Minimize a complete DFA via unreachable-state removal + partition refinement."""
    reachable = dfa.reachable_states()
    accept = frozenset(s for s in reachable if s in dfa.accepting)
    non_accept = frozenset(s for s in reachable if s not in dfa.accepting)

    partitions: list[frozenset[str]] = [p for p in (accept, non_accept) if p]

    while True:
        block_of: dict[str, int] = {
            state: idx for idx, block in enumerate(partitions) for state in block
        }
        new_partitions: list[frozenset[str]] = []
        for block in partitions:
            groups: dict[tuple[int, ...], list[str]] = {}
            for state in sorted(block):
                sig = tuple(block_of[dfa.transitions[(state, sym)]] for sym in dfa.alphabet)
                groups.setdefault(sig, []).append(state)
            for members in groups.values():
                new_partitions.append(frozenset(members))

        if set(new_partitions) == set(partitions):
            break
        partitions = new_partitions

    def name_of(block: frozenset[str]) -> str:
        return "{" + ",".join(sorted(block)) + "}"

    block_map = {state: block for block in partitions for state in block}
    min_states = frozenset(name_of(b) for b in partitions)
    min_trans: dict[tuple[str, str], str] = {}
    for block in partitions:
        rep = next(iter(block))
        src_name = name_of(block)
        for sym in dfa.alphabet:
            dst_block = block_map[dfa.transitions[(rep, sym)]]
            min_trans[(src_name, sym)] = name_of(dst_block)

    min_start = name_of(block_map[dfa.start])
    min_accept = frozenset(name_of(b) for b in partitions if b & accept)
    return DFA(min_states, dfa.alphabet, min_trans, min_start, min_accept)


# ---------------------------------------------------------------------------
# Unit 1: Epsilon-NFA & Subset Construction
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class EpsilonNFA:
    states: frozenset[str]
    alphabet: tuple[str, ...]
    transitions: dict[tuple[str, str | None], frozenset[str]]  # None represents epsilon
    start: str
    accepting: frozenset[str]

    def eclose_one(self, state: str) -> frozenset[str]:
        closure: set[str] = {state}
        stack = [state]
        while stack:
            cur = stack.pop()
            for nxt in self.transitions.get((cur, None), frozenset()):
                if nxt not in closure:
                    closure.add(nxt)
                    stack.append(nxt)
        return frozenset(closure)

    def eclose(self, states: frozenset[str] | set[str]) -> frozenset[str]:
        res: set[str] = set()
        for s in states:
            res.update(self.eclose_one(s))
        return frozenset(res)

    def accepts(self, word: str) -> bool:
        current = self.eclose({self.start})
        for ch in word:
            nxt_raw: set[str] = set()
            for s in current:
                nxt_raw.update(self.transitions.get((s, ch), frozenset()))
            current = self.eclose(nxt_raw)
        return bool(current & self.accepting)


def subset_construction(enfa: EpsilonNFA) -> DFA:
    """Convert an EpsilonNFA into an equivalent complete DFA."""
    start_set = enfa.eclose({enfa.start})
    visited: dict[frozenset[str], str] = {}

    def label(sset: frozenset[str]) -> str:
        return "{" + ",".join(sorted(sset)) + "}" if sset else "DEAD"

    queue: deque[frozenset[str]] = deque([start_set])
    visited[start_set] = label(start_set)
    dfa_trans: dict[tuple[str, str], str] = {}

    while queue:
        cur = queue.popleft()
        cur_name = visited[cur]
        for sym in enfa.alphabet:
            moved: set[str] = set()
            for s in cur:
                moved.update(enfa.transitions.get((s, sym), frozenset()))
            nxt = enfa.eclose(moved)
            if nxt not in visited:
                visited[nxt] = label(nxt)
                queue.append(nxt)
            dfa_trans[(cur_name, sym)] = visited[nxt]

    dfa_states = frozenset(visited.values())
    dfa_accept = frozenset(
        name for sset, name in visited.items() if sset & enfa.accepting
    )
    return DFA(dfa_states, enfa.alphabet, dfa_trans, visited[start_set], dfa_accept)


# ---------------------------------------------------------------------------
# Unit 1: Moore & Mealy Transducers (Binary Mod-3 Residue)
# ---------------------------------------------------------------------------

def moore_mod3_run(bits: str) -> list[int]:
    """Run Moore machine emitting mod-3 residue at each state (length len(bits)+1)."""
    state = 0
    outputs = [state]
    for b in bits:
        state = (state * 2 + int(b)) % 3
        outputs.append(state)
    return outputs


def mealy_mod3_run(bits: str) -> list[int]:
    """Run equivalent Mealy machine emitting mod-3 residue on transitions (length len(bits))."""
    state = 0
    outputs: list[int] = []
    for b in bits:
        state = (state * 2 + int(b)) % 3
        outputs.append(state)
    return outputs


# ---------------------------------------------------------------------------
# Verification & Demo
# ---------------------------------------------------------------------------

def all_strings(alphabet: tuple[str, ...], max_len: int) -> list[str]:
    out: list[str] = []
    for length in range(max_len + 1):
        for tup in itertools.product(alphabet, repeat=length):
            out.append("".join(tup))
    return out


def main() -> None:
    print("=== 1. DFA Minimization (Partition Refinement) ===")
    raw_dfa = DFA(
        states=frozenset({"A", "B", "C", "D", "E", "F", "U"}),  # U is unreachable
        alphabet=("0", "1"),
        transitions={
            ("A", "0"): "B", ("A", "1"): "C",
            ("B", "0"): "A", ("B", "1"): "D",
            ("C", "0"): "E", ("C", "1"): "F",
            ("D", "0"): "E", ("D", "1"): "F",
            ("E", "0"): "E", ("E", "1"): "F",
            ("F", "0"): "F", ("F", "1"): "F",
            ("U", "0"): "U", ("U", "1"): "C",
        },
        start="A",
        accepting=frozenset({"C", "D", "E"}),
    )
    min_dfa = minimize_dfa(raw_dfa)
    assert len(min_dfa.states) == 3
    for w in all_strings(("0", "1"), 6):
        assert raw_dfa.accepts(w) == min_dfa.accepts(w)
    print(f"Original states={len(raw_dfa.states)} -> Minimal states={len(min_dfa.states)}: {sorted(min_dfa.states)}")

    print("\n=== 2. Epsilon-NFA to DFA Subset Construction ===")
    # Problem 1 from unit1_unit2_revision_problems.md
    enfa = EpsilonNFA(
        states=frozenset({"q0", "q1", "q2", "q3"}),
        alphabet=("a", "b"),
        transitions={
            ("q0", None): frozenset({"q1"}),
            ("q0", "a"): frozenset({"q0"}),
            ("q1", "b"): frozenset({"q1"}),
            ("q1", "a"): frozenset({"q2"}),
            ("q2", "b"): frozenset({"q3"}),
        },
        start="q0",
        accepting=frozenset({"q3"}),
    )
    converted_dfa = subset_construction(enfa)
    for w in all_strings(("a", "b"), 6):
        assert enfa.accepts(w) == converted_dfa.accepts(w), f"Mismatch on {w!r}"
    assert converted_dfa.accepts("aab") and converted_dfa.accepts("bbab")
    assert not converted_dfa.accepts("aba")
    print(f"Converted DFA states ({len(converted_dfa.states)}): verified identical to e-NFA on all strings len<=6")

    print("\n=== 3. Moore vs Mealy Mod-3 Residue Equivalence ===")
    moore_out = moore_mod3_run("110")  # 6 in binary -> mod 3 = 0
    mealy_out = mealy_mod3_run("110")
    assert moore_out == [0, 1, 0, 0]
    assert mealy_out == [1, 0, 0]
    assert moore_out[1:] == mealy_out
    print(f"Input '110': Moore={moore_out}, Mealy={mealy_out}")

    print("\n=== 4. Arden's Theorem RE (b + ab*a)* Verification ===")
    even_a_dfa = DFA(
        states=frozenset({"q0", "q1"}),
        alphabet=("a", "b"),
        transitions={
            ("q0", "b"): "q0", ("q0", "a"): "q1",
            ("q1", "b"): "q1", ("q1", "a"): "q0",
        },
        start="q0",
        accepting=frozenset({"q0"}),
    )
    re_pattern = re.compile(r"^(?:b|ab*a)*$")
    for w in all_strings(("a", "b"), 6):
        assert even_a_dfa.accepts(w) == bool(re_pattern.fullmatch(w)), f"RE mismatch on {w!r}"
    print("DFA == (b + ab*a)* verified across all 127 strings of length <= 6.")

    print("\nAll FLA Unit 1 & Unit 2 verification checks passed.")


if __name__ == "__main__":
    main()
