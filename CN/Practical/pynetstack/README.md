# PyNetStack

A Python implementation of core Computer Networks protocols and devices across Layers 1 to 3 (OSI and TCP/IP), built alongside Unit 1 and Unit 2 coursework.

Includes:
- `pynetstack/` - protocol implementations and virtual devices (pure Python standard library)
- `demo.py` - terminal runner for each layer and an end-to-end LAN-to-WAN ping trace
- `web_app.py` + `web/` - local web UI (`http://localhost:8765`) for visualizing waveforms, ARQ efficiency, MAC contention, subnetting, and packet traces
- `tests/` - unit tests using `unittest`

## Project Layout

```text
pynetstack/
├── pynetstack/
│   ├── models.py     # OSI & TCP/IP layers, PDUs, encapsulation
│   ├── physical.py   # Line coding, modulation, TDM/FDM/CDMA, switching, topologies
│   ├── datalink.py   # MAC utilities, byte/bit stuffing, CRC-32, ARQ, ALOHA, CSMA/CD
│   ├── network.py    # Classful/CIDR IPv4, FLSM/VLSM, IPv6, NAT, ARP/RARP, BOOTP/DHCP, ICMPv4
│   └── devices.py    # Repeater, Hub, Switch, Router (LPM + NAT), Gateway, Host
├── web/
│   └── index.html
├── tests/
│   └── test_pynetstack.py
├── demo.py
└── web_app.py
```

## Topics Covered (Unit 1 & Unit 2)

**Unit 1**
- Data communication basics, OSI vs TCP/IP reference models, connection-oriented vs connectionless services (`models.py`, [Unit 1 notes](../../Notes/unit1_osi_physical_datalink.md), [Unit 2 notes](../../Notes/unit2_mac_network_devices.md))
- Physical layer: binary representation, NRZ-L and Manchester encoding, simplex/half-duplex/full-duplex links, ASK/FSK/PSK modulation, FDM/TDM/CDMA multiplexing, circuit vs packet switching, transmission media, star/bus/ring/mesh topologies (`physical.py`)
- Data link layer: MAC addressing, byte and bit stuffing, CRC-32, Stop-and-Wait, Go-Back-N ARQ, Selective Repeat ARQ, sliding window simulation (`datalink.py`)

**Unit 2**
- MAC layer: Pure/Slotted ALOHA, CSMA/CD with binary exponential backoff, polling and token passing (`datalink.py`)
- Network layer: IPv4 classful (A-E) and CIDR analysis, FLSM and VLSM subnetting, NAT/PAT table, ICMPv4, ARP, RARP, BOOTP, DHCP DORA handshake, IPv6 compression/expansion/scope types (`network.py`)
- Network devices: Repeater, Hub, Switch (MAC table learning), Router (longest prefix match, TTL handling, NAT), and NAT64 Gateway (`devices.py`)

## Running Locally

From `CN/Practical/pynetstack/`:

```bash
# Run unit tests
python3 -m unittest discover -s tests -v

# Run CLI simulation (sections: all, l1, arq, mac, l3, ping)
python3 demo.py
python3 demo.py --section ping

# Start local web dashboard at http://127.0.0.1:8765
python3 web_app.py
```
