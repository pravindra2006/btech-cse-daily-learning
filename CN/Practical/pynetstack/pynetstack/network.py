"""Network Layer protocols & addressing:
IPv4 Classful & Classless (CIDR), FLSM/VLSM Subnetting, NAT (PAT),
ICMPv4, ARP, RARP, BOOTP, DHCP (DORA), and IPv6 addressing.
"""

from __future__ import annotations

import ipaddress
import math
from dataclasses import dataclass, field


# ---------------------------------------------------------------------------
# IPv4 Addressing: Classful, Classless (CIDR), Subnetting (FLSM & VLSM)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class ClassfulInfo:
    """Classful IPv4 breakdown."""

    ip: str
    ip_class: str
    default_mask: str
    default_prefix: int
    is_private: bool
    note: str


def classify_ipv4(ip: str) -> ClassfulInfo:
    """Determine Classful IPv4 class (A–E), default mask, and private status."""
    addr = ipaddress.IPv4Address(ip)
    first_octet = int(ip.split(".")[0])

    if 0 <= first_octet <= 127:
        ip_class, mask, prefix = "A", "255.0.0.0", 8
        note = "Loopback (127.0.0.0/8)" if first_octet == 127 else "Large networks"
    elif 128 <= first_octet <= 191:
        ip_class, mask, prefix = "B", "255.255.0.0", 16
        note = "Medium-to-large networks"
    elif 192 <= first_octet <= 223:
        ip_class, mask, prefix = "C", "255.255.255.0", 24
        note = "Small LANs"
    elif 224 <= first_octet <= 239:
        ip_class, mask, prefix = "D", "N/A", 0
        note = "Multicast"
    else:
        ip_class, mask, prefix = "E", "N/A", 0
        note = "Experimental / Reserved"

    return ClassfulInfo(
        ip=str(addr),
        ip_class=ip_class,
        default_mask=mask,
        default_prefix=prefix,
        is_private=addr.is_private,
        note=note,
    )


@dataclass(frozen=True)
class SubnetDetails:
    """Detailed CIDR / Subnetting breakdown."""

    cidr: str
    network_id: str
    broadcast_ip: str
    subnet_mask: str
    wildcard_mask: str
    first_usable: str
    last_usable: str
    usable_hosts: int


def analyze_cidr(cidr: str) -> SubnetDetails:
    """Analyze an IPv4 CIDR block (e.g., '192.168.10.25/26')."""
    net = ipaddress.IPv4Network(cidr, strict=False)
    total = net.num_addresses
    if net.prefixlen == 32:
        first_usable = last_usable = str(net.network_address)
        usable = 1
    elif net.prefixlen == 31:
        first_usable = str(net.network_address)
        last_usable = str(net.broadcast_address)
        usable = 2
    else:
        first_usable = str(net.network_address + 1)
        last_usable = str(net.broadcast_address - 1)
        usable = max(total - 2, 0)

    wildcard_int = (~int(net.netmask)) & 0xFFFFFFFF
    wildcard = str(ipaddress.IPv4Address(wildcard_int))

    return SubnetDetails(
        cidr=str(net),
        network_id=str(net.network_address),
        broadcast_ip=str(net.broadcast_address),
        subnet_mask=str(net.netmask),
        wildcard_mask=wildcard,
        first_usable=first_usable,
        last_usable=last_usable,
        usable_hosts=usable,
    )


def flsm_subnet(base_cidr: str, num_subnets: int) -> list[SubnetDetails]:
    """Fixed-Length Subnet Masking: split a base network into >= num_subnets equal subnets."""
    if num_subnets < 1:
        raise ValueError("num_subnets must be >= 1.")
    net = ipaddress.IPv4Network(base_cidr, strict=False)
    extra_bits = math.ceil(math.log2(num_subnets))
    new_prefix = net.prefixlen + extra_bits
    if new_prefix > 30:
        raise ValueError("Not enough host bits to create requested usable subnets.")
    subnets = list(net.subnets(new_prefix=new_prefix))[:num_subnets]
    return [analyze_cidr(str(s)) for s in subnets]


def vlsm_subnet(base_cidr: str, host_requirements: list[int]) -> list[SubnetDetails]:
    """Variable-Length Subnet Masking: allocate smallest fitting subnets (largest-first)."""
    base = ipaddress.IPv4Network(base_cidr, strict=False)
    cursor = int(base.network_address)
    end_limit = int(base.broadcast_address)
    allocated: list[SubnetDetails] = []

    for req in sorted(host_requirements, reverse=True):
        if req < 1:
            raise ValueError("Host requirement must be >= 1.")
        host_bits = math.ceil(math.log2(req + 2))
        prefix = 32 - host_bits
        block_size = 2**host_bits
        if cursor % block_size != 0:
            cursor = ((cursor // block_size) + 1) * block_size
        if cursor + block_size - 1 > end_limit:
            raise ValueError(f"Base block {base_cidr} exhausted while allocating {req} hosts.")
        subnet_cidr = f"{ipaddress.IPv4Address(cursor)}/{prefix}"
        allocated.append(analyze_cidr(subnet_cidr))
        cursor += block_size

    return allocated


# ---------------------------------------------------------------------------
# IPv6 Addressing: Compression, Expansion, Classification
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class IPv6Info:
    """IPv6 formatting and scope classification."""

    compressed: str
    expanded: str
    address_type: str


def inspect_ipv6(addr: str) -> IPv6Info:
    """Compress, fully expand (32 hex digits), and classify an IPv6 address."""
    v6 = ipaddress.IPv6Address(addr)
    if v6.is_loopback:
        kind = "Loopback (::1)"
    elif v6.is_unspecified:
        kind = "Unspecified (::)"
    elif v6.is_multicast:
        kind = "Multicast (ff00::/8)"
    elif v6.is_link_local:
        kind = "Link-Local Unicast (fe80::/10)"
    elif v6 in ipaddress.IPv6Network("2001:db8::/32"):
        kind = "Documentation Prefix (2001:db8::/32)"
    elif v6 in ipaddress.IPv6Network("fc00::/7"):
        kind = "Unique Local Unicast (fc00::/7)"
    elif v6 in ipaddress.IPv6Network("2000::/3"):
        kind = "Global Unicast (2000::/3)"
    else:
        kind = "Reserved / Special"

    return IPv6Info(compressed=v6.compressed, expanded=v6.exploded, address_type=kind)


# ---------------------------------------------------------------------------
# NAT (PAT / NAPT Translation Table)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class NATEntry:
    """Single NAT/PAT translation mapping."""

    private_ip: str
    private_port: int
    public_ip: str
    public_port: int
    protocol: str = "ICMP"


class NATTable:
    """Port Address Translation (PAT / NAPT) table on a border router."""

    def __init__(self, public_ip: str, start_port: int = 10000) -> None:
        self.public_ip = public_ip
        self._next_port = start_port
        self._outbound: dict[tuple[str, int, str], NATEntry] = {}
        self._inbound: dict[tuple[int, str], NATEntry] = {}

    def translate_outbound(self, private_ip: str, private_port: int, protocol: str = "TCP") -> NATEntry:
        """Map (private_ip, private_port) -> (public_ip, public_port)."""
        key = (private_ip, private_port, protocol)
        if key in self._outbound:
            return self._outbound[key]
        pub_port = self._next_port
        self._next_port += 1
        entry = NATEntry(private_ip, private_port, self.public_ip, pub_port, protocol)
        self._outbound[key] = entry
        self._inbound[(pub_port, protocol)] = entry
        return entry

    def translate_inbound(self, public_port: int, protocol: str = "TCP") -> NATEntry | None:
        """Reverse lookup from public port back to internal private endpoint."""
        return self._inbound.get((public_port, protocol))

    def entries(self) -> list[NATEntry]:
        return list(self._outbound.values())


# ---------------------------------------------------------------------------
# ARP, RARP, BOOTP, DHCP (DORA), and ICMPv4
# ---------------------------------------------------------------------------


class ARPCache:
    """Address Resolution Protocol (IPv4 -> MAC) table."""

    def __init__(self) -> None:
        self._table: dict[str, str] = {}

    def resolve(self, ip: str) -> str | None:
        return self._table.get(ip)

    def update(self, ip: str, mac: str) -> None:
        self._table[ip] = mac

    def dump(self) -> dict[str, str]:
        return dict(self._table)


class RARPServer:
    """Reverse ARP / BOOTP static MAC -> IP mapping."""

    def __init__(self) -> None:
        self._mac_to_ip: dict[str, str] = {}

    def register(self, mac: str, ip: str) -> None:
        self._mac_to_ip[mac.upper()] = ip

    def lookup(self, mac: str) -> str | None:
        return self._mac_to_ip.get(mac.upper())


@dataclass(frozen=True)
class DHCPLease:
    """IP configuration assigned via DHCP DORA or BOOTP."""

    mac: str
    ip: str
    subnet_mask: str
    gateway: str
    dns: str
    lease_seconds: int = 86400
    source: str = "DHCP"


class DHCPServer:
    """Simulates DHCP (Discover -> Offer -> Request -> Ack) + BOOTP static bindings."""

    def __init__(
        self,
        pool_cidr: str,
        gateway: str,
        dns: str = "8.8.8.8",
        static_bootp: dict[str, str] | None = None,
    ) -> None:
        net = ipaddress.IPv4Network(pool_cidr, strict=False)
        self.subnet_mask = str(net.netmask)
        self.gateway = gateway
        self.dns = dns
        self._static_bootp = {k.upper(): v for k, v in (static_bootp or {}).items()}
        self._available = [
            str(ip) for ip in net.hosts() if str(ip) != gateway and str(ip) not in self._static_bootp.values()
        ]
        self._offered: dict[str, str] = {}
        self.leases: dict[str, DHCPLease] = {}

    def discover(self, mac: str) -> tuple[str, list[str]]:
        """Handle DHCP DISCOVER and return offered IP + trace."""
        mac = mac.upper()
        trace = [f"DHCP DISCOVER (Broadcast) from MAC {mac}"]
        if mac in self.leases:
            ip = self.leases[mac].ip
        elif mac in self._static_bootp:
            ip = self._static_bootp[mac]
        else:
            if not self._available:
                raise RuntimeError("DHCP address pool exhausted.")
            ip = self._available.pop(0)
        self._offered[mac] = ip
        trace.append(f"DHCP OFFER -> {ip} (mask {self.subnet_mask}, gw {self.gateway})")
        return ip, trace

    def request(self, mac: str, requested_ip: str) -> tuple[DHCPLease, list[str]]:
        """Handle DHCP REQUEST and finalize with DHCP ACK."""
        mac = mac.upper()
        trace = [f"DHCP REQUEST from MAC {mac} for {requested_ip}"]
        if self._offered.get(mac) != requested_ip and self.leases.get(mac, DHCPLease("", "", "", "", "")).ip != requested_ip:
            raise ValueError(f"Requested IP {requested_ip} was not offered to {mac}.")
        lease = DHCPLease(
            mac=mac,
            ip=requested_ip,
            subnet_mask=self.subnet_mask,
            gateway=self.gateway,
            dns=self.dns,
        )
        self.leases[mac] = lease
        trace.append(f"DHCP ACK -> {requested_ip} leased to {mac} (TTL=86400s)")
        return lease, trace

    def run_dora(self, mac: str) -> tuple[DHCPLease, list[str]]:
        """Execute full 4-step DHCP DORA handshake."""
        offered_ip, t1 = self.discover(mac)
        lease, t2 = self.request(mac, offered_ip)
        return lease, t1 + t2

    def bootp_reply(self, mac: str) -> DHCPLease | None:
        """BOOTP single-round static MAC->IP lookup."""
        ip = self._static_bootp.get(mac.upper())
        if not ip:
            return None
        return DHCPLease(mac.upper(), ip, self.subnet_mask, self.gateway, self.dns, source="BOOTP")


@dataclass(frozen=True)
class ICMPv4Message:
    """ICMPv4 control/diagnostic message (Type 8 Echo Req, Type 0 Reply, Type 11 TTL Exceeded)."""

    icmp_type: int
    code: int
    description: str
    identifier: int = 1
    sequence: int = 1
    payload: str = "ping"

    @classmethod
    def echo_request(cls, identifier: int = 1001, sequence: int = 1) -> "ICMPv4Message":
        return cls(8, 0, "Echo Request", identifier=identifier, sequence=sequence)

    @classmethod
    def echo_reply(cls, identifier: int = 1001, sequence: int = 1) -> "ICMPv4Message":
        return cls(0, 0, "Echo Reply", identifier=identifier, sequence=sequence)

    @classmethod
    def time_exceeded(cls) -> "ICMPv4Message":
        return cls(11, 0, "Time Exceeded (TTL=0)", identifier=0, sequence=0, payload="")

    @classmethod
    def dest_unreachable(cls, reason: str = "Host Unreachable") -> "ICMPv4Message":
        return cls(3, 1, f"Destination Unreachable: {reason}", identifier=0, sequence=0, payload="")
