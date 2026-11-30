# Computer Networks: Unit 2 — MAC Sublayer, Network Layer & Network Devices

Related code: [PyNetStack Simulator](../Practical/pynetstack/README.md) | [Unit 1 Notes](./unit1_osi_physical_datalink.md)

---

## 1. Medium Access Control (MAC) Sublayer

When multiple stations share a broadcast channel, **MAC protocols** decide who transmits next to minimize collisions and maximize channel utilization.

```mermaid
flowchart TB
    MAC["Multiple Access Protocols"]
    MAC --> RA["Random Access (Contention)"]
    MAC --> CA["Controlled Access (Collision-Free)"]
    MAC --> CH["Channelization"]

    RA --> AL["ALOHA (Pure / Slotted)"]
    RA --> CSMA["CSMA (1-p / non-p / p-p)"]
    RA --> CD["CSMA/CD (Wired LAN 802.3)"]
    RA --> CAv["CSMA/CA (Wireless 802.11)"]

    CA --> RES["Reservation"]
    CA --> POL["Polling"]
    CA --> TOK["Token Passing"]

    CH --> FDMA["FDMA"]
    CH --> TDMA["TDMA"]
    CH --> CDMA["CDMA"]
```

### A. Random Access Protocols

#### 1. Pure ALOHA
- Stations transmit **whenever data is ready**, without sensing the channel.
- If two frames overlap even by 1 bit, a collision occurs; stations wait a random backoff time and retry.
- **Vulnerable Time:** **$2 \times T_t$** (a frame sent at $t_0$ collides with any frame starting in $(t_0 - T_t,\; t_0 + T_t)$).
```text
        |<--- T_t --->|<--- T_t --->|
Frame A               [===========]
Colliding Frame B  [===========]       (started in t0 - T_t .. t0)
Colliding Frame C           [===========] (started in t0 .. t0 + T_t)
        |<----- Vulnerable = 2*T_t ----->|
```
- **Throughput:** $S = G \cdot e^{-2G}$ (where $G$ = average transmission attempts per $T_t$).
- **Maximum Efficiency:** At $G = 0.5$, $S_{\max} = \frac{1}{2e} \approx \mathbf{18.4\%}$.

#### 2. Slotted ALOHA
- Time is divided into discrete slots of size $T_t$; stations are synchronized and transmit **only at the start of a slot**.
- **Vulnerable Time:** **$T_t$** (collisions occur only if two stations pick the same slot).
- **Throughput:** $S = G \cdot e^{-G}$.
- **Maximum Efficiency:** At $G = 1$, $S_{\max} = \frac{1}{e} \approx \mathbf{36.8\%}$ (double that of Pure ALOHA).

#### 3. CSMA (Carrier Sense Multiple Access) — "Listen Before Talk"
- **1-Persistent:** Sense continuously; transmit immediately with probability `1` when idle (minimizes delay, higher collision risk if multiple wait).
- **Non-Persistent:** If busy, wait a random interval before sensing again (fewer collisions, higher delay).
- **p-Persistent:** Used on slotted channels; if idle, transmit with probability $p$ or defer to next slot with probability $1-p$.

#### 4. CSMA/CD (Collision Detection — IEEE 802.3 Ethernet)
- **Mechanism:** Listen before talking; while transmitting, monitor voltage on the wire. On collision, abort immediately, send a **48-bit jam signal**, and run **Binary Exponential Backoff (BEB)**.
- **Binary Exponential Backoff:** After $k$ collisions ($c = \min(k, 10)$), pick random $K \in \{0, 1, \dots, 2^c - 1\}$ and wait $K \times T_{\text{slot}}$. Abort after 16 collisions.
- **Minimum Frame Condition:** To guarantee the sender detects a collision before finishing transmission:
  $$T_t \ge 2 \cdot T_p \implies L_{\min} \ge 2 \cdot T_p \cdot \text{Bandwidth}$$
  *(In classic 10 Mbps Ethernet, this gives the 64-byte / 512-bit minimum frame size.)*
- **Efficiency:** $\eta = \frac{1}{1 + 6.44a}$, where $a = \frac{T_p}{T_t}$.

#### 5. CSMA/CA (Collision Avoidance — IEEE 802.11 Wi-Fi)
- Wireless nodes **cannot reliably detect collisions** while transmitting (strong local signal drowns remote signal + **Hidden Terminal Problem**).
- **Mechanism:**
  1. Wait until channel is idle for **DIFS** (Distributed Inter-Frame Space).
  2. Pick random slot count from **Contention Window (CW)** and count down only while channel stays idle.
  3. Optional **RTS / CTS** handshake reserves the channel (sets **NAV** — Network Allocation Vector on neighboring nodes, solving the Hidden Terminal Problem).
  4. Receiver replies with **ACK** after **SIFS** (Short IFS).

### B. Controlled Access & Channelization
- **Reservation:** Stations reserve future data slots inside a preceding reservation minislot frame.
- **Polling:** Primary controller invites secondary stations (`POLL` / `SEL`) one by one; eliminates collisions.
- **Token Passing:** A special control frame (**Token**) circulates in a logical ring; only the station holding the token can transmit.
- **FDMA / TDMA / CDMA:** Partition shared spectrum by frequency bands, synchronized time slots, or orthogonal spreading codes respectively.

---

## 2. Network Layer: IPv4 Addressing & Subnetting

An **IPv4 address** is a **32-bit** logical identifier written in dotted-decimal notation (e.g., `192.168.10.25`), split into a **Network ID (NetID)** and a **Host ID (HostID)**.

### A. Classful IPv4 Addressing

| Class | Leading Bits | First Octet Range | NetID / HostID | Default Subnet Mask | Networks / Hosts per Net | Purpose |
| :---: | :---: | :---: | :---: | :--- | :--- | :--- |
| **A** | `0` | `0 – 127` (`1–126` usable) | 8 / 24 bits | `255.0.0.0` (`/8`) | $2^7 - 2 = 126$ nets / $2^{24}-2$ hosts | Very large networks (`127.x` = loopback) |
| **B** | `10` | `128 – 191` | 16 / 16 bits | `255.255.0.0` (`/16`) | $2^{14}$ nets / $2^{16}-2$ hosts | Medium-to-large networks |
| **C** | `110` | `192 – 223` | 24 / 8 bits | `255.255.255.0` (`/24`) | $2^{21}$ nets / $254$ hosts | Small LANs |
| **D** | `1110` | `224 – 239` | N/A | N/A | N/A | Multicast |
| **E** | `1111` | `240 – 255` | N/A | N/A | N/A | Experimental / Reserved |

#### Private IPv4 Ranges (RFC 1918 — Non-Routable on Public Internet)
- **Class A:** `10.0.0.0 – 10.255.255.255` (`10.0.0.0/8`)
- **Class B:** `172.16.0.0 – 172.31.255.255` (`172.16.0.0/12`)
- **Class C:** `192.168.0.0 – 192.168.255.255` (`192.168.0.0/16`)

### B. CIDR (Classless Inter-Domain Routing)
- Eliminates rigid Class A/B/C boundaries using variable prefix notation **`A.B.C.D/n`**, where $n$ is the number of network bits.
- **Usable hosts per subnet:** $2^{32 - n} - 2$ *(subtract 2 for Network ID and Broadcast Address; exception `/31` for point-to-point links)*.
- **Route Aggregation (Supernetting):** Combines multiple contiguous networks into one summary route to keep core router tables small.

### C. Subnetting: FLSM vs VLSM

- **FLSM (Fixed-Length Subnet Mask):** Divides a block into **equal-sized subnets** using the same mask. Simple, but wastes IPs if departments vary widely in size.
- **VLSM (Variable-Length Subnet Mask):** Allocates different-sized blocks from the same parent network—**always allocate the largest host requirement first** to prevent address overlap.

#### Worked VLSM Example
Given `192.168.10.0/24` (256 addresses), allocate:
1. **LAN A (100 hosts):** Needs $2^7 - 2 = 126 \ge 100$ -> **`/25`** (`255.255.255.128`)
   - Network: `192.168.10.0/25` | Usable: `.1 – .126` | Broadcast: `.127`
2. **LAN B (50 hosts):** Needs $2^6 - 2 = 62 \ge 50$ -> **`/26`** (`255.255.255.192`)
   - Network: `192.168.10.128/26` | Usable: `.129 – .190` | Broadcast: `.191`
3. **WAN Point-to-Point Link (2 hosts):** Needs $2^2 - 2 = 2$ -> **`/30`** (`255.255.255.252`)
   - Network: `192.168.10.192/30` | Usable: `.193 – .194` | Broadcast: `.195`

### D. NAT & PAT (Network Address / Port Translation)
Translates private LAN addresses to public WAN addresses at the border router:
- **Static NAT:** 1-to-1 permanent mapping (Private IP <-> Public IP).
- **Dynamic NAT:** Maps private IPs to a pool of public IPs dynamically.
- **PAT (Port Address Translation / NAT Overload):** Maps **many private `(IP, Port)` pairs** onto **one public IP** with unique source ports (most common in home/enterprise routers).

---

## 3. IPv4 Header Format & Network Layer Protocols

### A. IPv4 Header Format (20 to 60 Bytes)

```text
 0                   1                   2                   3
 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|Version|  IHL  |Type of Service|          Total Length         |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|         Identification        |Flags|      Fragment Offset    |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|  Time to Live |    Protocol   |         Header Checksum       |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                       Source IP Address                       |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                    Destination IP Address                     |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                    Options (0–40 bytes) + Padding             |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
```

- **Version (4 bits):** `0100` (`4` for IPv4).
- **IHL (4 bits):** Header length in 32-bit words (`5` = 20 bytes minimum, `15` = 60 bytes maximum).
- **Type of Service / DSCP+ECN (8 bits):** QoS priority and congestion signaling.
- **Total Length (16 bits):** Entire datagram size (header + payload), max `65,535` bytes.
- **Identification (16), Flags (3: `0|DF|MF`), Fragment Offset (13):** Used when a datagram is fragmented across links with smaller MTU (offset measured in 8-byte units).
- **Time to Live / TTL (8 bits):** Decremented by `1` at every router hop; packet is dropped at `0` (prevents infinite routing loops).
- **Protocol (8 bits):** Upper-layer protocol (`1` = ICMP, `6` = TCP, `17` = UDP).
- **Header Checksum (16 bits):** Error check over the **IPv4 header only**; recomputed at every router hop because `TTL` changes.
- **Source & Destination IP (32 bits each):** End-to-end logical addresses.

### B. ARP, RARP, BOOTP & DHCP

#### 1. ARP (Address Resolution Protocol)
Resolves a known **32-bit IPv4 address** -> **48-bit MAC address** on the local LAN:

```mermaid
sequenceDiagram
    participant A as Host A (192.168.1.10)
    participant LAN as Broadcast Domain
    participant B as Host B (192.168.1.20)
    Note over A: Checks local ARP Cache (Miss)
    A->>LAN: ARP Request (Broadcast FF:FF:FF:FF:FF:FF) "Who has 192.168.1.20?"
    LAN->>B: Delivered to all hosts on LAN
    B-->>A: ARP Reply (Unicast) "192.168.1.20 is at AA:BB:CC:11:22:33"
    Note over A: Updates ARP Cache
```

- **RARP / BOOTP:** Legacy protocols for diskless stations to resolve `MAC -> IP` (superseded by DHCP).

#### 2. DHCP (Dynamic Host Configuration Protocol — DORA)
Automatically leases IP address, subnet mask, default gateway, and DNS server (UDP ports `67` server / `68` client):

```mermaid
sequenceDiagram
    participant C as DHCP Client
    participant S as DHCP Server
    C->>S: 1. DHCP Discover (Broadcast)
    S-->>C: 2. DHCP Offer (IP + Mask + Lease)
    C->>S: 3. DHCP Request (Broadcast accept)
    S-->>C: 4. DHCP Ack (Lease finalized)
```

### C. ICMPv4 (Internet Control Message Protocol)
Layer-3 diagnostic and error-reporting protocol (carried inside IPv4 with `Protocol = 1`):
- **Echo Request (Type 8) / Echo Reply (Type 0):** Used by `ping` to test reachability and RTT.
- **Time Exceeded (Type 11):** Sent by router when `TTL == 0` (used by `traceroute`).
- **Destination Unreachable (Type 3):** Network, host, port unreachable, or fragmentation needed with `DF=1`.

---

## 4. IPv6 Addressing & Header Format

Designed to solve IPv4 exhaustion with a **128-bit address space** ($2^{128} \approx 3.4 \times 10^{38}$ addresses), simplified routing, and built-in stateless autoconfiguration (**SLAAC**).

### A. IPv6 Notation & Compression Rules
Written as 8 groups of four hex digits separated by colons (`2001:0db8:0000:0000:0000:0000:0000:0001`):
1. **Omit leading zeros** in each 16-bit group (`0db8 -> db8`, `0001 -> 1`).
2. **Compress one contiguous run of all-zero groups** with **`::`** (allowed **only once** per address to avoid ambiguity).
   - Result: `2001:db8::1`.

### B. IPv6 Address Types & Key Prefixes
IPv6 has **no Broadcast**—it uses:
- **Unicast:** One-to-one (`2000::/3` Global Unicast, `fe80::/10` Link-Local, `fc00::/7` Unique Local, `::1/128` Loopback).
- **Multicast (`ff00::/8`):** One-to-many (replaces broadcast; e.g., `ff02::1` all nodes on link).
- **Anycast:** One-to-nearest (routed to the topologically closest node sharing the address).

### C. IPv6 Fixed Base Header (40 Bytes)

Unlike IPv4's variable 20–60 byte header, IPv6 uses a **fixed 40-byte header with 8 fields** (no header checksum, no fragmentation fields in base header—moved to Extension Headers):

```text
 0                   1                   2                   3
 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|Version| Traffic Class |           Flow Label                  |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|         Payload Length        |  Next Header  |   Hop Limit   |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                                                               |
+                         Source Address                        +
|                           (128 bits)                          |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                                                               |
+                      Destination Address                      +
|                           (128 bits)                          |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
```

| Field | Size | Function |
| :--- | :---: | :--- |
| **Version** | 4 bits | Always `6` (`0110`) |
| **Traffic Class** | 8 bits | Priority / QoS (DSCP + ECN), replaces IPv4 ToS |
| **Flow Label** | 20 bits | Identifies packets belonging to the same real-time flow for consistent router handling |
| **Payload Length** | 16 bits | Length of data **after** the 40-byte base header (includes extension headers) |
| **Next Header** | 8 bits | Identifies extension header or upper-layer protocol (`6`=TCP, `17`=UDP, `58`=ICMPv6) |
| **Hop Limit** | 8 bits | Replaces IPv4 `TTL`; decremented by 1 per hop, dropped at `0` |
| **Source / Dest Address** | 128 bits each | Globally or locally scoped IPv6 addresses |

---

## 5. Network Devices & Collision / Broadcast Domains

```mermaid
flowchart LR
    H1["Host 1"] --- HUB["Hub (L1)"]
    H2["Host 2"] --- HUB
    HUB --- SW["Switch (L2)"]
    H3["Host 3"] --- SW
    SW --- RTR["Router (L3)"]
    RTR --- SW2["Switch 2 (L2)"]
    SW2 --- H4["Host 4"]
```
- **Collision Domain:** Hosts 1 & 2 share one collision domain on the Hub; each Switch port creates a **separate collision domain**.
- **Broadcast Domain:** All hosts on Switch 1 + Hub share one broadcast domain; the **Router splits broadcast domains** (LAN 1 vs LAN 2).

### Device Comparison Table

| Device | OSI Layer | Addressing Used | Core Function | Collision Domains | Broadcast Domains |
| :--- | :---: | :--- | :--- | :--- | :--- |
| **Repeater** | L1 (Physical) | None | Regenerates & amplifies attenuated signals over long cables | 1 shared | 1 shared |
| **Hub** | L1 (Physical) | None | Multiport repeater; floods incoming bits out all other ports (half-duplex) | 1 shared | 1 shared |
| **Bridge** | L2 (Data Link) | MAC (48-bit) | Connects two LAN segments and filters frames using a MAC table | Separates (per port) | 1 shared |
| **Switch** | L2 (Data Link) | MAC (48-bit) | Multiport bridge; dynamically learns `MAC -> Port`, forwards unicasts, supports full-duplex | **Separates (1 per port)** | 1 shared (unless VLANs used) |
| **Router** | L3 (Network) | IP (32/128-bit) | Routes packets across distinct networks via **Longest Prefix Match**, decrements TTL, runs NAT/ACLs | **Separates** | **Separates (1 per interface)** |
| **Gateway** | L7 / Multi-layer | Multi-protocol | Connects networks with different protocols/architectures (e.g., NAT64 IPv6<->IPv4, protocol translation) | **Separates** | **Separates** |
