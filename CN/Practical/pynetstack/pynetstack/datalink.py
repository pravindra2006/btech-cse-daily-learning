"""Data Link Layer & Medium Access Control (MAC) protocols:
MAC addressing, Byte/Bit framing, CRC-32, Stop-and-Wait, Go-Back-N ARQ,
Selective Repeat ARQ, Random Access (ALOHA, CSMA/CD), and Controlled Access.
"""

from __future__ import annotations

import random
import re
import zlib
from dataclasses import dataclass, field

BROADCAST_MAC = "FF:FF:FF:FF:FF:FF"
_MAC_PATTERN = re.compile(r"^([0-9A-Fa-f]{2}:){5}[0-9A-Fa-f]{2}$")


def normalize_mac(mac: str) -> str:
    """Validate and normalize a 48-bit MAC address to uppercase colon format."""
    cleaned = mac.strip().replace("-", ":").upper()
    if not _MAC_PATTERN.match(cleaned):
        raise ValueError(f"Invalid MAC address: {mac!r}")
    return cleaned


def is_broadcast_mac(mac: str) -> bool:
    """Return True if the MAC address is the L2 broadcast address."""
    return normalize_mac(mac) == BROADCAST_MAC


def is_multicast_mac(mac: str) -> bool:
    """Return True if the least-significant bit of the first octet is 1."""
    norm = normalize_mac(mac)
    first_octet = int(norm.split(":")[0], 16)
    return bool(first_octet & 0x01)


# ---------------------------------------------------------------------------
# Framing: Byte Stuffing, Bit Stuffing, and CRC-32 Error Detection
# ---------------------------------------------------------------------------


def byte_stuff(payload: bytes, flag: int = 0x7E, esc: int = 0x7D) -> bytes:
    """Frame a byte payload using FLAG and ESC byte stuffing."""
    stuffed = bytearray([flag])
    for b in payload:
        if b in (flag, esc):
            stuffed.append(esc)
        stuffed.append(b)
    stuffed.append(flag)
    return bytes(stuffed)


def byte_unstuff(framed: bytes, flag: int = 0x7E, esc: int = 0x7D) -> bytes:
    """Recover original payload from a byte-stuffed frame."""
    if len(framed) < 2 or framed[0] != flag or framed[-1] != flag:
        raise ValueError("Missing framing FLAG delimiters.")
    inner = framed[1:-1]
    out = bytearray()
    i = 0
    while i < len(inner):
        if inner[i] == esc:
            i += 1
            if i >= len(inner):
                raise ValueError("Trailing ESC byte in frame.")
        out.append(inner[i])
        i += 1
    return bytes(out)


def bit_stuff(bits: str) -> str:
    """HDLC-style bit stuffing: insert '0' after five consecutive '1's, wrapped in 01111110."""
    flag = "01111110"
    stuffed: list[str] = []
    ones = 0
    for b in bits:
        if b not in ("0", "1"):
            raise ValueError(f"Invalid bit: {b!r}")
        stuffed.append(b)
        if b == "1":
            ones += 1
            if ones == 5:
                stuffed.append("0")
                ones = 0
        else:
            ones = 0
    return f"{flag}{''.join(stuffed)}{flag}"


def bit_unstuff(framed_bits: str) -> str:
    """Strip HDLC flags and remove stuffed '0' bits after five consecutive '1's."""
    flag = "01111110"
    if not (framed_bits.startswith(flag) and framed_bits.endswith(flag)) or len(framed_bits) < 16:
        raise ValueError("Invalid bit-stuffed frame delimiters.")
    inner = framed_bits[8:-8]
    out: list[str] = []
    ones = 0
    i = 0
    while i < len(inner):
        b = inner[i]
        out.append(b)
        if b == "1":
            ones += 1
            if ones == 5:
                i += 1  # skip stuffed '0'
                if i < len(inner) and inner[i] != "0":
                    raise ValueError("Expected stuffed '0' after five '1's.")
                ones = 0
        else:
            ones = 0
        i += 1
    return "".join(out)


def compute_crc32(data: bytes) -> int:
    """Compute IEEE 802.3 CRC-32 checksum."""
    return zlib.crc32(data) & 0xFFFFFFFF


def verify_crc32(data: bytes, expected_crc: int) -> bool:
    """Verify CRC-32 checksum against received data."""
    return compute_crc32(data) == expected_crc


# ---------------------------------------------------------------------------
# Sliding Window & ARQ Protocols (Stop-and-Wait, Go-Back-N, Selective Repeat)
# ---------------------------------------------------------------------------


@dataclass
class ARQResult:
    """Summary metrics and event trace for an ARQ simulation run."""

    protocol: str
    total_frames: int
    window_size: int
    transmissions: int
    retransmissions: int
    acks_received: int
    delivered_order: list[int] = field(default_factory=list)
    events: list[str] = field(default_factory=list)

    @property
    def efficiency(self) -> float:
        """Useful frames delivered per transmission attempt."""
        return round(self.total_frames / self.transmissions, 3) if self.transmissions else 0.0


def _validate_arq_params(total_frames: int, drop_rate: float) -> None:
    if total_frames <= 0:
        raise ValueError("total_frames must be positive.")
    if not (0.0 <= drop_rate < 1.0):
        raise ValueError("drop_rate must be in [0.0, 1.0).")


def simulate_stop_and_wait(
    total_frames: int, drop_rate: float = 0.2, seed: int = 42
) -> ARQResult:
    """Simulate Stop-and-Wait ARQ (window_size=1, 1-bit sequence number 0/1)."""
    _validate_arq_params(total_frames, drop_rate)
    rng = random.Random(seed)
    result = ARQResult("Stop-and-Wait ARQ", total_frames, 1, 0, 0, 0)

    for seq in range(total_frames):
        alt_bit = seq % 2
        while True:
            result.transmissions += 1
            if rng.random() < drop_rate:
                result.retransmissions += 1
                result.events.append(f"Frame {seq} (seq={alt_bit}) LOST -> timeout & retransmit")
                continue
            if rng.random() < drop_rate * 0.5:
                result.retransmissions += 1
                result.events.append(f"Frame {seq} arrived, ACK LOST -> sender retransmits")
                continue
            result.acks_received += 1
            result.delivered_order.append(seq)
            result.events.append(f"Frame {seq} (seq={alt_bit}) DELIVERED & ACKed")
            break
    return result


def simulate_go_back_n(
    total_frames: int, window_size: int = 4, drop_rate: float = 0.2, seed: int = 42
) -> ARQResult:
    """Simulate Go-Back-N ARQ: cumulative ACKs, receiver discards out-of-order frames."""
    _validate_arq_params(total_frames, drop_rate)
    if window_size < 1:
        raise ValueError("window_size must be >= 1.")
    rng = random.Random(seed)
    result = ARQResult("Go-Back-N ARQ", total_frames, window_size, 0, 0, 0)

    base = 0
    while base < total_frames:
        end = min(base + window_size, total_frames)
        window_frames = list(range(base, end))
        first_loss_idx: int | None = None

        for idx, seq in enumerate(window_frames):
            result.transmissions += 1
            if first_loss_idx is None and rng.random() < drop_rate:
                first_loss_idx = idx
                result.events.append(f"TX Window {window_frames}: Frame {seq} LOST (go back to {seq})")
            elif first_loss_idx is not None:
                # Subsequent frames arrive out of order and are discarded by GBN receiver
                result.events.append(f"Frame {seq} discarded (out-of-order while awaiting {window_frames[first_loss_idx]})")
            else:
                result.delivered_order.append(seq)
                result.acks_received += 1

        if first_loss_idx is None:
            result.events.append(f"Window {window_frames} cumulative ACK -> advance to {end}")
            base = end
        else:
            lost_seq = window_frames[first_loss_idx]
            result.retransmissions += end - lost_seq
            base = lost_seq

    return result


def simulate_selective_repeat(
    total_frames: int, window_size: int = 4, drop_rate: float = 0.2, seed: int = 42
) -> ARQResult:
    """Simulate Selective Repeat ARQ: receiver buffers out-of-order frames, retransmits only lost."""
    _validate_arq_params(total_frames, drop_rate)
    if window_size < 1:
        raise ValueError("window_size must be >= 1.")
    rng = random.Random(seed)
    result = ARQResult("Selective Repeat ARQ", total_frames, window_size, 0, 0, 0)

    base = 0
    received_buffer: set[int] = set()

    while base < total_frames:
        end = min(base + window_size, total_frames)
        to_send = [seq for seq in range(base, end) if seq not in received_buffer]

        for seq in to_send:
            result.transmissions += 1
            if rng.random() < drop_rate:
                result.retransmissions += 1
                result.events.append(f"Frame {seq} LOST -> NAK({seq}) sent")
            else:
                received_buffer.add(seq)
                result.acks_received += 1
                result.events.append(f"Frame {seq} buffered & ACK({seq}) sent")

        while base in received_buffer:
            result.delivered_order.append(base)
            base += 1

    return result


# ---------------------------------------------------------------------------
# Medium Access Control (MAC): Random Access & Controlled Access
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class MACSimulationResult:
    """Metrics for a MAC channel contention simulation."""

    protocol: str
    attempts: int
    successes: int
    collisions: int
    efficiency: float
    events: list[str]


def simulate_aloha(
    stations: int,
    slots: int,
    tx_prob: float = 0.2,
    slotted: bool = True,
    seed: int = 42,
) -> MACSimulationResult:
    """Simulate Pure or Slotted ALOHA channel contention."""
    rng = random.Random(seed)
    attempts = 0
    successes = 0
    collisions = 0
    events: list[str] = []

    for slot in range(slots):
        transmitters = [s for s in range(stations) if rng.random() < tx_prob]
        if not transmitters:
            continue
        attempts += len(transmitters)
        # Pure ALOHA has a 2x vulnerable period compared to Slotted ALOHA
        collision_happened = len(transmitters) > 1 or (not slotted and rng.random() < tx_prob * stations * 0.5)
        if collision_happened:
            collisions += 1
            events.append(f"Slot {slot}: COLLISION by stations {transmitters}")
        else:
            successes += 1
            events.append(f"Slot {slot}: Station {transmitters[0]} transmitted cleanly")

    eff = round(successes / slots, 3) if slots else 0.0
    name = "Slotted ALOHA" if slotted else "Pure ALOHA"
    return MACSimulationResult(name, attempts, successes, collisions, eff, events)


def simulate_csma_cd(
    stations: int,
    frames_per_station: int = 2,
    max_retries: int = 10,
    seed: int = 42,
) -> MACSimulationResult:
    """Simulate CSMA/CD with carrier sense and Binary Exponential Backoff."""
    rng = random.Random(seed)
    remaining = [frames_per_station] * stations
    backoff = [0] * stations
    retry_count = [0] * stations
    attempts = 0
    successes = 0
    collisions = 0
    events: list[str] = []

    slot = 0
    while sum(remaining) > 0 and slot < 500:
        ready = [s for s in range(stations) if remaining[s] > 0 and backoff[s] == 0]
        for s in range(stations):
            if backoff[s] > 0:
                backoff[s] -= 1

        if len(ready) == 1:
            winner = ready[0]
            attempts += 1
            successes += 1
            remaining[winner] -= 1
            retry_count[winner] = 0
            events.append(f"Slot {slot}: Station {winner} sensed idle & sent frame")
        elif len(ready) > 1:
            attempts += len(ready)
            collisions += 1
            for s in ready:
                retry_count[s] += 1
                if retry_count[s] > max_retries:
                    remaining[s] -= 1
                    retry_count[s] = 0
                else:
                    k = min(retry_count[s], 10)
                    backoff[s] = rng.randint(0, (2**k) - 1)
            events.append(f"Slot {slot}: COLLISION among {ready} -> JAM & binary exponential backoff")
        slot += 1

    eff = round(successes / max(slot, 1), 3)
    return MACSimulationResult("CSMA/CD", attempts, successes, collisions, eff, events)


def simulate_controlled_access(
    stations: list[str],
    queues: dict[str, int],
    mode: str = "token-passing",
) -> list[str]:
    """Simulate collision-free Controlled Access via Polling or Token Passing."""
    pending = dict(queues)
    events: list[str] = []
    mode_lower = mode.lower()
    round_num = 1

    while any(count > 0 for count in pending.values()):
        for st in stations:
            if mode_lower == "polling":
                events.append(f"Round {round_num}: Controller polls {st}")
            elif mode_lower == "token-passing":
                events.append(f"Round {round_num}: Token arrives at {st}")
            else:
                raise ValueError(f"Unsupported controlled access mode: {mode}")

            if pending.get(st, 0) > 0:
                pending[st] -= 1
                events.append(f"  -> {st} transmits 1 frame (remaining={pending[st]})")
        round_num += 1
    return events
