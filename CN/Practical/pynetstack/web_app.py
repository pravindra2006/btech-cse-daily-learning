"""Lightweight stdlib Web Server & JSON API for PyNetStack interactive dashboard."""

from __future__ import annotations

import argparse
import json
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any

from pynetstack.datalink import (
    bit_stuff,
    byte_stuff,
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
from pynetstack.models import BitStream, Frame, OSILayer, Packet, encapsulate_osi, osi_to_tcpip
from pynetstack.network import (
    DHCPServer,
    analyze_cidr,
    classify_ipv4,
    flsm_subnet,
    inspect_ipv6,
    vlsm_subnet,
)
from pynetstack.physical import (
    build_topology,
    compare_switching,
    encode_manchester,
    encode_nrz_l,
    modulate_signal,
    text_to_bits,
)

WEB_DIR = Path(__file__).resolve().parent / "web"


def handle_api_request(path: str, payload: dict[str, Any]) -> tuple[int, dict[str, Any]]:
    """Dispatch JSON API calls to the underlying PyNetStack Python modules."""
    try:
        if path == "/api/health":
            return 200, {"status": "ok", "service": "PyNetStack"}

        if path == "/api/l1":
            text = str(payload.get("text", "Hi"))[:24] or "Hi"
            scheme = str(payload.get("modulation", "ASK"))
            topology = str(payload.get("topology", "mesh"))
            nodes = int(payload.get("nodes", 4))
            msg_bits = int(payload.get("message_bits", 100000))
            hops = int(payload.get("hops", 4))

            bits = text_to_bits(text)
            nrz = encode_nrz_l(bits[:16])
            manchester = encode_manchester(bits[:16])
            mod_samples = modulate_signal(bits[:6], scheme=scheme, samples_per_bit=8)
            circuit, packet = compare_switching(msg_bits, 10000, 1_000_000, hops=hops, hop_propagation_ms=5.0)
            topo = build_topology(topology, [f"N{i+1}" for i in range(max(2, min(nodes, 8)))])
            _, enc_trace = encapsulate_osi(
                text,
                str(payload.get("src_ip", "192.168.10.2")),
                str(payload.get("dst_ip", "198.51.100.25")),
                "AA:BB:CC:00:00:11",
                "00:11:22:33:44:01",
            )
            osi_map = [
                {"osi": f"L{l.value} {l.name}", "tcpip": osi_to_tcpip(l).name}
                for l in reversed(list(OSILayer))
            ]
            return 200, {
                "text": text,
                "bits": bits,
                "nrz": nrz,
                "manchester": manchester,
                "modulation": {"scheme": scheme.upper(), "samples": mod_samples},
                "switching": {
                    "circuit": {
                        "setup_ms": circuit.setup_ms,
                        "transmission_ms": circuit.transmission_ms,
                        "propagation_ms": circuit.propagation_ms,
                        "queuing_ms": circuit.queuing_ms,
                        "total_ms": circuit.total_ms,
                    },
                    "packet": {
                        "setup_ms": packet.setup_ms,
                        "transmission_ms": packet.transmission_ms,
                        "propagation_ms": packet.propagation_ms,
                        "queuing_ms": packet.queuing_ms,
                        "total_ms": packet.total_ms,
                    },
                },
                "topology": {
                    "name": topo.name,
                    "nodes": topo.nodes,
                    "links": topo.links,
                    "edges": topo.edges,
                    "spof": topo.single_point_of_failure,
                },
                "encapsulation": enc_trace.steps,
                "osi_map": osi_map,
            }

        if path == "/api/arq":
            raw_text = str(payload.get("frame_text", "A~B}C"))
            bit_input = str(payload.get("bit_input", "01111110111110"))
            total_frames = max(1, min(int(payload.get("total_frames", 12)), 40))
            window_size = max(1, min(int(payload.get("window_size", 4)), 10))
            drop_rate = max(0.0, min(float(payload.get("drop_rate", 0.25)), 0.75))
            seed = int(payload.get("seed", 7))

            b_stuffed = byte_stuff(raw_text.encode("utf-8"))
            bit_stuffed = bit_stuff(bit_input)
            crc_hex = f"0x{compute_crc32(raw_text.encode('utf-8')):08X}"

            results = [
                simulate_stop_and_wait(total_frames, drop_rate=drop_rate, seed=seed),
                simulate_go_back_n(total_frames, window_size=window_size, drop_rate=drop_rate, seed=seed),
                simulate_selective_repeat(total_frames, window_size=window_size, drop_rate=drop_rate, seed=seed),
            ]
            return 200, {
                "framing": {
                    "byte_stuffed": repr(b_stuffed),
                    "bit_stuffed": bit_stuffed,
                    "crc32": crc_hex,
                },
                "arq": [
                    {
                        "protocol": r.protocol,
                        "window_size": r.window_size,
                        "transmissions": r.transmissions,
                        "retransmissions": r.retransmissions,
                        "acks_received": r.acks_received,
                        "efficiency": r.efficiency,
                        "events": r.events[:18],
                    }
                    for r in results
                ],
            }

        if path == "/api/mac":
            stations = max(2, min(int(payload.get("stations", 6)), 16))
            slots = max(20, min(int(payload.get("slots", 100)), 300))
            tx_prob = max(0.05, min(float(payload.get("tx_prob", 0.15)), 0.6))
            seed = int(payload.get("seed", 11))
            mode = str(payload.get("controlled_mode", "token-passing"))

            pure = simulate_aloha(stations, slots, tx_prob=tx_prob, slotted=False, seed=seed)
            slotted = simulate_aloha(stations, slots, tx_prob=tx_prob, slotted=True, seed=seed)
            csma = simulate_csma_cd(stations, frames_per_station=3, seed=seed)
            ctrl = simulate_controlled_access(
                [f"PC{i+1}" for i in range(min(stations, 4))],
                {f"PC{i+1}": (1 if i % 2 == 0 else 0) for i in range(min(stations, 4))},
                mode=mode,
            )
            return 200, {
                "random_access": [
                    {
                        "protocol": r.protocol,
                        "attempts": r.attempts,
                        "successes": r.successes,
                        "collisions": r.collisions,
                        "efficiency": r.efficiency,
                        "events": r.events[:12],
                    }
                    for r in (pure, slotted, csma)
                ],
                "controlled_access": ctrl,
            }

        if path == "/api/l3":
            cidr_input = str(payload.get("cidr", "192.168.10.65/26"))
            flsm_base = str(payload.get("flsm_base", "192.168.1.0/24"))
            flsm_count = max(1, min(int(payload.get("flsm_count", 4)), 16))
            vlsm_base = str(payload.get("vlsm_base", "192.168.2.0/24"))
            vlsm_hosts = [max(1, int(x.strip())) for x in str(payload.get("vlsm_hosts", "50, 20, 10")).split(",") if x.strip()]
            ipv6_input = str(payload.get("ipv6", "2001:0db8:0000:0000:0000:ff00:0042:8329"))

            ip_only = cidr_input.split("/")[0]
            classful = classify_ipv4(ip_only)
            cidr = analyze_cidr(cidr_input)
            flsm = flsm_subnet(flsm_base, flsm_count)
            vlsm = vlsm_subnet(vlsm_base, vlsm_hosts)
            v6 = inspect_ipv6(ipv6_input)

            return 200, {
                "classful": classful.__dict__,
                "cidr": cidr.__dict__,
                "flsm": [s.__dict__ for s in flsm],
                "vlsm": [s.__dict__ for s in vlsm],
                "ipv6": v6.__dict__,
            }

        if path == "/api/ping":
            dst_ip = str(payload.get("dst_ip", "198.51.100.25"))
            ttl = max(1, min(int(payload.get("ttl", 64)), 128))
            rep = Repeater("RPT-1")
            _, rep_log = rep.regenerate(BitStream("10101100", attenuation_db=14.2))
            hub = Hub("HUB-1", ["p1", "p2", "p3"])
            _, hub_log = hub.forward("p1", Frame("AA:AA:AA:00:00:01", "AA:AA:AA:00:00:02", "probe"))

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
            srv = Host(name="WEB-SRV", mac="DD:EE:FF:00:00:99", ip=dst_ip, subnet_mask="255.255.255.0")
            trace = simulate_lan_to_wan_ping(pc1, srv, switch, "p1", "p-rtr", router, dhcp, dst_ip_override=dst_ip)

            gw = Gateway("GW-NAT64")
            _, gw_log = gw.translate_ipv4_to_ipv6(Packet("203.0.113.10", dst_ip, "ping", ttl=ttl))
            nat_entries = [e.__dict__ for e in (router.nat.entries() if router.nat else [])]

            return 200, {
                "l1_devices": [rep_log, hub_log],
                "trace": trace,
                "gateway": gw_log,
                "pc1": {"ip": pc1.ip, "mac": pc1.mac, "gateway": pc1.gateway, "arp_cache": pc1.arp_cache.dump()},
                "switch_mac_table": switch.mac_table,
                "nat_table": nat_entries,
            }

        return 404, {"error": f"Unknown API endpoint: {path}"}
    except Exception as exc:  # noqa: BLE001
        return 400, {"error": str(exc)}


class PyNetStackHandler(BaseHTTPRequestHandler):
    """Serves the single-page web dashboard and PyNetStack JSON APIs."""

    def log_message(self, format: str, *args: object) -> None:  # noqa: A002
        return  # keep terminal clean

    def _send_json(self, status: int, data: dict[str, Any]) -> None:
        body = json.dumps(data).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:  # noqa: N802
        if self.path == "/api/health":
            status, data = handle_api_request("/api/health", {})
            self._send_json(status, data)
            return

        if self.path in ("/", "/index.html"):
            index_file = WEB_DIR / "index.html"
            if not index_file.exists():
                self.send_error(HTTPStatus.NOT_FOUND, "web/index.html missing")
                return
            html = index_file.read_bytes()
            self.send_response(HTTPStatus.OK)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(html)))
            self.end_headers()
            self.wfile.write(html)
            return

        self.send_error(HTTPStatus.NOT_FOUND, "Not Found")

    def do_POST(self) -> None:  # noqa: N802
        length = int(self.headers.get("Content-Length", "0"))
        raw = self.rfile.read(length) if length > 0 else b"{}"
        try:
            payload = json.loads(raw.decode("utf-8"))
        except json.JSONDecodeError:
            self._send_json(400, {"error": "Invalid JSON body"})
            return
        status, data = handle_api_request(self.path, payload)
        self._send_json(status, data)


def run_server(host: str = "127.0.0.1", port: int = 8765) -> None:
    server = ThreadingHTTPServer((host, port), PyNetStackHandler)
    print(f"PyNetStack Web Dashboard running at http://{host}:{port}")
    server.serve_forever()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="PyNetStack Interactive Web Dashboard")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8765)
    args = parser.parse_args()
    run_server(args.host, args.port)
