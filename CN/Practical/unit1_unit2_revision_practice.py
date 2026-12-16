"""CN Unit 1 & Unit 2 Integrated Revision Practice & Verification Script.

Covers core calculations, framing/error algorithms, MAC throughput,
subnetting, fragmentation, and IPv6 formatting:
- Unit 1:
  1. Nyquist & Shannon channel capacity + Baud/Bit-rate calculation.
  2. HDLC Bit Stuffing & Unstuffing around flag 01111110.
  3. CRC-4 / CRC-CCITT polynomial division encoder & error detection check.
  4. ARQ utilization & minimum sequence-bit window checks (Stop-and-Wait, GBN, SR).
- Unit 2:
  5. Pure vs Slotted ALOHA throughput & CSMA/CD minimum frame size calculation.
  6. CDMA Walsh chip-code orthogonality & multi-station decoding.
  7. CIDR & VLSM subnetting calculator + IPv4 packet fragmentation calculator.
  8. IPv6 zero-compression and full 128-bit expansion normalizer.
"""

from __future__ import annotations

import ipaddress
import math
from dataclasses import dataclass


# ---------------------------------------------------------------------------
# Unit 1: Physical Layer & Data Link Layer
# ---------------------------------------------------------------------------

def nyquist_capacity_bps(bandwidth_hz: float, levels: int) -> float:
    """Compute noiseless channel capacity C = 2 * B * log2(L)."""
    if bandwidth_hz <= 0 or levels < 2:
        raise ValueError("Bandwidth must be > 0 and levels >= 2")
    return 2.0 * bandwidth_hz * math.log2(levels)


def shannon_capacity_bps(bandwidth_hz: float, snr_db: float) -> float:
    """Compute noisy channel capacity C = B * log2(1 + SNR)."""
    if bandwidth_hz <= 0:
        raise ValueError("Bandwidth must be > 0")
    snr_linear = 10.0 ** (snr_db / 10.0)
    return bandwidth_hz * math.log2(1.0 + snr_linear)


def bit_stuff(bits: str) -> str:
    """Insert '0' after every five consecutive '1' bits (HDLC bit stuffing)."""
    out: list[str] = []
    ones = 0
    for b in bits:
        if b not in {"0", "1"}:
            raise ValueError(f"Invalid bit {b!r}")
        out.append(b)
        if b == "1":
            ones += 1
            if ones == 5:
                out.append("0")
                ones = 0
        else:
            ones = 0
    return "".join(out)


def bit_unstuff(stuffed: str) -> str:
    """Remove stuffed '0' immediately following five consecutive '1' bits."""
    out: list[str] = []
    ones = 0
    i = 0
    while i < len(stuffed):
        b = stuffed[i]
        out.append(b)
        if b == "1":
            ones += 1
            if ones == 5:
                if i + 1 >= len(stuffed) or stuffed[i + 1] != "0":
                    raise ValueError("Malformed bit-stuffed stream: expected '0' after five '1's")
                i += 1  # skip stuffed 0
                ones = 0
        else:
            ones = 0
        i += 1
    return "".join(out)


def crc_remainder(bitstring: str, generator: str) -> str:
    """Compute modulo-2 CRC remainder of bitstring using generator polynomial."""
    if not generator.startswith("1") or not generator.endswith("1"):
        raise ValueError("Generator should start and end with '1'")
    r = len(generator) - 1
    work = list(bitstring + "0" * r)
    gen = [int(c) for c in generator]
    buf = [int(c) for c in work]

    for i in range(len(bitstring)):
        if buf[i] == 1:
            for j in range(len(gen)):
                buf[i + j] ^= gen[j]
    return "".join(str(b) for b in buf[-r:])


def crc_encode(data_bits: str, generator: str) -> str:
    """Append CRC remainder to data bits."""
    return data_bits + crc_remainder(data_bits, generator)


def crc_verify(codeword: str, generator: str) -> bool:
    """Return True iff remainder of codeword divided by generator is all zeros."""
    r = len(generator) - 1
    buf = [int(c) for c in codeword]
    gen = [int(c) for c in generator]
    for i in range(len(codeword) - r):
        if buf[i] == 1:
            for j in range(len(gen)):
                buf[i + j] ^= gen[j]
    return all(b == 0 for b in buf[-r:])


def arq_utilization(
    frame_bits: int,
    bandwidth_bps: float,
    distance_m: float,
    prop_speed_mps: float,
    protocol: str,
    window_size: int = 1,
) -> tuple[float, int]:
    """Compute ARQ efficiency and minimum sequence-number bits required."""
    t_tx = frame_bits / bandwidth_bps
    t_prop = distance_m / prop_speed_mps
    a = t_prop / t_tx

    proto = protocol.upper()
    if proto == "SAW":
        util = 1.0 / (1.0 + 2.0 * a)
        min_bits = 1
    elif proto == "GBN":
        util = min(1.0, window_size / (1.0 + 2.0 * a))
        min_bits = math.ceil(math.log2(window_size + 1))
    elif proto == "SR":
        util = min(1.0, window_size / (1.0 + 2.0 * a))
        min_bits = math.ceil(math.log2(2 * window_size))
    else:
        raise ValueError(f"Unknown ARQ protocol {protocol!r}")
    return util, min_bits


# ---------------------------------------------------------------------------
# Unit 2: MAC Sublayer, Subnetting, Fragmentation & IPv6
# ---------------------------------------------------------------------------

def aloha_throughput(load_g: float, slotted: bool = False) -> float:
    """Compute Pure (G * e^-2G) or Slotted (G * e^-G) ALOHA throughput."""
    return load_g * math.exp(-load_g if slotted else -2.0 * load_g)


def csmacd_min_frame_bytes(bandwidth_bps: float, distance_m: float, prop_speed_mps: float) -> int:
    """Compute minimum CSMA/CD frame size in bytes from RTT = 2 * d / v."""
    t_prop = distance_m / prop_speed_mps
    min_bits = 2.0 * t_prop * bandwidth_bps
    return math.ceil(min_bits / 8.0)


def cdma_encode_decode(
    codes: list[list[int]],
    bits: list[int | None],
) -> tuple[list[int], list[int | None]]:
    """Simulate CDMA bipolar encoding (+1 for 1, -1 for 0, 0 for silent) and decoding."""
    m = len(codes[0])
    # Verify pairwise orthogonality
    for i in range(len(codes)):
        for j in range(i + 1, len(codes)):
            if sum(a * b for a, b in zip(codes[i], codes[j])) != 0:
                raise ValueError(f"Codes {i} and {j} are not orthogonal")

    channel = [0] * m
    for code, bit in zip(codes, bits):
        if bit is None:
            continue
        val = 1 if bit == 1 else -1
        for k in range(m):
            channel[k] += val * code[k]

    decoded: list[int | None] = []
    for code in codes:
        inner = sum(c * s for c, s in zip(code, channel))
        norm = inner / m
        if norm == 1:
            decoded.append(1)
        elif norm == -1:
            decoded.append(0)
        elif norm == 0:
            decoded.append(None)
        else:
            raise AssertionError(f"Unexpected normalized correlation {norm}")
    return channel, decoded


@dataclass(frozen=True)
class SubnetAlloc:
    name: str
    required_hosts: int
    cidr: str
    network: str
    broadcast: str
    first_host: str
    last_host: str
    usable_hosts: int


def vlsm_allocate(base_cidr: str, requests: list[tuple[str, int]]) -> list[SubnetAlloc]:
    """Allocate VLSM subnets by sorting host demands in descending order."""
    base_net = ipaddress.IPv4Network(base_cidr, strict=True)
    sorted_reqs = sorted(requests, key=lambda item: item[1], reverse=True)

    cursor = int(base_net.network_address)
    end_limit = int(base_net.broadcast_address)
    allocations: list[SubnetAlloc] = []

    for name, needed in sorted_reqs:
        host_bits = math.ceil(math.log2(needed + 2))
        prefix = 32 - host_bits
        block_size = 1 << host_bits
        # Align cursor up to a multiple of block_size
        if cursor % block_size != 0:
            cursor = ((cursor // block_size) + 1) * block_size
        if cursor + block_size - 1 > end_limit:
            raise ValueError(f"Insufficient address space in {base_cidr} for {name}")

        net = ipaddress.IPv4Network((cursor, prefix))
        allocations.append(
            SubnetAlloc(
                name=name,
                required_hosts=needed,
                cidr=str(net),
                network=str(net.network_address),
                broadcast=str(net.broadcast_address),
                first_host=str(net.network_address + 1),
                last_host=str(net.broadcast_address - 1),
                usable_hosts=net.num_addresses - 2,
            )
        )
        cursor += block_size
    return allocations


@dataclass(frozen=True)
class IPv4Fragment:
    index: int
    total_length: int
    payload_bytes: int
    mf_flag: int
    offset_units: int


def fragment_ipv4_packet(
    total_bytes: int,
    mtu_bytes: int,
    header_bytes: int = 20,
) -> list[IPv4Fragment]:
    """Fragment an IPv4 packet respecting the 8-byte payload alignment rule."""
    payload_total = total_bytes - header_bytes
    max_payload = ((mtu_bytes - header_bytes) // 8) * 8
    if max_payload <= 0:
        raise ValueError("MTU too small for IPv4 header + 8-byte payload")

    fragments: list[IPv4Fragment] = []
    byte_pos = 0
    idx = 1
    while byte_pos < payload_total:
        remaining = payload_total - byte_pos
        chunk = min(max_payload, remaining)
        if remaining > max_payload:
            chunk = max_payload
        mf = 1 if (byte_pos + chunk) < payload_total else 0
        fragments.append(
            IPv4Fragment(
                index=idx,
                total_length=header_bytes + chunk,
                payload_bytes=chunk,
                mf_flag=mf,
                offset_units=byte_pos // 8,
            )
        )
        byte_pos += chunk
        idx += 1
    return fragments


def ipv6_normalize(addr: str) -> tuple[str, str]:
    """Return (compressed_ipv6, expanded_ipv6) using RFC 5952 canonical rules."""
    parsed = ipaddress.IPv6Address(addr)
    return parsed.compressed, parsed.exploded


# ---------------------------------------------------------------------------
# Verification & Demo
# ---------------------------------------------------------------------------

def main() -> None:
    print("=== 1. Channel Capacity (Nyquist & Shannon) ===")
    nyq = nyquist_capacity_bps(4_000, 16)
    sha = shannon_capacity_bps(4_000, 30)
    assert math.isclose(nyq, 32_000.0)
    assert math.isclose(sha, 4_000 * math.log2(1001), rel_tol=1e-9)
    print(f"4 kHz, 16-level Nyquist = {nyq:.0f} bps; 30 dB Shannon = {sha:.1f} bps")

    print("\n=== 2. HDLC Bit Stuffing ===")
    raw = "011111101111100"
    stuffed = bit_stuff(raw)
    assert stuffed == "01111101011111000"
    assert bit_unstuff(stuffed) == raw
    print(f"Raw:     {raw}\nStuffed: {stuffed}\nUnstuff: {bit_unstuff(stuffed)}")

    print("\n=== 3. CRC Encoding & Single/Burst Error Detection ===")
    gen = "1011"  # x^3 + x + 1
    msg = "11010011101100"
    codeword = crc_encode(msg, gen)
    assert crc_verify(codeword, gen)
    # Flip 1 bit -> must fail
    corrupted = ("0" if codeword[3] == "1" else "1")
    bad_cw = codeword[:3] + corrupted + codeword[4:]
    assert not crc_verify(bad_cw, gen)
    print(f"Data={msg}, Gen={gen}, Codeword={codeword}, Verified=True, CorruptedDetected=True")

    print("\n=== 4. ARQ Efficiency & Sequence Bits ===")
    u_saw, b_saw = arq_utilization(1_000, 1e6, 200_000, 2e8, "SAW")
    u_sr, b_sr = arq_utilization(1_000, 1e6, 200_000, 2e8, "SR", window_size=4)
    # T_tx = 1ms, T_prop = 1ms => a = 1 => SAW = 1/3, SR(W=4) = 1.0, SR min bits = 3
    assert math.isclose(u_saw, 1 / 3, rel_tol=1e-9) and b_saw == 1
    assert math.isclose(u_sr, 1.0, rel_tol=1e-9) and b_sr == 3
    print(f"a=1.0 -> SAW util={u_saw:.3f} (m={b_saw}b), SR(W=4) util={u_sr:.3f} (m={b_sr}b)")

    print("\n=== 5. ALOHA & CSMA/CD Min Frame Size ===")
    p_max = aloha_throughput(0.5, slotted=False)
    s_max = aloha_throughput(1.0, slotted=True)
    min_bytes = csmacd_min_frame_bytes(10e6, 2500, 2e8)
    assert math.isclose(p_max, 1 / (2 * math.e), rel_tol=1e-9)
    assert math.isclose(s_max, 1 / math.e, rel_tol=1e-9)
    assert min_bytes == 32  # 2500m @ 2e8 m/s => 2*12.5us*10Mbps = 250 bits = 32B (512 bits w/ repeaters)
    print(f"Pure ALOHA max={p_max*100:.2f}%, Slotted ALOHA max={s_max*100:.2f}%, 2.5km 10Mbps min={min_bytes}B")

    print("\n=== 6. CDMA Orthogonal Decoding ===")
    walsh4 = [
        [1, 1, 1, 1],
        [1, -1, 1, -1],
        [1, 1, -1, -1],
        [1, -1, -1, 1],
    ]
    tx_bits: list[int | None] = [1, 0, None, 1]
    ch, rx = cdma_encode_decode(walsh4, tx_bits)
    assert rx == tx_bits
    print(f"Channel={ch} -> Decoded={rx}")

    print("\n=== 7. VLSM Allocation & IPv4 Fragmentation ===")
    allocs = vlsm_allocate("192.168.10.0/24", [("DeptA", 100), ("DeptB", 50), ("DeptC", 25)])
    assert [a.cidr for a in allocs] == ["192.168.10.0/25", "192.168.10.128/26", "192.168.10.192/27"]
    for a in allocs:
        print(f"{a.name} (need {a.required_hosts}): {a.cidr} [{a.first_host}..{a.last_host}]")

    frags = fragment_ipv4_packet(total_bytes=4000, mtu_bytes=1420)
    assert [(f.total_length, f.mf_flag, f.offset_units) for f in frags] == [
        (1420, 1, 0),
        (1420, 1, 175),
        (1200, 0, 350),
    ]
    print("4000B IPv4 over 1420B MTU:", frags)

    print("\n=== 8. IPv6 Compression & Expansion ===")
    comp, exp = ipv6_normalize("2001:0db8:0000:0000:0000:ff00:0042:8329")
    assert comp == "2001:db8::ff00:42:8329"
    assert exp == "2001:0db8:0000:0000:0000:ff00:0042:8329"
    print(f"Compressed={comp}\nExpanded=  {exp}")

    print("\nAll CN Unit 1 & Unit 2 verification checks passed.")


if __name__ == "__main__":
    main()
