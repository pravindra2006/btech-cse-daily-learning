"""Network Devices & End-to-End Virtual Network Simulation:
Repeater (L1), Hub (L1), Switch (L2), Router with LPM + NAT (L3),
Gateway (L7/Protocol Translation), and Host Stack.
"""

from __future__ import annotations

import ipaddress
from dataclasses import dataclass, field

from .datalink import BROADCAST_MAC, normalize_mac
from .models import BitStream, Frame, Packet
from .network import ARPCache, DHCPServer, ICMPv4Message, NATTable


class Repeater:
    """Layer 1 device: regenerates attenuated bitstreams without inspecting MAC/IP."""

    def __init__(self, name: str) -> None:
        self.name = name

    def regenerate(self, stream: BitStream) -> tuple[BitStream, str]:
        cleaned = BitStream(bits=stream.bits, encoding=stream.encoding, attenuation_db=0.0)
        log = (
            f"[Repeater:{self.name}] Regenerated {len(stream.bits)} bits "
            f"(attenuation {stream.attenuation_db} dB -> 0.0 dB)"
        )
        return cleaned, log


class Hub:
    """Layer 1 multiport repeater: floods every frame to all ports except ingress."""

    def __init__(self, name: str, ports: list[str]) -> None:
        self.name = name
        self.ports = list(ports)

    def forward(self, ingress_port: str, frame: Frame) -> tuple[list[tuple[str, Frame]], str]:
        egress = [(p, frame) for p in self.ports if p != ingress_port]
        targets = [p for p, _ in egress]
        log = (
            f"[Hub:{self.name}] L1 flood from {ingress_port} -> ports {targets} "
            f"(single collision domain)"
        )
        return egress, log


class Switch:
    """Layer 2 switch: learns source MACs dynamically and forwards frames per-port."""

    def __init__(self, name: str, ports: list[str]) -> None:
        self.name = name
        self.ports = list(ports)
        self.mac_table: dict[str, str] = {}

    def forward(self, ingress_port: str, frame: Frame) -> tuple[list[tuple[str, Frame]], str]:
        src = normalize_mac(frame.src_mac)
        dst = normalize_mac(frame.dst_mac)
        learned_new = self.mac_table.get(src) != ingress_port
        self.mac_table[src] = ingress_port
        learn_note = f"learned {src}@{ingress_port}" if learned_new else f"known {src}@{ingress_port}"

        if dst == BROADCAST_MAC or dst not in self.mac_table:
            egress = [(p, frame) for p in self.ports if p != ingress_port]
            reason = "broadcast" if dst == BROADCAST_MAC else "unknown dst MAC"
            log = (
                f"[Switch:{self.name}] {learn_note}; {reason} -> flooded to {[p for p, _ in egress]}"
            )
            return egress, log

        out_port = self.mac_table[dst]
        if out_port == ingress_port:
            return [], f"[Switch:{self.name}] {learn_note}; filtered (same port {out_port})"
        log = f"[Switch:{self.name}] {learn_note}; unicast {dst} -> port {out_port}"
        return [(out_port, frame)], log


@dataclass(frozen=True)
class RouteEntry:
    """Routing table entry matched via Longest Prefix Match."""

    network_cidr: str
    interface: str
    next_hop: str | None = None  # None means directly connected


@dataclass
class Host:
    """Virtual network host with L2 MAC, L3 IP, ARP cache, and ICMP stack."""

    name: str
    mac: str
    ip: str | None = None
    subnet_mask: str | None = None
    gateway: str | None = None
    arp_cache: ARPCache = field(default_factory=ARPCache)

    def __post_init__(self) -> None:
        self.mac = normalize_mac(self.mac)

    def acquire_ip_via_dhcp(self, dhcp: DHCPServer) -> list[str]:
        """Run full DORA handshake against a DHCP server."""
        lease, trace = dhcp.run_dora(self.mac)
        self.ip = lease.ip
        self.subnet_mask = lease.subnet_mask
        self.gateway = lease.gateway
        return [f"[{self.name}] {line}" for line in trace]

    def is_same_subnet(self, target_ip: str) -> bool:
        if not self.ip or not self.subnet_mask:
            return False
        net = ipaddress.IPv4Network(f"{self.ip}/{self.subnet_mask}", strict=False)
        return ipaddress.IPv4Address(target_ip) in net


class Router:
    """Layer 3 router: Longest Prefix Match, TTL check, ICMP errors, and optional NAT."""

    def __init__(
        self,
        name: str,
        interfaces: dict[str, tuple[str, str]],
        nat_wan_interface: str | None = None,
    ) -> None:
        """interfaces maps iface_name -> (ip, mac)."""
        self.name = name
        self.interfaces = {k: (ip, normalize_mac(mac)) for k, (ip, mac) in interfaces.items()}
        self.routing_table: list[RouteEntry] = []
        self.arp_cache = ARPCache()
        self.nat: NATTable | None = (
            NATTable(interfaces[nat_wan_interface][0]) if nat_wan_interface else None
        )
        self.nat_wan_interface = nat_wan_interface

    def add_route(self, network_cidr: str, interface: str, next_hop: str | None = None) -> None:
        self.routing_table.append(RouteEntry(network_cidr, interface, next_hop))

    def lookup_route(self, dst_ip: str) -> RouteEntry | None:
        """Select matching route with the longest prefix length."""
        target = ipaddress.IPv4Address(dst_ip)
        best: RouteEntry | None = None
        best_prefix = -1
        for entry in self.routing_table:
            net = ipaddress.IPv4Network(entry.network_cidr, strict=False)
            if target in net and net.prefixlen > best_prefix:
                best = entry
                best_prefix = net.prefixlen
        return best

    def route_packet(
        self, ingress_iface: str, packet: Packet
    ) -> tuple[str | None, Packet, str]:
        """Decrement TTL, apply LPM, optionally translate NAT, and return (egress_iface, pkt, log)."""
        if packet.ttl <= 1:
            err_pkt = Packet(
                src_ip=self.interfaces[ingress_iface][0],
                dst_ip=packet.src_ip,
                ttl=64,
                payload=ICMPv4Message.time_exceeded(),
            )
            return ingress_iface, err_pkt, f"[Router:{self.name}] TTL expired -> sent ICMP Time Exceeded"

        route = self.lookup_route(packet.dst_ip)
        if not route:
            err_pkt = Packet(
                src_ip=self.interfaces[ingress_iface][0],
                dst_ip=packet.src_ip,
                ttl=64,
                payload=ICMPv4Message.dest_unreachable("No route to host"),
            )
            return None, err_pkt, f"[Router:{self.name}] No route for {packet.dst_ip} -> dropped"

        out_pkt = Packet(
            src_ip=packet.src_ip,
            dst_ip=packet.dst_ip,
            payload=packet.payload,
            ttl=packet.ttl - 1,
            protocol=packet.protocol,
            version=packet.version,
        )

        nat_note = ""
        if self.nat and route.interface == self.nat_wan_interface:
            src_addr = ipaddress.IPv4Address(packet.src_ip)
            if src_addr.is_private:
                ident = getattr(packet.payload, "identifier", 1001)
                entry = self.nat.translate_outbound(packet.src_ip, ident, packet.protocol)
                out_pkt.src_ip = entry.public_ip
                nat_note = f" | NAT {packet.src_ip}:{ident} -> {entry.public_ip}:{entry.public_port}"

        log = (
            f"[Router:{self.name}] LPM {packet.dst_ip} via {route.network_cidr} "
            f"out {route.interface} (TTL={out_pkt.ttl}){nat_note}"
        )
        return route.interface, out_pkt, log


class Gateway:
    """Layer 7 / Protocol Gateway translating between incompatible network stacks (e.g., IPv4 <-> IPv6)."""

    def __init__(self, name: str, v4_prefix: str = "203.0.113.0/24", v6_prefix: str = "64:ff9b::/96") -> None:
        self.name = name
        self.v4_prefix = v4_prefix
        self.v6_prefix = v6_prefix

    def translate_ipv4_to_ipv6(self, packet: Packet) -> tuple[Packet, str]:
        """NAT64-style IPv4-embedded IPv6 packet translation."""
        src_v6 = f"64:ff9b::{packet.src_ip}"
        dst_v6 = f"64:ff9b::{packet.dst_ip}"
        v6_pkt = Packet(
            src_ip=str(ipaddress.IPv6Address(src_v6)),
            dst_ip=str(ipaddress.IPv6Address(dst_v6)),
            payload=packet.payload,
            ttl=packet.ttl,
            protocol=packet.protocol,
            version=6,
        )
        log = f"[Gateway:{self.name}] Translated IPv4 ({packet.src_ip}->{packet.dst_ip}) to IPv6 ({v6_pkt.src_ip}->{v6_pkt.dst_ip})"
        return v6_pkt, log


def simulate_lan_to_wan_ping(
    src_host: Host,
    dst_host: Host,
    lan_switch: Switch,
    src_port: str,
    router_lan_port: str,
    router: Router,
    dhcp: DHCPServer,
    dst_ip_override: str | None = None,
) -> list[str]:
    """Trace an end-to-end flow: DHCP -> ARP -> Switch MAC Learning -> Router LPM+NAT -> ICMP Echo."""
    logs: list[str] = []

    if not src_host.ip:
        logs.extend(src_host.acquire_ip_via_dhcp(dhcp))

    target_ip = dst_ip_override or dst_host.ip
    if not target_ip:
        raise ValueError("Destination host has no IP address.")

    # Step 2: ARP resolution for default gateway (or direct host if same subnet)
    same_subnet = src_host.is_same_subnet(target_ip)
    next_hop_ip = target_ip if same_subnet else src_host.gateway
    assert next_hop_ip is not None

    if not src_host.arp_cache.resolve(next_hop_ip):
        arp_req = Frame(src_mac=src_host.mac, dst_mac=BROADCAST_MAC, payload=f"ARP Who has {next_hop_ip}?", ethertype="0x0806")
        _, sw_log = lan_switch.forward(src_port, arp_req)
        logs.append(f"[{src_host.name}] ARP Request (Broadcast) for {next_hop_ip}")
        logs.append(f"  {sw_log}")

        next_hop_mac = dst_host.mac if same_subnet else router.interfaces["lan0"][1]
        arp_rep = Frame(src_mac=next_hop_mac, dst_mac=src_host.mac, payload=f"ARP {next_hop_ip} is at {next_hop_mac}", ethertype="0x0806")
        ingress = "port-dst" if same_subnet else router_lan_port
        _, sw_rep_log = lan_switch.forward(ingress, arp_rep)
        src_host.arp_cache.update(next_hop_ip, next_hop_mac)
        logs.append(f"[ARP Reply] {next_hop_ip} is at {next_hop_mac} (cached on {src_host.name})")
        logs.append(f"  {sw_rep_log}")

    # Step 3: Build ICMP Echo Request Packet & L2 Frame
    icmp_req = ICMPv4Message.echo_request(identifier=4242, sequence=1)
    pkt = Packet(src_ip=src_host.ip, dst_ip=target_ip, payload=icmp_req, ttl=64, protocol="ICMPv4")
    dst_mac = src_host.arp_cache.resolve(next_hop_ip)
    assert dst_mac is not None
    frame = Frame(src_mac=src_host.mac, dst_mac=dst_mac, payload=pkt, ethertype="0x0800")

    _, sw_unicast_log = lan_switch.forward(src_port, frame)
    logs.append(f"[{src_host.name}] Sending ICMP Echo Request -> {target_ip}")
    logs.append(f"  {sw_unicast_log}")

    if not same_subnet:
        out_iface, routed_pkt, r_log = router.route_packet("lan0", pkt)
        logs.append(f"  {r_log}")
        if out_iface and routed_pkt.dst_ip == dst_host.ip:
            logs.append(f"[{dst_host.name}] Received ICMP Echo Request from {routed_pkt.src_ip} -> sending Echo Reply!")
    else:
        logs.append(f"[{dst_host.name}] Received local ICMP Echo Request from {pkt.src_ip} -> sending Echo Reply!")

    return logs
