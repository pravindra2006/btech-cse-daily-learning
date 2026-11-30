"""PyNetStack CLI Demo — Showcases OSI Layers 1–3, ARQ, MAC, IP/Subnetting, NAT, DHCP, and Devices."""

from __future__ import annotations

import argparse

from pynetstack.datalink import (
    bit_stuff,
    bit_unstuff,
    byte_stuff,
    byte_unstuff,
    compute_crc32,
    simulate_aloha,
    simulate_controlled_access,
    simulate_csma_cd,
    simulate_go_back_n,
    simulate_selective_repeat,
    simulate_stop_and_wait,
)
from pynetstack.devices import (
    Gateway,
    Host,
    Hub,
    Repeater,
    Router,
    Switch,
    simulate_lan_to_wan_ping,
)
from pynetstack.models import BitStream, Frame, OSILayer, encapsulate_osi, osi_to_tcpip
from pynetstack.network import (
    DHCPServer,
    analyze_cidr,
    classify_ipv4,
    flsm_subnet,
    inspect_ipv6,
    vlsm_subnet,
)
from pynetstack.physical import (
    DuplexMode,
    VirtualLink,
    build_topology,
    cdma_decode,
    cdma_encode,
    compare_switching,
    decode_manchester,
    encode_manchester,
    fdm_allocate_bands,
    modulate_signal,
    tdm_demultiplex,
    tdm_multiplex,
    text_to_bits,
)


def _header(title: str) -> None:
    print(f"\n{'=' * 72}\n{title}\n{'=' * 72}")


def demo_l1() -> None:
    _header("1. OSI / TCP-IP Models & Physical Layer")
    print("OSI -> TCP/IP mapping:")
    for layer in OSILayer:
        print(f"  OSI L{layer.value} ({layer.name:<12}) -> TCP/IP {osi_to_tcpip(layer).name}")

    _, trace = encapsulate_osi(
        "HELLO_CN", "192.168.1.10", "93.184.216.34", "AA:BB:CC:11:22:01", "AA:BB:CC:11:22:FF"
    )
    print("\nTop-Down Encapsulation:")
    for step in trace.steps:
        print(f"  {step}")

    bits = text_to_bits("Hi")
    manchester = encode_manchester(bits)
    decoded = decode_manchester(manchester)
    print(f"\nData Representation ('Hi' -> {bits}):")
    print(f"  Manchester samples (first 8): {manchester[:8]} | decoded_ok={decoded == bits}")
    print(f"  ASK samples (4 bits '1010'): {modulate_signal('1010', 'ASK', samples_per_bit=4)[:8]}")

    tdm = tdm_multiplex([["A1", "A2"], ["B1", "B2"], ["C1"]])
    print(f"  TDM Multiplexed: {tdm} -> Demux: {tdm_demultiplex(tdm, 3)}")
    print(f"  FDM Bands: {fdm_allocate_bands(['CH1', 'CH2'], 10.0, 2.0, 0.5)}")

    walsh = [[1, 1, 1, 1], [1, -1, 1, -1]]
    cdma_sig = cdma_encode([1, 0], walsh)
    print(f"  CDMA Combined={cdma_sig} -> Decoded=[{cdma_decode(cdma_sig, walsh[0])}, {cdma_decode(cdma_sig, walsh[1])}]")

    circuit, packet = compare_switching(100_000, 10_000, 1_000_000, hops=4, hop_propagation_ms=5.0)
    print(f"  Switching: {circuit.technique}={circuit.total_ms}ms vs {packet.technique}={packet.total_ms}ms")

    mesh = build_topology("mesh", ["N1", "N2", "N3", "N4"])
    print(f"  Topology: {mesh.name} ({mesh.nodes} nodes, {mesh.links} links, SPOF={mesh.single_point_of_failure})")

    simplex = VirtualLink("SimplexLink", duplex=DuplexMode.SIMPLEX)
    print(f"  Simplex A->B ok={simplex.transmit('x', 'A->B')[0]}, B->A ok={simplex.transmit('x', 'B->A')[0]}")


def demo_arq() -> None:
    _header("2. Data Link Layer: Framing, CRC-32 & Sliding Window ARQ")
    raw = b"A~B}C"
    stuffed = byte_stuff(raw)
    print(f"Byte Stuffing: {raw!r} -> {stuffed!r} -> {byte_unstuff(stuffed)!r}")

    bit_payload = "01111110111110"
    b_stuffed = bit_stuff(bit_payload)
    print(f"Bit Stuffing:  {bit_payload} -> {b_stuffed} -> {bit_unstuff(b_stuffed)}")
    print(f"CRC-32('PyNetStack'): 0x{compute_crc32(b'PyNetStack'):08X}")

    print("\nARQ Comparison (12 frames, 25% drop rate):")
    for res in (
        simulate_stop_and_wait(12, drop_rate=0.25, seed=7),
        simulate_go_back_n(12, window_size=4, drop_rate=0.25, seed=7),
        simulate_selective_repeat(12, window_size=4, drop_rate=0.25, seed=7),
    ):
        print(
            f"  {res.protocol:<21} | tx={res.transmissions:2d} | retx={res.retransmissions:2d} "
            f"| eff={res.efficiency:.3f}"
        )


def demo_mac() -> None:
    _header("3. Medium Access Control (MAC): Random & Controlled Access")
    pure = simulate_aloha(stations=6, slots=100, tx_prob=0.15, slotted=False, seed=11)
    slotted = simulate_aloha(stations=6, slots=100, tx_prob=0.15, slotted=True, seed=11)
    csma = simulate_csma_cd(stations=5, frames_per_station=3, seed=11)
    for res in (pure, slotted, csma):
        print(
            f"  {res.protocol:<14} | attempts={res.attempts:3d} | ok={res.successes:2d} "
            f"| collisions={res.collisions:2d} | eff={res.efficiency:.3f}"
        )

    ctrl = simulate_controlled_access(["PC1", "PC2", "PC3"], {"PC1": 1, "PC2": 0, "PC3": 1}, mode="token-passing")
    print("  Controlled Access (Token Passing):")
    for line in ctrl:
        print(f"    {line}")


def demo_l3() -> None:
    _header("4. Network Layer: IPv4 Classful/CIDR, FLSM/VLSM & IPv6")
    c = classify_ipv4("172.16.40.5")
    print(f"Classful: {c.ip} -> Class {c.ip_class}, Default Mask {c.default_mask}, Private={c.is_private}")

    cidr = analyze_cidr("192.168.10.77/26")
    print(
        f"CIDR {cidr.cidr}: Net={cidr.network_id}, Mask={cidr.subnet_mask}, "
        f"Range={cidr.first_usable}-{cidr.last_usable}, Bcast={cidr.broadcast_ip} ({cidr.usable_hosts} hosts)"
    )

    print("FLSM (192.168.1.0/24 -> 4 subnets):")
    for s in flsm_subnet("192.168.1.0/24", 4):
        print(f"  {s.cidr} (usable {s.usable_hosts})")

    print("VLSM (192.168.2.0/24 for [50, 20, 10] hosts):")
    for s in vlsm_subnet("192.168.2.0/24", [50, 20, 10]):
        print(f"  {s.cidr} -> {s.first_usable}..{s.last_usable} ({s.usable_hosts} usable)")

    v6 = inspect_ipv6("2001:0db8:0000:0000:0000:ff00:0042:8329")
    print(f"IPv6: {v6.compressed} | expanded={v6.expanded} | type={v6.address_type}")


def demo_ping() -> None:
    _header("5. End-to-End Devices: Repeater, Hub, Switch, Router (LPM+NAT), Gateway & Ping")
    rep = Repeater("RPT-1")
    _, rpt_log = rep.regenerate(BitStream("10101100", attenuation_db=14.2))
    print(f"  {rpt_log}")

    hub = Hub("HUB-1", ["p1", "p2", "p3"])
    _, hub_log = hub.forward("p1", Frame("AA:AA:AA:00:00:01", "AA:AA:AA:00:00:02", "msg"))
    print(f"  {hub_log}")

    dhcp = DHCPServer("192.168.10.0/24", gateway="192.168.10.1")
    switch = Switch("SW-1", ["p1", "p2", "p-rtr"])
    router = Router(
        "RTR-EDGE",
        interfaces={"lan0": ("192.168.10.1", "00:11:22:33:44:01"), "wan0": ("203.0.113.10", "00:11:22:33:44:02")},
        nat_wan_interface="wan0",
    )
    router.add_route("192.168.10.0/24", "lan0")
    router.add_route("0.0.0.0/0", "wan0", next_hop="203.0.113.1")
    router.add_route("198.51.100.0/24", "wan0", next_hop="203.0.113.1")

    pc1 = Host(name="PC-1", mac="AA:BB:CC:00:00:11")
    server = Host(name="WEB-SRV", mac="DD:EE:FF:00:00:99", ip="198.51.100.25", subnet_mask="255.255.255.0")

    print("\nEnd-to-End Flow (DHCP -> ARP -> Switch -> Router LPM+NAT -> Ping):")
    for line in simulate_lan_to_wan_ping(pc1, server, switch, "p1", "p-rtr", router, dhcp):
        print(f"  {line}")

    gw = Gateway("GW-NAT64")
    _, gw_log = gw.translate_ipv4_to_ipv6(
        router.route_packet("lan0", __import__("pynetstack.models", fromlist=["Packet"]).Packet("192.168.10.2", "198.51.100.25", "hello"))[1]
    )
    print(f"\n  {gw_log}")


def main() -> None:
    parser = argparse.ArgumentParser(description="PyNetStack CLI Demo")
    parser.add_argument(
        "--section",
        choices=["all", "l1", "arq", "mac", "l3", "ping"],
        default="all",
        help="Select which networking lab section to run",
    )
    args = parser.parse_args()

    sections = {
        "l1": demo_l1,
        "arq": demo_arq,
        "mac": demo_mac,
        "l3": demo_l3,
        "ping": demo_ping,
    }
    if args.section == "all":
        for fn in sections.values():
            fn()
    else:
        sections[args.section]()


if __name__ == "__main__":
    main()
