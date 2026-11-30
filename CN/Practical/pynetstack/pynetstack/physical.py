"""Physical Layer primitives: Data representation, Duplex, Modulation,
Multiplexing, Circuit vs Packet switching, Transmission Media, and Topologies.
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass
from enum import Enum


class DuplexMode(str, Enum):
    """Transmission direction modes."""

    SIMPLEX = "simplex"
    HALF_DUPLEX = "half-duplex"
    FULL_DUPLEX = "full-duplex"


class TransmissionMedia(str, Enum):
    """Guided and unguided physical transmission media."""

    TWISTED_PAIR = "twisted-pair"
    COAXIAL = "coaxial"
    FIBER_OPTIC = "fiber-optic"
    WIRELESS = "wireless"


MEDIA_SPECS: dict[TransmissionMedia, dict[str, str | float]] = {
    TransmissionMedia.TWISTED_PAIR: {
        "category": "Guided",
        "max_bandwidth_mbps": 10000.0,
        "attenuation_db_per_100m": 20.0,
        "noise_immunity": "Medium (UTP/STP)",
    },
    TransmissionMedia.COAXIAL: {
        "category": "Guided",
        "max_bandwidth_mbps": 1000.0,
        "attenuation_db_per_100m": 12.0,
        "noise_immunity": "High",
    },
    TransmissionMedia.FIBER_OPTIC: {
        "category": "Guided",
        "max_bandwidth_mbps": 100000.0,
        "attenuation_db_per_100m": 0.03,
        "noise_immunity": "Very High (immune to EMI)",
    },
    TransmissionMedia.WIRELESS: {
        "category": "Unguided",
        "max_bandwidth_mbps": 2400.0,
        "attenuation_db_per_100m": 45.0,
        "noise_immunity": "Low",
    },
}


# ---------------------------------------------------------------------------
# Data Representation & Line Coding
# ---------------------------------------------------------------------------


def text_to_bits(text: str) -> str:
    """Convert ASCII/UTF-8 text into a binary bitstring."""
    return "".join(f"{byte:08b}" for byte in text.encode("utf-8"))


def bits_to_text(bits: str) -> str:
    """Convert a multiple-of-8 binary bitstring back into UTF-8 text."""
    if len(bits) % 8 != 0:
        raise ValueError("Bitstring length must be a multiple of 8.")
    data = bytes(int(bits[i : i + 8], 2) for i in range(0, len(bits), 8))
    return data.decode("utf-8")


def encode_nrz_l(bits: str) -> list[int]:
    """NRZ-L encoding: '1' -> +1V, '0' -> -1V."""
    return [1 if b == "1" else -1 for b in bits]


def encode_manchester(bits: str) -> list[int]:
    """IEEE 802.3 Manchester encoding: '0' -> (+1, -1), '1' -> (-1, +1)."""
    signal: list[int] = []
    for b in bits:
        if b == "0":
            signal.extend([1, -1])
        elif b == "1":
            signal.extend([-1, 1])
        else:
            raise ValueError(f"Invalid bit: {b!r}")
    return signal


def decode_manchester(signal: list[int]) -> str:
    """Decode IEEE 802.3 Manchester signal pairs back to bits."""
    if len(signal) % 2 != 0:
        raise ValueError("Manchester signal length must be even.")
    out: list[str] = []
    for i in range(0, len(signal), 2):
        pair = (signal[i], signal[i + 1])
        if pair == (1, -1):
            out.append("0")
        elif pair == (-1, 1):
            out.append("1")
        else:
            raise ValueError(f"Invalid Manchester transition pair: {pair}")
    return "".join(out)


# ---------------------------------------------------------------------------
# Modulation (Digital-to-Analog: ASK, FSK, PSK)
# ---------------------------------------------------------------------------


def modulate_signal(bits: str, scheme: str = "ASK", samples_per_bit: int = 8) -> list[float]:
    """Generate discrete carrier samples for ASK, FSK, or BPSK modulation."""
    scheme_upper = scheme.upper()
    samples: list[float] = []
    for b in bits:
        bit_val = int(b)
        for s in range(samples_per_bit):
            t = s / samples_per_bit
            if scheme_upper == "ASK":
                amp = 1.0 if bit_val == 1 else 0.2
                samples.append(round(amp * math.sin(2 * math.pi * t), 4))
            elif scheme_upper == "FSK":
                freq = 2.0 if bit_val == 1 else 1.0
                samples.append(round(math.sin(2 * math.pi * freq * t), 4))
            elif scheme_upper in ("PSK", "BPSK"):
                phase = 0.0 if bit_val == 1 else math.pi
                samples.append(round(math.sin(2 * math.pi * t + phase), 4))
            else:
                raise ValueError(f"Unsupported modulation scheme: {scheme}")
    return samples


# ---------------------------------------------------------------------------
# Multiplexing (FDM, TDM, CDMA)
# ---------------------------------------------------------------------------


def tdm_multiplex(streams: list[list[str]], slot_size: int = 1) -> list[str]:
    """Synchronous Time-Division Multiplexing across N input streams."""
    if not streams:
        return []
    max_len = max(len(s) for s in streams)
    frame: list[str] = []
    for idx in range(0, max_len, slot_size):
        for stream in streams:
            chunk = stream[idx : idx + slot_size]
            while len(chunk) < slot_size:
                chunk.append("_")  # idle slot padding
            frame.extend(chunk)
    return frame


def tdm_demultiplex(multiplexed: list[str], num_streams: int, slot_size: int = 1) -> list[list[str]]:
    """Demultiplex a synchronous TDM stream back into individual streams."""
    streams: list[list[str]] = [[] for _ in range(num_streams)]
    round_size = num_streams * slot_size
    for base in range(0, len(multiplexed), round_size):
        for s_idx in range(num_streams):
            start = base + s_idx * slot_size
            chunk = [item for item in multiplexed[start : start + slot_size] if item != "_"]
            streams[s_idx].extend(chunk)
    return streams


def fdm_allocate_bands(
    channels: list[str], base_freq_mhz: float, channel_bw_mhz: float, guard_band_mhz: float
) -> dict[str, tuple[float, float]]:
    """Allocate non-overlapping frequency bands with guard bands for FDM."""
    allocation: dict[str, tuple[float, float]] = {}
    cursor = base_freq_mhz
    for name in channels:
        start = round(cursor, 4)
        end = round(cursor + channel_bw_mhz, 4)
        allocation[name] = (start, end)
        cursor = end + guard_band_mhz
    return allocation


def cdma_encode(bits_per_station: list[int], codes: list[list[int]]) -> list[int]:
    """Encode station bits (+1 for '1', -1 for '0') using orthogonal Walsh codes."""
    if len(bits_per_station) != len(codes):
        raise ValueError("Each station needs one orthogonal code.")
    code_len = len(codes[0])
    combined = [0] * code_len
    for bit, code in zip(bits_per_station, codes):
        polar = 1 if bit == 1 else -1
        for i in range(code_len):
            combined[i] += polar * code[i]
    return combined


def cdma_decode(combined_signal: list[int], station_code: list[int]) -> int:
    """Recover a station's bit (1 or 0) via inner product with its Walsh code."""
    inner = sum(s * c for s, c in zip(combined_signal, station_code))
    return 1 if inner > 0 else 0


# ---------------------------------------------------------------------------
# Circuit Switching vs Packet Switching Comparison
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class SwitchingMetrics:
    """End-to-end latency breakdown (in milliseconds)."""

    technique: str
    setup_ms: float
    transmission_ms: float
    propagation_ms: float
    queuing_ms: float

    @property
    def total_ms(self) -> float:
        return round(self.setup_ms + self.transmission_ms + self.propagation_ms + self.queuing_ms, 3)


def compare_switching(
    message_bits: int,
    packet_bits: int,
    bandwidth_bps: float,
    hops: int,
    hop_propagation_ms: float,
    circuit_setup_ms: float = 25.0,
    per_hop_queuing_ms: float = 1.5,
) -> tuple[SwitchingMetrics, SwitchingMetrics]:
    """Compare Circuit Switching vs Packet Switching end-to-end delay."""
    circuit_tx_ms = (message_bits / bandwidth_bps) * 1000.0
    circuit = SwitchingMetrics(
        technique="Circuit Switching",
        setup_ms=circuit_setup_ms,
        transmission_ms=round(circuit_tx_ms, 3),
        propagation_ms=round(hops * hop_propagation_ms, 3),
        queuing_ms=0.0,
    )

    num_packets = math.ceil(message_bits / packet_bits)
    pkt_tx_ms = (packet_bits / bandwidth_bps) * 1000.0
    # Store-and-forward pipelined packet transmission across `hops` links
    total_pkt_tx_ms = (num_packets + hops - 1) * pkt_tx_ms
    packet = SwitchingMetrics(
        technique="Packet Switching",
        setup_ms=0.0,
        transmission_ms=round(total_pkt_tx_ms, 3),
        propagation_ms=round(hops * hop_propagation_ms, 3),
        queuing_ms=round(hops * per_hop_queuing_ms, 3),
    )
    return circuit, packet


# ---------------------------------------------------------------------------
# Topologies & Virtual Physical Link
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class TopologySummary:
    """Properties of a physical/logical network topology."""

    name: str
    nodes: int
    links: int
    edges: list[tuple[str, str]]
    single_point_of_failure: bool


def build_topology(kind: str, nodes: list[str]) -> TopologySummary:
    """Construct star, bus, ring, or mesh topology edges and link metrics."""
    n = len(nodes)
    if n < 2:
        raise ValueError("Topology requires at least 2 nodes.")
    k = kind.lower()
    if k == "star":
        hub = "CENTER"
        edges = [(hub, node) for node in nodes]
        return TopologySummary("Star", n, len(edges), edges, single_point_of_failure=True)
    if k == "bus":
        edges = [("BACKBONE", node) for node in nodes]
        return TopologySummary("Bus", n, 1, edges, single_point_of_failure=True)
    if k == "ring":
        edges = [(nodes[i], nodes[(i + 1) % n]) for i in range(n)]
        return TopologySummary("Ring", n, len(edges), edges, single_point_of_failure=True)
    if k == "mesh":
        edges = [(nodes[i], nodes[j]) for i in range(n) for j in range(i + 1, n)]
        return TopologySummary("Full Mesh", n, len(edges), edges, single_point_of_failure=False)
    raise ValueError(f"Unknown topology: {kind}")


class VirtualLink:
    """Simulates a physical medium connecting two endpoints with duplex, latency, and loss."""

    def __init__(
        self,
        name: str,
        duplex: DuplexMode = DuplexMode.FULL_DUPLEX,
        media: TransmissionMedia = TransmissionMedia.TWISTED_PAIR,
        latency_ms: float = 2.0,
        drop_rate: float = 0.0,
        seed: int | None = None,
    ) -> None:
        self.name = name
        self.duplex = duplex
        self.media = media
        self.latency_ms = latency_ms
        self.drop_rate = drop_rate
        self._rng = random.Random(seed)
        self._busy_direction: str | None = None

    def can_transmit(self, direction: str) -> bool:
        """Check whether transmission is permitted under the link's duplex mode."""
        if self.duplex == DuplexMode.SIMPLEX:
            return direction == "A->B"
        if self.duplex == DuplexMode.HALF_DUPLEX:
            return self._busy_direction is None or self._busy_direction == direction
        return True

    def acquire_half_duplex(self, direction: str) -> bool:
        if not self.can_transmit(direction):
            return False
        if self.duplex == DuplexMode.HALF_DUPLEX:
            self._busy_direction = direction
        return True

    def release_half_duplex(self) -> None:
        self._busy_direction = None

    def transmit(self, payload: object, direction: str = "A->B") -> tuple[bool, object | None]:
        """Deliver payload unless blocked by duplex rules or dropped by channel noise."""
        if not self.can_transmit(direction):
            return False, None
        if self.drop_rate > 0.0 and self._rng.random() < self.drop_rate:
            return False, None
        return True, payload
