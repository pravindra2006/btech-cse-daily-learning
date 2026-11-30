"""OSI & TCP/IP Reference Models, Service Types, and Protocol Data Units (PDUs)."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum, IntEnum
from typing import Any


class OSILayer(IntEnum):
    """Seven layers of the ISO-OSI reference model."""

    PHYSICAL = 1
    DATA_LINK = 2
    NETWORK = 3
    TRANSPORT = 4
    SESSION = 5
    PRESENTATION = 6
    APPLICATION = 7


class TCPIPLayer(IntEnum):
    """Four layers of the TCP/IP (DoD) model."""

    NETWORK_ACCESS = 1
    INTERNET = 2
    TRANSPORT = 3
    APPLICATION = 4


class ServiceType(str, Enum):
    """Communication service paradigms."""

    CONNECTION_ORIENTED = "connection-oriented"
    CONNECTIONLESS = "connectionless"


_OSI_TO_TCPIP_MAP: dict[OSILayer, TCPIPLayer] = {
    OSILayer.PHYSICAL: TCPIPLayer.NETWORK_ACCESS,
    OSILayer.DATA_LINK: TCPIPLayer.NETWORK_ACCESS,
    OSILayer.NETWORK: TCPIPLayer.INTERNET,
    OSILayer.TRANSPORT: TCPIPLayer.TRANSPORT,
    OSILayer.SESSION: TCPIPLayer.APPLICATION,
    OSILayer.PRESENTATION: TCPIPLayer.APPLICATION,
    OSILayer.APPLICATION: TCPIPLayer.APPLICATION,
}


def osi_to_tcpip(layer: OSILayer) -> TCPIPLayer:
    """Map an OSI layer to its corresponding TCP/IP layer."""
    return _OSI_TO_TCPIP_MAP[layer]


@dataclass
class Segment:
    """Layer 4 (Transport) Protocol Data Unit."""

    src_port: int
    dst_port: int
    payload: Any
    protocol: str = "TCP"
    seq_num: int = 0
    service_type: ServiceType = ServiceType.CONNECTION_ORIENTED


@dataclass
class Packet:
    """Layer 3 (Network) Protocol Data Unit."""

    src_ip: str
    dst_ip: str
    payload: Any
    ttl: int = 64
    protocol: str = "ICMPv4"
    version: int = 4


@dataclass
class Frame:
    """Layer 2 (Data Link) Protocol Data Unit."""

    src_mac: str
    dst_mac: str
    payload: Any
    ethertype: str = "0x0800"
    seq_num: int = 0
    is_ack: bool = False
    is_nak: bool = False
    crc: int = 0


@dataclass
class BitStream:
    """Layer 1 (Physical) bit representation."""

    bits: str
    encoding: str = "NRZ-L"
    attenuation_db: float = 0.0


@dataclass
class EncapsulationTrace:
    """Tracks top-down OSI encapsulation and bottom-up decapsulation."""

    steps: list[str] = field(default_factory=list)


def encapsulate_osi(
    application_data: str,
    src_ip: str,
    dst_ip: str,
    src_mac: str,
    dst_mac: str,
    src_port: int = 50000,
    dst_port: int = 80,
) -> tuple[Frame, EncapsulationTrace]:
    """Demonstrate top-down OSI encapsulation from L7 down to L1."""
    trace = EncapsulationTrace()
    trace.steps.append(f"L7-L5 (Application/Presentation/Session): Data='{application_data}'")

    segment = Segment(src_port=src_port, dst_port=dst_port, payload=application_data)
    trace.steps.append(f"L4 (Transport): Segment({segment.protocol} {src_port}->{dst_port})")

    packet = Packet(src_ip=src_ip, dst_ip=dst_ip, payload=segment, protocol="TCP")
    trace.steps.append(f"L3 (Network): Packet(IPv{packet.version} {src_ip}->{dst_ip}, TTL={packet.ttl})")

    frame = Frame(src_mac=src_mac, dst_mac=dst_mac, payload=packet)
    trace.steps.append(f"L2 (Data Link): Frame({src_mac}->{dst_mac}, EtherType={frame.ethertype})")

    raw_bits = "".join(f"{ord(ch):08b}" for ch in application_data[:8])
    trace.steps.append(f"L1 (Physical): BitStream(preview={raw_bits[:24]}..., encoding=Manchester)")
    return frame, trace
