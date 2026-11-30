# Computer Networks — Unit 1 & Unit 2 Study Notes

> **Practical Implementation:** [PyNetStack (`CN/Practical/pynetstack`)](../Practical/pynetstack/README.md)

---

## Unit 1: Introduction, Network Models, Physical & Data Link Layers

### 1. Data Communication & Components
- **Data Communication:** Exchange of data between two devices via a transmission medium.
- **5 Components:** Message, Sender, Receiver, Transmission Medium, Protocol (rules governing syntax, semantics, timing).
- **Historical Development & Internet:**
  - **1960s (ARPANET):** Packet-switched network by ARPA connecting university mainframes.
  - **1970s–1983:** TCP/IP developed by Vint Cerf & Bob Kahn; ARPANET adopted TCP/IP in 1983.
  - **1990s–Present:** World Wide Web (HTTP/HTML), DNS, broadband, IPv6, cloud & distributed computing.
- **Distributed Processing:** Dividing a task across multiple interconnected computers instead of a single machine (improves reliability, scalability, fault tolerance).

---

### 2. Network Models: OSI vs TCP/IP

```mermaid
flowchart LR
    subgraph OSI["OSI Model (7 Layers)"]
        L7["7. Application"]
        L6["6. Presentation"]
        L5["5. Session"]
        L4["4. Transport"]
        L3["3. Network"]
        L2["2. Data Link"]
        L1["1. Physical"]
    end
    subgraph TCPIP["TCP/IP Model (4 Layers)"]
        T4["4. Application"]
        T3["3. Transport"]
        T2["2. Internet"]
        T1["1. Network Access"]
    end
    L7 --> T4
    L6 --> T4
    L5 --> T4
    L4 --> T3
    L3 --> T2
    L2 --> T1
    L1 --> T1
```

| Service Type | Characteristics | Example |
| :--- | :--- | :--- |
| **Connection-Oriented** | Handshake before transfer, ordered & reliable delivery | TCP, Virtual Circuit |
| **Connectionless** | Independent packets, no setup, best-effort | UDP, IPv4, Ethernet |

---

### 3. Physical Layer
- **Functions:** Bit synchronization, bit rate control, physical topology, line coding, transmission mode.
- **Data Representation & Line Coding:** Binary bitstreams encoded as voltage levels (`NRZ-L`, `Manchester` with mid-bit clock transition).
- **Transmission Modes:**
  - **Simplex:** Unidirectional (e.g., keyboard $\rightarrow$ CPU, TV broadcast).
  - **Half-Duplex:** Bidirectional, one at a time (e.g., walkie-talkie, Ethernet Hub).
  - **Full-Duplex:** Simultaneous bidirectional (e.g., switched Ethernet, telephone).
- **Modulation (Digital-to-Analog):** `ASK` (amplitude), `FSK` (frequency), `PSK` (phase).
- **Multiplexing:** `FDM` (frequency bands + guard bands), `TDM` (time slots), `CDMA` (orthogonal Walsh codes).
- **Switching:**
  - **Circuit Switching:** Dedicated physical path, setup delay, constant rate, no per-packet queuing.
  - **Packet Switching:** Store-and-forward, dynamic bandwidth sharing, no setup delay, variable queuing.
- **Transmission Media:** Guided (Twisted Pair, Coaxial, Fiber Optic) vs Unguided (Radio/Microwave/Infrared).
- **Topologies:** Star (hub/switch SPOF), Bus (backbone SPOF), Ring (token/unidirectional SPOF), Mesh ($n(n-1)/2$ links, highest fault tolerance).

---

### 4. Data Link Layer & ARQ Protocols
- **Functions:** Framing, MAC (48-bit physical) addressing, error detection (CRC-32), flow & error control.
- **Framing:** Byte stuffing (`FLAG`/`ESC`) and Bit stuffing (insert `0` after five `1`s).
- **Sliding Window & ARQ:**
  - **Stop-and-Wait:** Window size $W_s = 1$; simple, low link utilization on high-BDP links.
  - **Go-Back-N ARQ:** Sender window $W_s > 1$, receiver window $W_r = 1$; cumulative ACKs; discards out-of-order frames and retransmits from lost frame onward.
  - **Selective Repeat ARQ:** $W_s = W_r > 1$; receiver buffers out-of-order frames; only lost frames are retransmitted.

---

## Unit 2: MAC Layer, Network Layer & Network Devices

### 5. Medium Access Control (MAC)
- **Random Access:** Stations contend freely — `Pure ALOHA` ($S_{max} \approx 18.4\%$), `Slotted ALOHA` ($S_{max} \approx 36.8\%$), `CSMA/CD` (sense carrier, detect collision, send jam, binary exponential backoff).
- **Controlled Access:** Collision-free — `Reservation`, `Polling`, `Token Passing`.
- **Channelization:** `FDMA`, `TDMA`, `CDMA`.

---

### 6. Network Layer: IPv4, IPv6, NAT & Support Protocols
- **Logical Addressing & IPv4:**
  - **Classful:** Class A (`/8`), B (`/16`), C (`/24`), D (Multicast), E (Reserved).
  - **Classless (CIDR) & Subnetting:** Prefix `/n` with FLSM (equal-size subnets) and VLSM (largest-first variable subnets).
- **NAT / PAT:** Maps private LAN `(IP, port)` to a public WAN `(IP, port)` to conserve IPv4 addresses.
- **Support Protocols:**
  - **ARP:** Resolves IPv4 $\rightarrow$ MAC via broadcast request + unicast reply.
  - **RARP / BOOTP:** Older MAC $\rightarrow$ IP boot lookup (static mapping).
  - **DHCP:** Dynamic IP, mask, gateway, DNS via **DORA** (Discover, Offer, Request, Ack).
  - **ICMPv4:** Diagnostics & error reporting (`Echo Request/Reply`, `Time Exceeded`, `Dest Unreachable`).
- **IPv6:** 128-bit hexadecimal addressing (`::` zero compression); Scopes include Global Unicast (`2000::/3`), Link-Local (`fe80::/10`), Unique Local (`fc00::/7`), Multicast (`ff00::/8`).

---

### 7. Network Devices

| Device | OSI Layer | Key Behavior | Collision / Broadcast Domain |
| :--- | :--- | :--- | :--- |
| **Repeater** | Layer 1 | Regenerates attenuated signal | 1 Collision / 1 Broadcast |
| **Hub** | Layer 1 | Floods frame to all other ports | 1 Collision / 1 Broadcast |
| **Switch** | Layer 2 | Learns MAC table; forwards per port | Per-port Collision / 1 Broadcast |
| **Router** | Layer 3 | Routes IP via Longest Prefix Match, decrements TTL, NAT | Separates both domains |
| **Gateway** | Layer 7 / Multi | Translates between incompatible protocol stacks (e.g., IPv4 $\leftrightarrow$ IPv6) | Bridges separate networks |
