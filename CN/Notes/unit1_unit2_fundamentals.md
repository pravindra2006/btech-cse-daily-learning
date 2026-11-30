# Computer Networks: Unit 1 & Unit 2 Notes

Related code: [PyNetStack](../Practical/pynetstack/README.md)

## Unit 1

### 1. Introduction & Data Communication
- **Data communication:** Exchange of data between devices over a transmission medium.
- **5 components:** Message, Sender, Receiver, Transmission Medium, Protocol (syntax, semantics, timing).
- **Evolution & Internet:** Started with ARPANET (late 1960s, packet switching), standardized around TCP/IP (1983), and scaled globally with DNS, HTTP/WWW, broadband, and IPv6.
- **Distributed processing:** Splitting computation across multiple networked machines instead of a single system for better reliability and throughput.

### 2. Network Models (OSI & TCP/IP)

```mermaid
flowchart LR
    subgraph OSI["OSI (7 Layers)"]
        L7["7. Application"]
        L6["6. Presentation"]
        L5["5. Session"]
        L4["4. Transport"]
        L3["3. Network"]
        L2["2. Data Link"]
        L1["1. Physical"]
    end
    subgraph TCPIP["TCP/IP (4 Layers)"]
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

- **Connection-oriented service:** Requires connection setup before data transfer; preserves order and reliability (e.g., TCP).
- **Connectionless service:** Packets/datagrams are sent independently without prior handshake (e.g., UDP, IP).

### 3. Physical Layer
- **Functions:** Bit representation, bit synchronization, line coding, physical topology, transmission mode.
- **Line coding:** NRZ-L (`1` -> `+V`, `0` -> `-V`), Manchester (mid-bit transition for clock recovery).
- **Transmission modes:**
  - *Simplex:* one direction only (keyboard -> host).
  - *Half-duplex:* both directions, one at a time (walkie-talkie, Ethernet hub).
  - *Full-duplex:* simultaneous both directions (switched Ethernet).
- **Modulation (digital to analog):** ASK (amplitude), FSK (frequency), PSK (phase).
- **Multiplexing:** FDM (frequency bands with guard bands), TDM (time slots), CDMA (orthogonal codes).
- **Switching:**
  - *Circuit switching:* dedicated path reserved after setup delay; predictable rate, wasted idle bandwidth.
  - *Packet switching:* store-and-forward packets share links dynamically; no setup delay, variable queuing delay.
- **Media:** Guided (Twisted pair, Coaxial, Fiber optic) and Unguided (Radio/Microwave/Infrared).
- **Topologies:** Star, Bus, Ring, Mesh (`n(n-1)/2` links in full mesh; no single point of failure).

### 4. Data Link Layer
- **Functions:** Framing, 48-bit MAC addressing, error detection (CRC), flow and error control.
- **Framing:** Byte stuffing (`FLAG`/`ESC` bytes) and bit stuffing (insert `0` after five consecutive `1`s).
- **Sliding Window & ARQ:**
  - *Stop-and-Wait:* `W_s = 1`, waits for ACK after every frame.
  - *Go-Back-N:* `W_s > 1, W_r = 1`, cumulative ACKs; out-of-order frames are dropped and retransmitted from the lost frame.
  - *Selective Repeat:* `W_s = W_r > 1`, receiver buffers out-of-order frames; only lost frames are resent.

---

## Unit 2

### 5. Medium Access Control (MAC)
- **Random access:** Pure ALOHA (max ~18.4%), Slotted ALOHA (max ~36.8%), CSMA/CD (listen before/while transmitting, jam signal, binary exponential backoff).
- **Controlled access:** Reservation, Polling, Token Passing (collision-free).
- **Channelization:** FDMA, TDMA, CDMA.

### 6. Network Layer
- **IPv4 addressing:**
  - *Classful:* Class A (`/8`), B (`/16`), C (`/24`), D (multicast), E (reserved).
  - *Classless (CIDR) & Subnetting:* `/prefix` notation; FLSM creates equal-size subnets, VLSM allocates smallest fitting blocks (largest requirement first).
- **NAT / PAT:** Translates private LAN `(IP, port)` to a public WAN `(IP, port)`.
- **Protocols:**
  - *ARP:* resolves IPv4 -> MAC via broadcast request and unicast reply.
  - *RARP / BOOTP:* legacy MAC -> IP lookup.
  - *DHCP:* dynamic IP, mask, gateway, and DNS assignment via DORA (Discover, Offer, Request, Ack).
  - *ICMPv4:* Echo Request/Reply (`ping`), Time Exceeded (`TTL=0`), Destination Unreachable.
- **IPv6:** 128-bit hex addresses with `::` zero compression; key prefixes include `2000::/3` (Global Unicast), `fe80::/10` (Link-Local), `fc00::/7` (Unique Local), `ff00::/8` (Multicast).

### 7. Network Devices

| Device | Layer | Role | Collision / Broadcast Domains |
| :--- | :--- | :--- | :--- |
| Repeater | L1 | Regenerates weak signal | 1 collision / 1 broadcast |
| Hub | L1 | Floods incoming bits to all other ports | 1 collision / 1 broadcast |
| Switch | L2 | Learns MAC addresses and forwards per port | Separate collision / 1 broadcast |
| Router | L3 | Routes packets by IP (LPM), decrements TTL, runs NAT | Separates both |
| Gateway | L7 / Multi | Bridges networks using different protocols (e.g., IPv4/IPv6) | Separates both |
