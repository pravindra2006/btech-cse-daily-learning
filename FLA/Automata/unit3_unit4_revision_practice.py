"""FLA Unit 3 & Unit 4 Integrated Revision Practice & Simulator Script.

Demonstrates and verifies core concepts from both units:
- Unit 3:
  1. Ambiguous arithmetic grammar (2 distinct parse trees for 'a + a * a')
     vs disambiguated precedence grammar (1 unique parse tree).
  2. CYK O(n^3) membership algorithm for Chomsky Normal Form (CNF) CFGs.
  3. Deterministic PDA (DPDA) for {a^n b^n | n >= 1} and {a^n b^(2n) | n >= 1}.
  4. Non-deterministic PDA (NPDA) for even-length palindromes {w w^R}.
- Unit 4:
  5. Turing Machine (TM) simulator accepting {a^n b^n c^n | n >= 1}
     (classic non-CFL, Context-Sensitive / Decidable language).
  6. Turing Machine transducer performing binary increment (+1).
  7. Post Correspondence Problem (PCP) solution verifier & bounded BFS solver.
"""

from __future__ import annotations

from collections import deque
from dataclasses import dataclass


# ---------------------------------------------------------------------------
# Unit 3: CFG Ambiguity & CYK Membership Algorithm
# ---------------------------------------------------------------------------

def count_expr_parse_trees(tokens: list[str], ambiguous: bool) -> int:
    """Count parse trees using recursive-descent / memoized CYK-like split."""
    n = len(tokens)
    if ambiguous:
        # E -> E + E | E * E | a
        memo: dict[tuple[int, int], int] = {}

        def ways(l: int, r: int) -> int:
            if (l, r) in memo:
                return memo[(l, r)]
            if l == r:
                res = 1 if tokens[l] == "a" else 0
            else:
                res = 0
                for k in range(l + 1, r):
                    if tokens[k] in {"+", "*"}:
                        res += ways(l, k - 1) * ways(k + 1, r)
            memo[(l, r)] = res
            return res

        return ways(0, n - 1)

    # Disambiguated left-associative precedence grammar:
    # E -> E + T | T, T -> T * F | F, F -> a
    memo_u: dict[tuple[str, int, int], int] = {}

    def ways_u(sym: str, l: int, r: int) -> int:
        if (sym, l, r) in memo_u:
            return memo_u[(sym, l, r)]
        res = 0
        if sym == "F":
            res = 1 if (l == r and tokens[l] == "a") else 0
        elif sym == "T":
            res = ways_u("F", l, r)
            for k in range(l + 1, r):
                if tokens[k] == "*":
                    res += ways_u("T", l, k - 1) * ways_u("F", k + 1, r)
        elif sym == "E":
            res = ways_u("T", l, r)
            for k in range(l + 1, r):
                if tokens[k] == "+":
                    res += ways_u("E", l, k - 1) * ways_u("T", k + 1, r)
        memo_u[(sym, l, r)] = res
        return res

    return ways_u("E", 0, n - 1)


def cyk_accepts(
    word: str,
    start_symbol: str,
    unit_terminals: dict[str, set[str]],
    binary_rules: dict[str, set[tuple[str, str]]],
) -> bool:
    """Run O(n^3) CYK dynamic programming membership test for a CNF grammar."""
    n = len(word)
    if n == 0:
        return False

    table: list[list[set[str]]] = [[set() for _ in range(n)] for _ in range(n)]
    for i, ch in enumerate(word):
        for var, terms in unit_terminals.items():
            if ch in terms:
                table[i][i].add(var)

    for length in range(2, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            for k in range(i, j):
                left_vars = table[i][k]
                right_vars = table[k + 1][j]
                if not left_vars or not right_vars:
                    continue
                for var, pairs in binary_rules.items():
                    for b, c in pairs:
                        if b in left_vars and c in right_vars:
                            table[i][j].add(var)
                            break

    return start_symbol in table[0][n - 1]


# ---------------------------------------------------------------------------
# Unit 3: Pushdown Automata (DPDA & NPDA)
# ---------------------------------------------------------------------------

def dpda_an_b2n(word: str) -> bool:
    """Deterministic PDA accepting L = {a^n b^(2n) | n >= 1}."""
    state = "q0"
    stack = ["Z0"]

    for ch in word:
        top = stack[-1]
        if state == "q0" and ch == "a" and top in {"Z0", "a"}:
            stack.append("a")
        elif state == "q0" and ch == "b" and top == "a":
            state = "q1"
        elif state == "q1" and ch == "b" and top == "a":
            stack.pop()
            state = "q2"
        elif state == "q2" and ch == "b" and top == "a":
            state = "q1"
        else:
            return False

    return state == "q2" and stack == ["Z0"]


def npda_even_palindrome(word: str) -> bool:
    """Non-deterministic PDA recognizing L = {w w^R | w in {a, b}*}."""
    # BFS over instantaneous configurations (state, index, stack_tuple)
    start = ("q_push", 0, ("Z0",))
    visited = {start}
    queue = deque([start])

    while queue:
        state, idx, stack = queue.popleft()
        if state == "q_pop" and idx == len(word) and stack == ("Z0",):
            return True

        top = stack[-1]
        if state == "q_push":
            # Non-deterministic epsilon guess: switch to matching second half
            nxt = ("q_pop", idx, stack)
            if nxt not in visited:
                visited.add(nxt)
                queue.append(nxt)
            if idx < len(word) and word[idx] in {"a", "b"}:
                pushed = ("q_push", idx + 1, stack + (word[idx],))
                if pushed not in visited:
                    visited.add(pushed)
                    queue.append(pushed)
        elif state == "q_pop" and idx < len(word):
            if word[idx] == top:
                popped = ("q_pop", idx + 1, stack[:-1])
                if popped not in visited:
                    visited.add(popped)
                    queue.append(popped)

    return False


# ---------------------------------------------------------------------------
# Unit 4: Turing Machine Simulator & PCP Solver
# ---------------------------------------------------------------------------

@dataclass
class TuringMachine:
    """Single-tape deterministic Turing Machine simulator."""

    transitions: dict[tuple[str, str], tuple[str, str, str]]
    start_state: str
    accept_states: set[str]
    reject_states: set[str]
    blank: str = "_"

    def run(self, tape_input: str, max_steps: int = 5000) -> tuple[bool, str, int]:
        """Run TM on tape_input; return (accepted, final_tape, steps)."""
        tape: dict[int, str] = {i: ch for i, ch in enumerate(tape_input)}
        head = 0
        state = self.start_state

        for step in range(max_steps):
            if state in self.accept_states:
                return True, self._render(tape), step
            if state in self.reject_states:
                return False, self._render(tape), step

            symbol = tape.get(head, self.blank)
            action = self.transitions.get((state, symbol))
            if action is None:
                return False, self._render(tape), step

            next_state, write_sym, move = action
            tape[head] = write_sym
            if move == "R":
                head += 1
            elif move == "L":
                head -= 1
            elif move != "S":
                raise ValueError(f"Invalid head move: {move}")
            state = next_state

        raise TimeoutError(f"TM exceeded {max_steps} steps (possible non-halting loop)")

    def _render(self, tape: dict[int, str]) -> str:
        if not tape:
            return ""
        min_i, max_i = min(tape), max(tape)
        raw = "".join(tape.get(i, self.blank) for i in range(min_i, max_i + 1))
        return raw.strip(self.blank)


def build_anbncn_tm() -> TuringMachine:
    """Build deterministic TM deciding L = {a^n b^n c^n | n >= 1}."""
    t = {
        ("q0", "a"): ("q1", "X", "R"),
        ("q0", "Y"): ("q4", "Y", "R"),
        ("q1", "a"): ("q1", "a", "R"),
        ("q1", "Y"): ("q1", "Y", "R"),
        ("q1", "b"): ("q2", "Y", "R"),
        ("q2", "b"): ("q2", "b", "R"),
        ("q2", "Z"): ("q2", "Z", "R"),
        ("q2", "c"): ("q3", "Z", "L"),
        ("q3", "Z"): ("q3", "Z", "L"),
        ("q3", "b"): ("q3", "b", "L"),
        ("q3", "Y"): ("q3", "Y", "L"),
        ("q3", "a"): ("q3", "a", "L"),
        ("q3", "X"): ("q0", "X", "R"),
        ("q4", "Y"): ("q4", "Y", "R"),
        ("q4", "Z"): ("q4", "Z", "R"),
        ("q4", "_"): ("q_acc", "_", "S"),
    }
    return TuringMachine(transitions=t, start_state="q0", accept_states={"q_acc"}, reject_states={"q_rej"})


def build_binary_increment_tm() -> TuringMachine:
    """Build TM transducer that increments a non-negative binary integer by 1."""
    t = {
        ("scan_right", "0"): ("scan_right", "0", "R"),
        ("scan_right", "1"): ("scan_right", "1", "R"),
        ("scan_right", "_"): ("add_one", "_", "L"),
        ("add_one", "1"): ("add_one", "0", "L"),
        ("add_one", "0"): ("done", "1", "S"),
        ("add_one", "_"): ("done", "1", "S"),
    }
    return TuringMachine(transitions=t, start_state="scan_right", accept_states={"done"}, reject_states=set())


def verify_pcp_solution(top: list[str], bottom: list[str], indices_1based: list[int]) -> tuple[bool, str]:
    """Verify whether 1-based index sequence yields equal top/bottom concatenations."""
    if not indices_1based:
        return False, ""
    t_str = "".join(top[i - 1] for i in indices_1based)
    b_str = "".join(bottom[i - 1] for i in indices_1based)
    return t_str == b_str, t_str


def solve_pcp_bfs(top: list[str], bottom: list[str], max_len: int = 6) -> list[int] | None:
    """Bounded BFS for a shortest PCP match sequence up to length max_len."""
    queue: deque[tuple[str, str, list[int]]] = deque()
    for i, (t, b) in enumerate(zip(top, bottom), start=1):
        if t.startswith(b) or b.startswith(t):
            queue.append((t, b, [i]))

    while queue:
        t_acc, b_acc, seq = queue.popleft()
        if t_acc == b_acc:
            return seq
        if len(seq) >= max_len:
            continue
        for i, (t, b) in enumerate(zip(top, bottom), start=1):
            nt, nb = t_acc + t, b_acc + b
            if nt.startswith(nb) or nb.startswith(nt):
                queue.append((nt, nb, seq + [i]))
    return None


# ---------------------------------------------------------------------------
# Integrated Verification Checks
# ---------------------------------------------------------------------------

def run_all_checks() -> None:
    """Execute and verify all Unit 3 & Unit 4 practice demonstrations."""
    # 1. Ambiguity vs Disambiguation
    expr = ["a", "+", "a", "*", "a"]
    ambig_trees = count_expr_parse_trees(expr, ambiguous=True)
    unambig_trees = count_expr_parse_trees(expr, ambiguous=False)
    assert ambig_trees == 2 and unambig_trees == 1
    print(f"[Unit 3 - CFG Ambiguity] 'a + a * a': ambiguous={ambig_trees} trees, precedence grammar={unambig_trees} tree")

    # 2. CYK Membership on CNF grammar for balanced parentheses + 'a^n b^n'
    # CNF for S -> a b | a X (X -> S b) generating {a^n b^n | n >= 1}
    unit_t = {"A": {"a"}, "B": {"b"}}
    bin_r = {"S": {("A", "B"), ("A", "X")}, "X": {("S", "B")}}
    assert cyk_accepts("aaabbb", "S", unit_t, bin_r) is True
    assert cyk_accepts("aabbb", "S", unit_t, bin_r) is False
    print("[Unit 3 - CYK CNF] 'aaabbb' accepted=True, 'aabbb' accepted=False")

    # 3. DPDA for {a^n b^(2n) | n >= 1}
    assert dpda_an_b2n("aabbbb") is True
    assert dpda_an_b2n("ab") is False
    assert dpda_an_b2n("aaabbbbbb") is True
    assert dpda_an_b2n("") is False
    print("[Unit 3 - DPDA] L={a^n b^(2n)}: 'aabbbb'->True, 'aaabbbbbb'->True, 'ab'->False")

    # 4. NPDA for even-length palindromes {w w^R}
    assert npda_even_palindrome("abba") is True
    assert npda_even_palindrome("baab") is True
    assert npda_even_palindrome("") is True
    assert npda_even_palindrome("abab") is False
    print("[Unit 3 - NPDA] L={w w^R}: 'abba'->True, 'baab'->True, 'abab'->False")

    # 5. TM for {a^n b^n c^n | n >= 1}
    tm_abc = build_anbncn_tm()
    for good in ("abc", "aabbcc", "aaabbbccc"):
        ok, _, _ = tm_abc.run(good)
        assert ok is True
    for bad in ("", "ab", "aabbc", "aabbccc", "abcabc"):
        ok, _, _ = tm_abc.run(bad)
        assert ok is False
    print("[Unit 4 - TM Decider] L={a^n b^n c^n}: 'aabbcc'->Accept, 'aabbccc'->Reject")

    # 6. TM Transducer (Binary Increment)
    tm_inc = build_binary_increment_tm()
    ok, out, _ = tm_inc.run("1011")
    assert ok and out == "1100"
    ok2, out2, _ = tm_inc.run("111")
    assert ok2 and out2 == "1000"
    print(f"[Unit 4 - TM Transducer] Binary +1: 1011->{out}, 111->{out2}")

    # 7. PCP Solver & Verification
    top_list = ["b", "babbb", "ba"]
    bot_list = ["bbb", "ba", "a"]
    sol = solve_pcp_bfs(top_list, bot_list, max_len=5)
    assert sol == [2, 1, 1, 3]
    matched, combined = verify_pcp_solution(top_list, bot_list, sol)
    assert matched and combined == "babbbbbba"
    print(f"[Unit 4 - PCP] Sequence={sol}, matched string='{combined}'")
    print("\nAll FLA Unit 3 & Unit 4 revision checks passed!")


if __name__ == "__main__":
    run_all_checks()
