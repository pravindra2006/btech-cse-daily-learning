"""CN Unit 1–4 Full-Syllabus Revision Verifier.

Verifies every worked numerical and protocol trace in
CN/Concepts/unit1_to_4_solved_numericals.md:
- Unit 1: Nyquist & Shannon capacity, HDLC bit stuffing, CRC-4 division, ARQ efficiency.
- Unit 2: VLSM allocation, IPv4 packet fragmentation, Slotted ALOHA, CSMA/CD min frame.
- Unit 3: TCP sequence/acknowledgment progression across 3-way open, data, and 4-way close.
- Unit 4: Token Bucket max burst, TCP Reno cwnd/ssthresh timeline, and RSA modexp.
"""

from __future__ import annotations

import ipaddress
import math


def verify_unit1() -> None:
    snr_linear = 10.0 ** (20.0 / 10.0)
    shannon = 3_000.0 * math.log2(1.0 + snr_linear)
    nyquist = 2.0 * 3_000.0 * math.log2(16)
    bit_rate = 4_000.0 * math.log2(16)
    assert math.isclose(snr_linear, 100.0)
    assert math.isclose(shannon, 3_000.0 * math.log2(101.0), rel_tol=1e-9)
    assert math.isclose(nyquist, 24_000.0)
    assert math.isclose(bit_rate, 16_000.0)

    # HDLC bit stuffing
    raw = "011111110111110"
    stuffed: list[str] = []
    ones = 0
    for b in raw:
        stuffed.append(b)
        if b == "1":
            ones += 1
            if ones == 5:
                stuffed.append("0")
                ones = 0
        else:
            ones = 0
    stuffed_str = "".join(stuffed)
    assert stuffed_str == "01111101101111100"

    # CRC-4 modulo-2 division
    data, gen = "101101", "1101"
    buf = list(data + "0" * (len(gen) - 1))
    g_bits = [int(x) for x in gen]
    work = [int(x) for x in buf]
    for i in range(len(data)):
        if work[i] == 1:
            for j in range(len(gen)):
                work[i + j] ^= g_bits[j]
    rem = "".join(str(x) for x in work[-(len(gen) - 1):])
    assert rem == "010"
    codeword = data + rem
    assert codeword == "101101010"
    # Verify receiver side produces all-zero syndrome
    rx = [int(x) for x in codeword]
    for i in range(len(data)):
        if rx[i] == 1:
            for j in range(len(gen)):
                rx[i + j] ^= g_bits[j]
    assert all(bit == 0 for bit in rx[-(len(gen) - 1):])

    # ARQ utilization
    t_tx = 12_000 / 2_000_000
    t_prop = 600_000 / 2e8
    a = t_prop / t_tx
    saw_eta = 1.0 / (1.0 + 2.0 * a)
    assert math.isclose(a, 0.5)
    assert math.isclose(saw_eta, 0.5)
    print(f"[Unit 1] Shannon={shannon:.1f} bps | BitStuff={stuffed_str} | CRC={codeword} | SAW={saw_eta:.2f}")


def verify_unit2() -> None:
    # VLSM allocation from 172.16.4.0/22
    parent = ipaddress.IPv4Network("172.16.4.0/22")
    reqs = [("Engineering", 240), ("Operations", 110), ("Support", 45), ("WAN", 2)]
    cursor = int(parent.network_address)
    allocated: list[tuple[str, str]] = []
    for name, hosts in reqs:
        host_bits = math.ceil(math.log2(hosts + 2))
        prefix = 32 - host_bits
        block = 1 << host_bits
        if cursor % block != 0:
            cursor = ((cursor // block) + 1) * block
        net = ipaddress.IPv4Network((cursor, prefix))
        assert net.subnet_of(parent)
        allocated.append((name, str(net)))
        cursor += block
    assert allocated == [
        ("Engineering", "172.16.4.0/24"),
        ("Operations", "172.16.5.0/25"),
        ("Support", "172.16.5.128/26"),
        ("WAN", "172.16.5.192/30"),
    ]

    # IPv4 fragmentation: 3000B total, 20B hdr, MTU 1000B
    max_pay = ((1000 - 20) // 8) * 8
    assert max_pay == 976
    total_pay = 3000 - 20
    frags: list[tuple[int, int, int, int]] = []
    pos = 0
    while pos < total_pay:
        chunk = min(max_pay, total_pay - pos)
        mf = 1 if pos + chunk < total_pay else 0
        frags.append((20 + chunk, chunk, mf, pos // 8))
        pos += chunk
    assert frags == [
        (996, 976, 1, 0),
        (996, 976, 1, 122),
        (996, 976, 1, 244),
        (72, 52, 0, 366),
    ]

    # Slotted ALOHA & CSMA/CD min frame
    g = 40 * 0.02
    s_aloha = g * math.exp(-g)
    min_bits = (2 * 250 / 2e8) * 100e6
    min_bytes = math.ceil(min_bits / 8)
    assert math.isclose(s_aloha, 0.8 * math.exp(-0.8))
    assert min_bytes == 32
    print(f"[Unit 2] VLSM={[n for _, n in allocated]} | Frags={len(frags)} | ALOHA={s_aloha:.4f} | CSMA/CD={min_bytes}B")


def verify_unit3() -> None:
    c_seq, s_seq = 1000, 5000
    # 3-way handshake
    c_next = c_seq + 1  # SYN consumes 1
    s_next = s_seq + 1  # SYN consumes 1
    assert (c_next, s_next) == (1001, 5001)
    # Client sends 400B, Server replies 1200B
    c_next += 400
    s_next += 1200
    assert (c_next, s_next) == (1401, 6201)
    # 4-way FIN close
    c_fin_ack = c_next + 1
    s_fin_ack = s_next + 1
    assert (c_fin_ack, s_fin_ack) == (1402, 6202)
    print(f"[Unit 3] TCP final Seq/Ack after close: C={c_fin_ack}, S={s_fin_ack}")


def verify_unit4() -> None:
    # Token Bucket burst
    burst_s = 0.5 / (5.0 - 1.0)
    burst_kb = 5.0 * 1000.0 * burst_s
    assert math.isclose(burst_s, 0.125) and math.isclose(burst_kb, 625.0)

    # TCP Reno cwnd trace
    cwnd, ssthresh = 1, 8
    history: list[tuple[int, int]] = []
    for ev in ["ack", "ack", "ack", "ack", "3dup", "ack", "timeout"]:
        if ev == "ack":
            cwnd = cwnd * 2 if cwnd < ssthresh else cwnd + 1
        elif ev == "3dup":
            ssthresh = max(1, cwnd // 2)
            cwnd = ssthresh
        elif ev == "timeout":
            ssthresh = max(1, cwnd // 2)
            cwnd = 1
        history.append((cwnd, ssthresh))
    assert history == [(2, 8), (4, 8), (8, 8), (9, 8), (4, 4), (5, 4), (1, 2)]

    # RSA
    p, q, e = 7, 17, 5
    n, phi = p * q, (p - 1) * (q - 1)
    d = pow(e, -1, phi)
    assert n == 119 and phi == 96 and d == 77
    c = pow(19, e, n)
    m = pow(c, d, n)
    assert c == 66 and m == 19
    print(f"[Unit 4] Burst={burst_s:.3f}s ({burst_kb:.0f}KB) | cwnd={[x for x, _ in history]} | RSA:19->{c}->{m}")


def main() -> None:
    verify_unit1()
    verify_unit2()
    verify_unit3()
    verify_unit4()
    print("\nAll CN Unit 1-4 revision checks passed.")


if __name__ == "__main__":
    main()
