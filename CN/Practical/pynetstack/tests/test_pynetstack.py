"""Unit tests for PyNetStack (Layers 1–3, ARQ, MAC, Subnetting, Devices)."""

from __future__ import annotations

import unittest

from pynetstack.datalink import (
    bit_stuff,
    bit_unstuff,
    byte_stuff,
    byte_unstuff,
    compute_crc32,
    is_broadcast_mac,
    is_multicast_mac,
    normalize_mac,
    simulate_aloha,
    simulate_controlled_access,
    simulate_csma_cd,
    simulate_go_back_n,
    simulate_selective_repeat,
    simulate_stop_and_wait,
    verify_crc32,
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
from pynetstack.models import BitStream, Frame, OSILayer, Packet, TCPIPLayer, encapsulate_osi, osi_to_tcpip
from pynetstack.network import (
    ARPCache,
    DHCPServer,
    ICMPv4Message,
    NATTable,
    RARPServer,
    analyze_cidr,
    classify_ipv4,
    flsm_subnet,
    inspect_ipv6,
    vlsm_subnet,
)
from web_app import handle_api_request
from pynetstack.physical import (
    DuplexMode,
    VirtualLink,
    bits_to_text,
    build_topology,
    cdma_decode,
    cdma_encode,
    compare_switching,
    decode_manchester,
    encode_manchester,
    encode_nrz_l,
    fdm_allocate_bands,
    modulate_signal,
    tdm_demultiplex,
    tdm_multiplex,
    text_to_bits,
)


class TestModelsAndPhysical(unittest.TestCase):
    def test_osi_tcpip_mapping_and_encapsulation(self) -> None:
        self.assertEqual(osi_to_tcpip(OSILayer.DATA_LINK), TCPIPLayer.NETWORK_ACCESS)
        self.assertEqual(osi_to_tcpip(OSILayer.NETWORK), TCPIPLayer.INTERNET)
        self.assertEqual(osi_to_tcpip(OSILayer.SESSION), TCPIPLayer.APPLICATION)
        frame, trace = encapsulate_osi("GET /", "10.0.0.2", "10.0.0.1", "AA:00:00:00:00:01", "AA:00:00:00:00:02")
        self.assertEqual(frame.payload.dst_ip, "10.0.0.1")
        self.assertEqual(len(trace.steps), 5)

    def test_data_representation_and_line_coding(self) -> None:
        bits = text_to_bits("CN")
        self.assertEqual(bits_to_text(bits), "CN")
        self.assertEqual(encode_nrz_l("101"), [1, -1, 1])
        man = encode_manchester(bits)
        self.assertEqual(decode_manchester(man), bits)

    def test_modulation_and_multiplexing(self) -> None:
        ask = modulate_signal("10", "ASK", samples_per_bit=4)
        fsk = modulate_signal("10", "FSK", samples_per_bit=4)
        psk = modulate_signal("10", "PSK", samples_per_bit=4)
        self.assertEqual(len(ask), 8)
        self.assertEqual(len(fsk), 8)
        self.assertEqual(len(psk), 8)

        tdm = tdm_multiplex([["A1", "A2"], ["B1"]])
        self.assertEqual(tdm_demultiplex(tdm, 2), [["A1", "A2"], ["B1"]])
        bands = fdm_allocate_bands(["C1", "C2"], 100.0, 5.0, 1.0)
        self.assertEqual(bands["C2"], (106.0, 111.0))

        codes = [[1, 1, 1, 1], [1, -1, 1, -1]]
        combined = cdma_encode([1, 0], codes)
        self.assertEqual(cdma_decode(combined, codes[0]), 1)
        self.assertEqual(cdma_decode(combined, codes[1]), 0)

    def test_switching_topology_and_duplex(self) -> None:
        circuit, packet = compare_switching(100_000, 10_000, 1_000_000, hops=3, hop_propagation_ms=4.0)
        self.assertGreater(circuit.setup_ms, packet.setup_ms)
        mesh = build_topology("mesh", ["A", "B", "C", "D"])
        self.assertEqual(mesh.links, 6)
        self.assertFalse(mesh.single_point_of_failure)

        simplex = VirtualLink("L1", duplex=DuplexMode.SIMPLEX)
        self.assertTrue(simplex.transmit("hi", "A->B")[0])
        self.assertFalse(simplex.transmit("hi", "B->A")[0])


class TestDataLinkAndMAC(unittest.TestCase):
    def test_mac_and_framing(self) -> None:
        self.assertEqual(normalize_mac("aa-bb-cc-dd-ee-ff"), "AA:BB:CC:DD:EE:FF")
        self.assertTrue(is_broadcast_mac("ff:ff:ff:ff:ff:ff"))
        self.assertTrue(is_multicast_mac("01:00:5e:00:00:01"))

        raw = b"Hello\x7eWorld\x7d!"
        self.assertEqual(byte_unstuff(byte_stuff(raw)), raw)

        bits = "111111101111101"
        self.assertEqual(bit_unstuff(bit_stuff(bits)), bits)

        crc = compute_crc32(b"frame-data")
        self.assertTrue(verify_crc32(b"frame-data", crc))
        self.assertFalse(verify_crc32(b"frame-datX", crc))

    def test_arq_protocols(self) -> None:
        for fn in (simulate_stop_and_wait, simulate_go_back_n, simulate_selective_repeat):
            res = fn(10, drop_rate=0.25, seed=9)
            self.assertEqual(res.delivered_order, list(range(10)))
            self.assertGreaterEqual(res.transmissions, 10)

    def test_mac_protocols(self) -> None:
        aloha = simulate_aloha(5, 50, tx_prob=0.2, slotted=True, seed=3)
        csma = simulate_csma_cd(4, frames_per_station=2, seed=3)
        self.assertGreater(aloha.successes, 0)
        self.assertEqual(csma.successes, 8)
        events = simulate_controlled_access(["S1", "S2"], {"S1": 1, "S2": 1}, mode="polling")
        self.assertEqual(len(events), 4)


class TestNetworkAndDevices(unittest.TestCase):
    def test_ipv4_subnetting_and_ipv6(self) -> None:
        info = classify_ipv4("192.168.1.5")
        self.assertEqual(info.ip_class, "C")
        self.assertTrue(info.is_private)

        sub = analyze_cidr("192.168.10.65/26")
        self.assertEqual(sub.network_id, "192.168.10.64")
        self.assertEqual(sub.broadcast_ip, "192.168.10.127")
        self.assertEqual(sub.usable_hosts, 62)

        flsm = flsm_subnet("10.0.0.0/24", 4)
        self.assertEqual(len(flsm), 4)
        self.assertEqual(flsm[0].usable_hosts, 62)

        vlsm = vlsm_subnet("192.168.5.0/24", [60, 25, 10])
        self.assertEqual([v.subnet_mask for v in vlsm], ["255.255.255.192", "255.255.255.224", "255.255.255.240"])

        v6 = inspect_ipv6("fe80:0000:0000:0000:0202:b3ff:fe1e:8329")
        self.assertEqual(v6.compressed, "fe80::202:b3ff:fe1e:8329")
        self.assertIn("Link-Local", v6.address_type)
        self.assertIn("Documentation", inspect_ipv6("2001:db8::1").address_type)
        self.assertIn("Unique Local", inspect_ipv6("fd00::1").address_type)
        self.assertIn("Global Unicast", inspect_ipv6("2001:4860:4860::8888").address_type)

    def test_nat_dhcp_arp_rarp_icmp(self) -> None:
        nat = NATTable("203.0.113.5")
        e1 = nat.translate_outbound("192.168.1.10", 54000, "TCP")
        self.assertEqual(nat.translate_inbound(e1.public_port, "TCP"), e1)

        dhcp = DHCPServer("192.168.1.0/24", "192.168.1.1", static_bootp={"AA:00:00:00:00:99": "192.168.1.99"})
        lease, trace = dhcp.run_dora("AA:00:00:00:00:01")
        self.assertEqual(lease.ip, "192.168.1.2")
        self.assertEqual(len(trace), 4)
        bootp = dhcp.bootp_reply("AA:00:00:00:00:99")
        self.assertIsNotNone(bootp)
        assert bootp is not None
        self.assertEqual(bootp.source, "BOOTP")

        arp = ARPCache()
        arp.update("192.168.1.1", "00:11:22:33:44:55")
        self.assertEqual(arp.resolve("192.168.1.1"), "00:11:22:33:44:55")

        rarp = RARPServer()
        rarp.register("00:11:22:33:44:55", "192.168.1.1")
        self.assertEqual(rarp.lookup("00:11:22:33:44:55"), "192.168.1.1")

        icmp = ICMPv4Message.echo_request()
        self.assertEqual(icmp.icmp_type, 8)

    def test_devices_and_end_to_end_ping(self) -> None:
        rep = Repeater("R1")
        cleaned, _ = rep.regenerate(BitStream("1010", attenuation_db=9.0))
        self.assertEqual(cleaned.attenuation_db, 0.0)

        hub = Hub("H1", ["p1", "p2", "p3"])
        out, _ = hub.forward("p1", Frame("AA:00:00:00:00:01", "AA:00:00:00:00:02", "data"))
        self.assertEqual(len(out), 2)

        sw = Switch("SW1", ["p1", "p2", "p-rtr"])
        rtr = Router(
            "R1",
            interfaces={"lan0": ("192.168.10.1", "00:11:22:33:44:01"), "wan0": ("203.0.113.10", "00:11:22:33:44:02")},
            nat_wan_interface="wan0",
        )
        rtr.add_route("192.168.10.0/24", "lan0")
        rtr.add_route("0.0.0.0/0", "wan0", next_hop="203.0.113.1")
        rtr.add_route("198.51.100.0/24", "wan0", next_hop="203.0.113.1")

        # TTL expiry check
        _, err_pkt, _ = rtr.route_packet("lan0", Packet("192.168.10.2", "198.51.100.25", "x", ttl=1))
        self.assertEqual(err_pkt.payload.icmp_type, 11)

        dhcp = DHCPServer("192.168.10.0/24", "192.168.10.1")
        pc1 = Host("PC1", "AA:BB:CC:00:00:01")
        srv = Host("SRV", "DD:EE:FF:00:00:01", ip="198.51.100.25", subnet_mask="255.255.255.0")
        logs = simulate_lan_to_wan_ping(pc1, srv, sw, "p1", "p-rtr", rtr, dhcp)
        self.assertTrue(any("NAT 192.168.10.2" in line for line in logs))
        self.assertIn("AA:BB:CC:00:00:01", sw.mac_table)

        gw = Gateway("GW1")
        v6_pkt, _ = gw.translate_ipv4_to_ipv6(Packet("203.0.113.10", "198.51.100.25", "ping"))
        self.assertEqual(v6_pkt.version, 6)

    def test_web_api_endpoints(self) -> None:
        for endpoint, payload in (
            ("/api/health", {}),
            ("/api/l1", {"text": "CN", "modulation": "FSK", "topology": "star"}),
            ("/api/arq", {"total_frames": 8, "window_size": 4, "drop_rate": 0.2}),
            ("/api/mac", {"stations": 4, "slots": 40}),
            ("/api/l3", {"cidr": "192.168.10.65/26"}),
            ("/api/ping", {"dst_ip": "198.51.100.25"}),
        ):
            status, body = handle_api_request(endpoint, payload)
            self.assertEqual(status, 200, f"{endpoint} returned {body}")


if __name__ == "__main__":
    unittest.main()
