"""CN Unit 3 & Unit 4 Integrated Revision Practice & Verification Script.

Covers core calculations, protocol state machines, and network simulations:
- Unit 3:
  1. Dijkstra's Shortest Path Algorithm (LSR) on the worked Unit 3 graph.
  2. Distance Vector Routing (Bellman-Ford) convergence & Count-to-Infinity vs
     Split Horizon with Poison Reverse.
  3. Hierarchical Routing table reduction (Kamoun & Kleinrock formula).
  4. TCP 3-Way Handshake & 4-Way Termination state-machine simulation.
  5. Non-Persistent HTTP/1.0 vs Persistent HTTP/1.1 RTT calculation.
- Unit 4:
  6. Leaky Bucket vs Token Bucket traffic shaping & max burst duration check.
  7. TCP Congestion Control (Slow Start, AIMD, Timeout, 3-Duplicate-ACK Fast Recovery).
  8. Weighted Fair Queuing (WFQ) bandwidth share calculation.
  9. SONET STS-1 frame bit-rate & ATM 53-byte cell payload efficiency.
  10. Caesar Cipher & RSA Key Generation / Encryption / Decryption checks.
"""

from __future__ import annotations

import heapq
import math
from dataclasses import dataclass


# ---------------------------------------------------------------------------
# Unit 3: Routing, Transport & Application Layer
# ---------------------------------------------------------------------------

def dijkstra_shortest_paths(
    graph: dict[str, dict[str, int]], source: str
) -> tuple[dict[str, int | float], dict[str, str | None]]:
    """Compute shortest-path costs and parents from source using Dijkstra."""
    dist: dict[str, int | float] = {node: math.inf for node in graph}
    parent: dict[str, str | None] = {node: None for node in graph}
    dist[source] = 0
    heap: list[tuple[int | float, str]] = [(0, source)]

    while heap:
        cur_d, u = heapq.heappop(heap)
        if cur_d > dist[u]:
            continue
        for v, weight in graph[u].items():
            if weight < 0:
                raise ValueError("Dijkstra requires non-negative edge weights")
            cand = cur_d + weight
            if cand < dist[v]:
                dist[v] = cand
                parent[v] = u
                heapq.heappush(heap, (cand, v))
    return dist, parent


def reconstruct_path(parent: dict[str, str | None], target: str) -> list[str]:
    """Reconstruct path from source to target using parent pointers."""
    path: list[str] = []
    cur: str | None = target
    while cur is not None:
        path.append(cur)
        cur = parent[cur]
    return list(reversed(path))


def simulate_dvr_count_to_infinity(
    max_metric: int = 16, split_horizon_poison: bool = False, rounds: int = 6
) -> list[tuple[int, int]]:
    """Simulate A--B--C after link A-B breaks (dist_B[A], dist_C[A] per round).

    Initially B reaches A in 1 hop (via A), C reaches A in 2 hops (via B).
    Link A-B goes down, so B sets cost(B, A) = max_metric.
    """
    b_to_a, c_to_a = 1, 2
    b_next_hop = "A"
    c_next_hop = "B"
    history: list[tuple[int, int]] = []

    # Link A-B fails: B invalidates direct link to A
    b_to_a = max_metric
    b_next_hop = "-"

    for _ in range(rounds):
        # B updates its route to A using C's advertisement (cost(B,C) = 1)
        adv_c_to_b = max_metric if (split_horizon_poison and c_next_hop == "B") else c_to_a
        b_to_a = min(max_metric, 1 + adv_c_to_b)
        b_next_hop = "C" if b_to_a < max_metric else "-"

        # C then receives B's updated vector and updates its route to A (cost(C,B) = 1)
        adv_b_to_c = max_metric if (split_horizon_poison and b_next_hop == "C") else b_to_a
        c_to_a = min(max_metric, 1 + adv_b_to_c)
        c_next_hop = "B" if c_to_a < max_metric else "-"

        history.append((b_to_a, c_to_a))

    return history


def kamoun_kleinrock_optimal_entries(num_routers: int) -> tuple[float, float]:
    """Return optimal levels k = ln(N) and approximate table size e * ln(N)."""
    levels = math.log(num_routers)
    return levels, math.e * levels


@dataclass
class TcpEndpoint:
    """Minimal TCP state machine for 3-way open and 4-way close verification."""

    role: str
    seq: int
    state: str = "CLOSED"
    ack_expected: int = 0

    def listen(self) -> None:
        assert self.role == "server" and self.state == "CLOSED"
        self.state = "LISTEN"

    def send_syn(self) -> tuple[str, int]:
        assert self.state == "CLOSED"
        self.state = "SYN_SENT"
        return ("SYN", self.seq)

    def recv_syn_send_synack(self, client_seq: int) -> tuple[str, int, int]:
        assert self.state == "LISTEN"
        self.state = "SYN_RCVD"
        self.ack_expected = client_seq + 1
        return ("SYN-ACK", self.seq, self.ack_expected)

    def recv_synack_send_ack(self, server_seq: int, ack_num: int) -> tuple[str, int, int]:
        assert self.state == "SYN_SENT" and ack_num == self.seq + 1
        self.seq += 1
        self.ack_expected = server_seq + 1
        self.state = "ESTABLISHED"
        return ("ACK", self.seq, self.ack_expected)

    def recv_final_handshake_ack(self, ack_num: int) -> None:
        assert self.state == "SYN_RCVD" and ack_num == self.seq + 1
        self.seq += 1
        self.state = "ESTABLISHED"

    def send_fin(self) -> tuple[str, int]:
        if self.state == "ESTABLISHED":
            self.state = "FIN_WAIT_1"
        elif self.state == "CLOSE_WAIT":
            self.state = "LAST_ACK"
        else:
            raise AssertionError(f"Cannot send FIN in state {self.state}")
        return ("FIN", self.seq)

    def recv_fin_send_ack(self, peer_seq: int) -> tuple[str, int]:
        if self.state == "ESTABLISHED":
            self.state = "CLOSE_WAIT"
        elif self.state == "FIN_WAIT_2":
            self.state = "TIME_WAIT"
        else:
            raise AssertionError(f"Unexpected FIN in state {self.state}")
        return ("ACK", peer_seq + 1)

    def recv_fin_ack(self, ack_num: int) -> None:
        assert ack_num == self.seq + 1
        self.seq += 1
        if self.state == "FIN_WAIT_1":
            self.state = "FIN_WAIT_2"
        elif self.state == "LAST_ACK":
            self.state = "CLOSED"
        else:
            raise AssertionError(f"Unexpected FIN-ACK in state {self.state}")


def http_total_rtts(num_objects: int, persistent: bool, pipelined: bool = False) -> int:
    """Compute RTT count for 1 base HTML + num_objects referenced items."""
    total_items = 1 + num_objects
    if not persistent:
        return 2 * total_items
    if pipelined:
        return 1 + 2  # 1 RTT handshake + 1 RTT HTML + 1 RTT pipelined objects
    return 1 + total_items  # 1 RTT handshake + 1 RTT per sequential item


# ---------------------------------------------------------------------------
# Unit 4: Congestion Control, QoS, WAN/SONET & Cryptography
# ---------------------------------------------------------------------------

def simulate_leaky_bucket(arrivals: list[int], capacity: int, leak_rate: int) -> tuple[list[int], int]:
    """Simulate a fixed-rate Leaky Bucket over discrete time steps."""
    queue = 0
    sent_per_tick: list[int] = []
    dropped = 0

    for pkt_bytes in arrivals:
        if queue + pkt_bytes <= capacity:
            queue += pkt_bytes
        else:
            dropped += (queue + pkt_bytes) - capacity
            queue = capacity
        sent = min(queue, leak_rate)
        queue -= sent
        sent_per_tick.append(sent)

    return sent_per_tick, dropped


def token_bucket_max_burst_seconds(bucket_bytes: float, token_rate_bps: float, peak_rate_bps: float) -> float:
    """Compute maximum burst duration S = B / (M - r) in seconds."""
    if peak_rate_bps <= token_rate_bps:
        raise ValueError("Peak rate M must exceed sustained token rate r")
    return bucket_bytes / (peak_rate_bps - token_rate_bps)


def simulate_tcp_congestion(events: list[str], init_ssthresh: int = 16) -> list[tuple[str, int, int]]:
    """Simulate cwnd (in MSS) across 'ack_rtt', 'timeout', and '3dup_ack' events."""
    cwnd = 1
    ssthresh = init_ssthresh
    trace: list[tuple[str, int, int]] = []

    for event in events:
        if event == "ack_rtt":
            if cwnd < ssthresh:
                cwnd = min(cwnd * 2, ssthresh) if cwnd * 2 > ssthresh else cwnd * 2
            else:
                cwnd += 1
        elif event == "timeout":
            ssthresh = max(2, cwnd // 2)
            cwnd = 1
        elif event == "3dup_ack":
            ssthresh = max(2, cwnd // 2)
            cwnd = ssthresh  # TCP Reno Fast Recovery
        else:
            raise ValueError(f"Unknown congestion event: {event}")
        trace.append((event, cwnd, ssthresh))
    return trace


def wfq_bandwidth_shares(weights: dict[str, int], link_mbps: float) -> dict[str, float]:
    """Compute guaranteed bandwidth share per flow under Weighted Fair Queuing."""
    total_weight = sum(weights.values())
    return {flow: (w / total_weight) * link_mbps for flow, w in weights.items()}


def sonet_sts1_rate_mbps() -> float:
    """STS-1 = 9 rows x 90 cols bytes/frame @ 8000 frames/s."""
    return (9 * 90 * 8 * 8000) / 1_000_000


def atm_cell_efficiency_percent() -> float:
    """ATM 48-byte payload out of 53-byte fixed cell."""
    return (48 / 53) * 100.0


def caesar_encrypt(plaintext: str, shift: int) -> str:
    """Encrypt uppercase ASCII text with additive Caesar cipher mod 26."""
    out = []
    for ch in plaintext.upper():
        if "A" <= ch <= "Z":
            out.append(chr(((ord(ch) - ord("A") + shift) % 26) + ord("A")))
        else:
            out.append(ch)
    return "".join(out)


def rsa_keygen(p: int, q: int, e: int) -> tuple[tuple[int, int], tuple[int, int], int]:
    """Generate RSA public key (e, n), private key (d, n), and phi(n)."""
    n = p * q
    phi = (p - 1) * (q - 1)
    if math.gcd(e, phi) != 1:
        raise ValueError(f"e={e} is not coprime with phi={phi}")
    d = pow(e, -1, phi)
    return (e, n), (d, n), phi


def rsa_transform(value: int, key: tuple[int, int]) -> int:
    """Apply modular exponentiation value^exp mod n."""
    exp, n = key
    return pow(value, exp, n)


# ---------------------------------------------------------------------------
# Self-Checks & Integrated Output
# ---------------------------------------------------------------------------

def run_all_checks() -> None:
    """Run all Unit 3 and Unit 4 verification checks and print a compact report."""
    # 1. Dijkstra on Unit 3 Notes graph
    unit3_graph = {
        "A": {"B": 2, "C": 6},
        "B": {"A": 2, "D": 3, "E": 1},
        "C": {"A": 6, "E": 4},
        "D": {"B": 3, "E": 2, "F": 1},
        "E": {"B": 1, "C": 4, "D": 2, "F": 4},
        "F": {"D": 1, "E": 4},
    }
    dist, parent = dijkstra_shortest_paths(unit3_graph, "A")
    assert dist == {"A": 0, "B": 2, "C": 6, "D": 5, "E": 3, "F": 6}
    assert reconstruct_path(parent, "F") == ["A", "B", "D", "F"]
    print(f"[Unit 3 - Dijkstra] A->F cost={dist['F']}, path={' -> '.join(reconstruct_path(parent, 'F'))}")

    # 2. DVR Count-to-Infinity vs Split Horizon + Poison Reverse
    no_fix = simulate_dvr_count_to_infinity(max_metric=16, split_horizon_poison=False, rounds=6)
    with_fix = simulate_dvr_count_to_infinity(max_metric=16, split_horizon_poison=True, rounds=3)
    assert no_fix[0] == (3, 4) and no_fix[-1] == (13, 14)  # climbs 3->4->5->...->14 toward 16
    assert with_fix[-1] == (16, 16)
    print(f"[Unit 3 - DVR] Without fix (6 rounds): {no_fix[-1]} | Poison Reverse (converged): {with_fix[-1]}")

    # 3. Hierarchical Routing Kamoun-Kleinrock check
    k_opt, entries_opt = kamoun_kleinrock_optimal_entries(720)
    assert round(k_opt, 2) == 6.58
    assert round(entries_opt, 2) == 17.88
    print(f"[Unit 3 - Hierarchy] N=720 -> optimal levels~{k_opt:.2f}, e*ln(N)~{entries_opt:.2f} entries")

    # 4. TCP 3-Way Handshake & 4-Way Termination
    client = TcpEndpoint("client", seq=100)
    server = TcpEndpoint("server", seq=500)
    server.listen()
    _, c_seq = client.send_syn()
    _, s_seq, s_ack = server.recv_syn_send_synack(c_seq)
    _, _, c_ack = client.recv_synack_send_ack(s_seq, s_ack)
    server.recv_final_handshake_ack(c_ack)
    assert client.state == "ESTABLISHED" and server.state == "ESTABLISHED"

    _, f1 = client.send_fin()
    _, a1 = server.recv_fin_send_ack(f1)
    client.recv_fin_ack(a1)
    assert client.state == "FIN_WAIT_2" and server.state == "CLOSE_WAIT"
    _, f2 = server.send_fin()
    _, a2 = client.recv_fin_send_ack(f2)
    server.recv_fin_ack(a2)
    assert client.state == "TIME_WAIT" and server.state == "CLOSED"
    print(f"[Unit 3 - TCP FSM] Open=ESTABLISHED | Close: Client={client.state}, Server={server.state}")

    # 5. HTTP RTT check (1 HTML + 4 images)
    assert http_total_rtts(4, persistent=False) == 10
    assert http_total_rtts(4, persistent=True, pipelined=False) == 6
    assert http_total_rtts(4, persistent=True, pipelined=True) == 3
    print("[Unit 3 - HTTP RTT] 4 objects: Non-persistent=10 RTT, Persistent=6 RTT, Pipelined=3 RTT")

    # 6. Leaky Bucket & Token Bucket
    sent, dropped = simulate_leaky_bucket([8, 8, 2, 0, 0], capacity=10, leak_rate=3)
    assert sent == [3, 3, 3, 3, 3] and dropped == 3
    burst_sec = token_bucket_max_burst_seconds(bucket_bytes=250_000, token_rate_bps=2_000_000 / 8, peak_rate_bps=10_000_000 / 8)
    assert math.isclose(burst_sec, 0.25)
    print(f"[Unit 4 - Traffic Shaping] Leaky sent={sent}, dropped={dropped} | Token burst S={burst_sec:.2f}s")

    # 7. TCP Congestion Control (Tahoe Timeout vs Reno 3-Dup-ACK)
    trace = simulate_tcp_congestion(["ack_rtt", "ack_rtt", "ack_rtt", "ack_rtt", "3dup_ack", "ack_rtt", "timeout"], init_ssthresh=16)
    # 1 -> 2 -> 4 -> 8 -> 16 -> (3dup: ssthresh=8, cwnd=8) -> 9 -> (timeout: ssthresh=4, cwnd=1)
    assert [step[1] for step in trace] == [2, 4, 8, 16, 8, 9, 1]
    assert trace[-1] == ("timeout", 1, 4)
    print(f"[Unit 4 - TCP cwnd] Trace cwnd={[step[1] for step in trace]} (final ssthresh={trace[-1][2]})")

    # 8. WFQ Bandwidth Shares
    shares = wfq_bandwidth_shares({"VoIP": 3, "Video": 2, "Bulk": 1}, link_mbps=12.0)
    assert shares == {"VoIP": 6.0, "Video": 4.0, "Bulk": 2.0}
    print(f"[Unit 4 - WFQ] 12 Mbps shares: {shares}")

    # 9. SONET STS-1 & ATM Efficiency
    assert math.isclose(sonet_sts1_rate_mbps(), 51.84)
    assert round(atm_cell_efficiency_percent(), 2) == 90.57
    print(f"[Unit 4 - WAN/SONET] STS-1={sonet_sts1_rate_mbps():.2f} Mbps | ATM payload efficiency={atm_cell_efficiency_percent():.2f}%")

    # 10. Caesar Cipher & RSA
    assert caesar_encrypt("HELLO", 3) == "KHOOR"
    pub, priv, phi = rsa_keygen(p=3, q=11, e=3)
    assert pub == (3, 33) and priv == (7, 33) and phi == 20
    cipher = rsa_transform(4, pub)
    plain = rsa_transform(cipher, priv)
    assert cipher == 31 and plain == 4

    # Larger prime check
    pub2, priv2, _ = rsa_keygen(p=61, q=53, e=17)
    cipher2 = rsa_transform(65, pub2)
    assert rsa_transform(cipher2, priv2) == 65
    print(f"[Unit 4 - Crypto] Caesar('HELLO',3)='KHOOR' | RSA(4)->{cipher}->{plain} | RSA(65)->{cipher2}->65")
    print("\nAll CN Unit 3 & Unit 4 revision checks passed!")


if __name__ == "__main__":
    run_all_checks()
