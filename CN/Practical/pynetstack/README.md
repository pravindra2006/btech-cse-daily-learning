# PyNetStack — Interactive Computer Networks Stack & Visualizer (Unit 1 & Unit 2)

> A hands-on, zero-dependency Python implementation + interactive Web Dashboard built to turn **Computer Networks (Unit 1 & Unit 2)** theory into working, testable protocols and live visual traces.

---

## What This Project Demonstrates

Instead of just reading definitions, **PyNetStack** implements the core algorithms and packet flows across **OSI Layers 1–3**:

1. **Interactive Web Dashboard (`web_app.py`)** — 5 live browser labs (Line-coding & Modulation SVG waveforms, Topology graph, ARQ efficiency comparator, MAC contention stats, IPv4/FLSM/VLSM/IPv6 calculator, and End-to-End Ping + NAT/ARP/Switch table viewer).
2. **CLI Simulator (`demo.py`)** — Terminal traces of encapsulation, framing, ARQ retransmissions, MAC collisions, subnetting, and LAN-to-WAN routing.
3. **Unit-Tested Protocol Modules (`pynetstack/`)** — Clean Python modules verified with `unittest`.
4. **Companion Theory Notes** — [Unit 1 & Unit 2 Study Notes](../../Notes/unit1_unit2_fundamentals.md) covering history, distributed processing, diagrams, and comparisons.

---

## Architecture

```text
+-------------------------------------------------------------------+
|  Host A (MAC, IP via DHCP DORA, ARP Cache, ICMPv4 Echo)           |
|    └─► Switch (Dynamic MAC Learning Table, Per-Port Forwarding)   |
|          └─► Router (Longest Prefix Match, TTL/ICMP, NAT/PAT)     |
|                └─► Gateway (IPv4 <-> IPv6 NAT64 Translation)      |
|                      └─► Remote Server / Host B                   |
+-------------------------------------------------------------------+
  Layer 1 Support: Repeater (signal regen), Hub (L1 port flooding)
  Layer 1-2 Labs : Line Coding, Modulation, TDM/FDM/CDMA, ARQ, MAC
```

---

## Complete Syllabus Coverage (Unit 1 & Unit 2)

### Unit 1: Introduction, Network Models, Physical & Data Link Layers

| Topic Studied | How It Is Covered Here | File / Reference |
| :--- | :--- | :--- |
| **Introduction:** Data communication, 5 Components, Historical development (ARPANET $\rightarrow$ TCP/IP $\rightarrow$ Internet), Distributed processing | Documented with timeline & component breakdown | [unit1_unit2_fundamentals.md](../../Notes/unit1_unit2_fundamentals.md) |
| **Network Models:** OSI (7-layer) & TCP/IP (4-layer), PDUs, Encapsulation | `OSILayer`, `TCPIPLayer`, `osi_to_tcpip()`, `encapsulate_osi()` | [`pynetstack/models.py`](pynetstack/models.py) |
| **Services:** Connection-oriented vs Connectionless | `ServiceType` enum & model comparison | [`pynetstack/models.py`](pynetstack/models.py) |
| **Physical Layer:** Data representation, Line coding (`NRZ-L`, `Manchester`) | `text_to_bits()`, `encode_nrz_l()`, `encode_manchester()`, `decode_manchester()` | [`pynetstack/physical.py`](pynetstack/physical.py) |
| **Transmission Modes:** Simplex, Half-Duplex, Full-Duplex | `DuplexMode` enforced on `VirtualLink` | [`pynetstack/physical.py`](pynetstack/physical.py) |
| **Modulation & Multiplexing:** `ASK`, `FSK`, `PSK` & `TDM`, `FDM`, `CDMA` | `modulate_signal()`, `tdm_multiplex()`, `fdm_allocate_bands()`, `cdma_encode()`/`decode()` | [`pynetstack/physical.py`](pynetstack/physical.py) |
| **Switching, Media & Topologies:** Circuit vs Packet switching, Guided/Unguided media, Star/Bus/Ring/Mesh | `compare_switching()`, `MEDIA_SPECS`, `build_topology()` | [`pynetstack/physical.py`](pynetstack/physical.py) |
| **Data Link Layer:** MAC addressing, Framing (Byte & Bit stuffing), CRC-32 | `normalize_mac()`, `byte_stuff()`, `bit_stuff()`, `compute_crc32()` | [`pynetstack/datalink.py`](pynetstack/datalink.py) |
| **Sliding Window & ARQ:** Stop-and-Wait, Go-Back-N ARQ, Selective Repeat ARQ | `simulate_stop_and_wait()`, `simulate_go_back_n()`, `simulate_selective_repeat()` | [`pynetstack/datalink.py`](pynetstack/datalink.py) |

### Unit 2: MAC Layer, Network Layer & Network Devices

| Topic Studied | How It Is Covered Here | File / Reference |
| :--- | :--- | :--- |
| **MAC Layer:** Random Access (Pure/Slotted ALOHA, CSMA/CD), Controlled Access (Polling, Token Passing), Channelization (`FDMA`, `TDMA`, `CDMA`) | `simulate_aloha()`, `simulate_csma_cd()`, `simulate_controlled_access()` + `physical.py` multiplexing | [`pynetstack/datalink.py`](pynetstack/datalink.py) |
| **IPv4 Addressing & Subnetting:** Classful (A–E), Classless (`CIDR`), `FLSM` & `VLSM` | `classify_ipv4()`, `analyze_cidr()`, `flsm_subnet()`, `vlsm_subnet()` | [`pynetstack/network.py`](pynetstack/network.py) |
| **NAT, ICMPv4, ARP, RARP, BOOTP, DHCP:** DORA handshake, static BOOTP, PAT table | `NATTable`, `ICMPv4Message`, `ARPCache`, `RARPServer`, `DHCPServer` | [`pynetstack/network.py`](pynetstack/network.py) |
| **IPv6 & Addressing:** Zero compression, full expansion, scope classification | `inspect_ipv6()` | [`pynetstack/network.py`](pynetstack/network.py) |
| **Network Devices:** Repeater, Hub, Switch (MAC learning), Router (LPM + TTL + NAT), Gateway (NAT64) | `Repeater`, `Hub`, `Switch`, `Router`, `Gateway`, `simulate_lan_to_wan_ping()` | [`pynetstack/devices.py`](pynetstack/devices.py) |

---

## Quick Start

Run from inside `CN/Practical/pynetstack/`:

```bash
# 1. Launch Interactive Web Dashboard (open http://localhost:8765)
python3 web_app.py

# 2. Or run the full CLI trace across all 5 modules
python3 demo.py

# Run a single CLI section: l1 | arq | mac | l3 | ping
python3 demo.py --section ping

# 3. Run unit tests (Python standard library unittest)
python3 -m unittest discover -s tests -v
```
