# Computer Networks: Unit 3 — Routing Algorithms, Transport Layer & Application Layer

Related links: [Unit 1 Notes](./unit1_osi_physical_datalink.md) | [Unit 2 Notes](./unit2_mac_network_devices.md) | [Unit 4 Notes](./unit4_congestion_qos_networks_security.md) | [PyNetStack Simulator](../Practical/pynetstack/README.md)

---

## Syllabus Topics Covered

1. **Routing Algorithms:** [Introduction to Routing](#1-introduction-to-routing) · [Shortest Path Algorithm (Dijkstra)](#2-shortest-path-algorithm-dijkstras-algorithm) · [Flooding](#3-flooding) · [Hierarchical Routing](#4-hierarchical-routing) · [Distance Vector & Link State Routing](#5-distance-vector-routing-dvr--link-state-routing-lsr)
2. **Transport Layer:** [Functions & Services](#6-transport-layer-functions-and-services) · [Process-to-Process Communication](#7-process-to-process-communication) · [UDP](#8-user-datagram-protocol-udp) · [TCP](#9-transmission-control-protocol-tcp) · [TCP Connection Management](#10-tcp-connection-management)
3. **Application Layer:** [Functions & Services](#11-application-layer-functions-and-services) · [DNS](#12-domain-name-system-dns) · [Email (SMTP, POP3, IMAP, MIME)](#13-electronic-mail-email) · [FTP](#14-file-transfer-protocol-ftp) · [HTTP](#15-hypertext-transfer-protocol-http) · [SNMP](#16-simple-network-management-protocol-snmp)

---

# Part A: Routing Algorithms (Network Layer)

## 1. Introduction to Routing

**Routing** is the Network Layer (Layer 3) process of selecting an optimal path across a network of interconnected routers so packets travel efficiently from a source host to a destination host.

- **Routing vs. Forwarding:**
  - **Routing (Control Plane):** Building and maintaining the routing table across the network using routing algorithms/protocols.
  - **Forwarding (Data Plane):** Local per-packet action at a router—looking up the destination IP in the routing table (using **Longest Prefix Match**) and pushing the packet to the matching outgoing interface.

### Desirable Properties of a Routing Algorithm
1. **Correctness & Simplicity:** Must deliver packets accurately without overly complex state overhead.
2. **Robustness:** Must handle topology changes, link failures, and node crashes gracefully without resetting the whole network.
3. **Stability:** Must converge to a steady set of paths without oscillating endlessly.
4. **Fairness & Optimality:** Must balance resources fairly across users while minimizing cost (hops, delay, bandwidth).

### Classification of Routing Algorithms

```mermaid
flowchart TB
    R["Routing Algorithms"]
    R --> NA["Non-Adaptive (Static Routing)"]
    R --> AD["Adaptive (Dynamic Routing)"]

    NA --> NA1["Shortest Path (Static Graph)"]
    NA --> NA2["Flooding"]

    AD --> AD1["Centralized (SDN / RCC)"]
    AD --> AD2["Isolated (Hot Potato / Backward Learning)"]
    AD --> AD3["Distributed (Distance Vector & Link State)"]
```

| Feature | Non-Adaptive (Static) Routing | Adaptive (Dynamic) Routing |
| :--- | :--- | :--- |
| **Route Selection** | Precomputed offline and downloaded to routers | Dynamically updated based on current topology & traffic |
| **Adaptability** | Does not react automatically to link/node failures | Automatically reroutes around failures & congestion |
| **Overhead** | Very low CPU and bandwidth overhead | Higher overhead (routing control packets + computation) |
| **Examples** | Static routes, Flooding, Shortest path on fixed graph | **RIP** (Distance Vector), **OSPF** (Link State), **BGP** |

### The Optimality Principle (Sink Tree)
- **Statement:** If router $J$ lies on the optimal path from router $I$ to router $K$, then the optimal path from $J$ to $K$ also follows the exact same route.
- **Sink Tree:** The union of optimal paths from all sources to a single destination forms a tree rooted at the destination, called a **sink tree** (contains no loops).

---

## 2. Shortest Path Algorithm (Dijkstra's Algorithm)

The network is modeled as a weighted graph $G = (V, E)$, where vertices $V$ are routers and edge weights represent link cost (hop count, propagation delay, physical distance, or inverse bandwidth: $\text{Cost} = \frac{10^8}{\text{Bandwidth}}$).

**Dijkstra's Algorithm** is a **greedy** single-source shortest path algorithm that finds the minimum-cost path from a source router $s$ to every other router in the network (requires non-negative link weights).

### Algorithm Steps
1. Initialize distance `dist[s] = 0` and `dist[v] = ∞` for all other vertices $v \in V$. Mark all nodes **Unvisited** (tentative).
2. Pick the unvisited node $u$ with the **smallest tentative distance** `dist[u]` and mark it **Visited / Permanent**.
3. **Relax** all unvisited neighbors $v$ of $u$:
   $$\text{if } \text{dist}[u] + w(u, v) < \text{dist}[v], \quad \text{update } \text{dist}[v] = \text{dist}[u] + w(u, v), \; \text{parent}[v] = u$$
4. Repeat steps 2–3 until all reachable nodes are marked permanent.

### Worked Example (Source = `A`)

```text
        (2)           (3)
    A ─────── B ──────────── D
    │         │            ╱ │
 (6)│      (1)│        (2)╱  │(1)
    │         │         ╱    │
    C ─────── E ──────       F
        (4)      (5)   ╲(4)──┘
```
Edges: `A-B(2)`, `A-C(6)`, `B-E(1)`, `B-D(3)`, `C-E(4)`, `D-E(2)`, `D-F(1)`, `E-F(4)`.

| Step | Visited Set | Picked (`u`) | `dist[A]` | `dist[B]` | `dist[C]` | `dist[D]` | `dist[E]` | `dist[F]` |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Init | `{}` | — | `0` | `∞` | `∞` | `∞` | `∞` | `∞` |
| 1 | `{A}` | **A (0)** | `0` | `2 (A)` | `6 (A)` | `∞` | `∞` | `∞` |
| 2 | `{A, B}` | **B (2)** | `0` | `2 (A)` | `6 (A)` | `5 (B)` | `3 (B)` | `∞` |
| 3 | `{A, B, E}` | **E (3)** | `0` | `2 (A)` | `6 (A)` | `5 (B)` | `3 (B)` | `7 (E)` |
| 4 | `{A, B, E, D}` | **D (5)** | `0` | `2 (A)` | `6 (A)` | `5 (B)` | `3 (B)` | **`6 (D)`** |
| 5 | `{A, B, E, D, C}` | **C (6)** | `0` | `2 (A)` | `6 (A)` | `5 (B)` | `3 (B)` | `6 (D)` |
| 6 | `{A, B, E, D, C, F}` | **F (6)** | `0` | `2 (A)` | `6 (A)` | `5 (B)` | `3 (B)` | `6 (D)` |

**Final Shortest Paths from `A`:** `A -> B (2)`, `A -> B -> E (3)`, `A -> B -> D (5)`, `A -> C (6)`, `A -> B -> D -> F (6)`.

- **Time Complexity:** $O(V^2)$ using a simple array; **$O((V + E) \log V)$** using a binary min-heap / priority queue.

---

## 3. Flooding

**Flooding** is a static routing technique in which every incoming packet is forwarded out on **every outgoing link except the one it arrived on**.

```text
         ┌──► [B] ──► [D]
[S] ──► [A]
         └──► [C] ──► [D]   (D receives duplicates unless damped)
```

### Loop & Duplicate Prevention Techniques
Uncontrolled flooding generates an exponential storm of packets. Three mechanisms damp it:
1. **Hop Counter (TTL):** Each packet carries a hop counter decremented at every router; when it hits `0`, the packet is discarded (ideally initialized to network diameter).
2. **Sequence Numbers:** Each router records `(Source Router, Sequence Number)` pairs it has already seen and silently drops duplicate packets.
3. **Selective Flooding:** Routers forward packets **only on lines going roughly in the direction** of the destination rather than every single link.

| Advantages | Disadvantages |
| :--- | :--- |
| Guarantees finding the **shortest possible path** (first copy to arrive took fastest path) | Generates massive **duplicate traffic** and wastes bandwidth |
| Extremely **robust** (works even when multiple nodes/links fail; needs no routing tables) | Causes network congestion and high router CPU/buffer load |
| Ideal for **broadcasting** control info (e.g., **OSPF Link State Advertisements**) | Vulnerable to DoS / packet amplification without strict TTL |

---

## 4. Hierarchical Routing

As a network grows to thousands or millions of routers, a **flat routing table** (one entry per router) consumes huge memory, CPU cycles, and bandwidth for routing updates.

**Hierarchical Routing** divides the network into **Regions** (and further into **Clusters**, **Zones**, **Areas**):
- Each router knows **full topological details** for routers inside its **own region**.
- For routers in **other regions**, it keeps only **one summary entry per remote region** (pointing to the border/gateway router).

```mermaid
flowchart LR
    subgraph R1["Region 1"]
        R1A["1A"] --- R1B["1B"]
        R1B --- R1C["1C"]
    end
    subgraph R2["Region 2"]
        R2A["2A"] --- R2B["2B"]
    end
    subgraph R3["Region 3"]
        R3A["3A"] --- R3B["3B"]
    end
    R1B --- R2A
    R1C --- R3A
    R2B --- R3B
```

- **Kamoun & Kleinrock Table Size Result:** For a network of $N$ routers organized into an optimal hierarchy of **$k = \ln N$** levels, the routing table size per router shrinks from $N$ entries down to approximately:
  $$\text{Optimal Table Entries} \approx e \cdot \ln N$$
  *(Example: For $N = 720$ routers, flat routing needs `720` entries per router; a 3-level hierarchy of 8 zones × 9 clusters × 10 routers needs only $10 + 9 + 8 = 27$ entries!)*
- **Trade-off:** Huge reduction in routing table size and update traffic at the cost of **slightly suboptimal (longer) paths** across region boundaries.

---

## 5. Distance Vector Routing (DVR) & Link State Routing (LSR)

### A. Distance Vector Routing (DVR) — Bellman-Ford Algorithm (e.g., RIP)

Each router maintains a **Distance Vector (routing table)** listing `(Destination, Cost, Next Hop)` for every destination in the network.

#### Three Core Phases of DVR
1. **Initialization:** Each router initially knows only the cost to its **directly connected neighbors** (`cost = 0` to self, `∞` to non-neighbors).
2. **Sharing:** Periodically (e.g., every **30 seconds** in RIP), each router sends its **entire distance vector** to its **immediate neighbors only**.
3. **Updating (Bellman-Ford Equation):** When router $X$ receives a vector from neighbor $V$, it recalculates:
   $$D_X(Y) = \min_{V \in \text{Neighbors}(X)} \left\{ c(X, V) + D_V(Y) \right\}$$

#### Worked DVR Update Example
Suppose `A —(2)— B —(3)— C` and `A —(10)— C`:
- Initially, `A`'s vector = `{A:0, B:2, C:10}`, `B`'s vector = `{A:2, B:0, C:3}`.
- When `A` receives `B`'s vector, `A` checks route to `C` via `B`: `c(A,B) + D_B(C) = 2 + 3 = 5 < 10`.
- `A` updates its table: `(Dest: C, Cost: 5, Next Hop: B)`.

#### The Count-to-Infinity Problem in DVR
DVR reacts fast to **good news** (shorter paths) but very slowly to **bad news** (link failures):
- Suppose `A —(1)— B —(1)— C`. Initially `B` reaches `A` in `1` hop; `C` reaches `A` via `B` in `2` hops.
- Now link `A–B` breaks! `B` sets `dist[A] = ∞`, **before** `C` knows.
- `C` advertises `dist[A] = 2` to `B`. Not knowing `C`'s path goes *through `B`*, `B` updates `dist[A] = 2 + 1 = 3` (via `C`).
- Next cycle, `C` sees `B` has `3` and updates `dist[A] = 3 + 1 = 4`, then `5`, `6`, ... looping until **Infinity**!

**Fixes for Count-to-Infinity:**
1. **Defining Infinity:** Cap maximum metric at a small number (e.g., **RIP defines `16` as unreachable / infinity**).
2. **Split Horizon:** Never advertise a route back onto the **same interface** from which it was learned (`C` will not tell `B` about `A`).
3. **Split Horizon with Poison Reverse:** Advertise the route back to the source neighbor with metric **`∞` (16)** so the neighbor immediately knows that path is invalid.
4. **Triggered Updates & Hold-Down Timers:** Broadcast changes immediately instead of waiting 30s, and freeze updates briefly after a link goes down.

---

### B. Link State Routing (LSR) — Dijkstra's Algorithm (e.g., OSPF, IS-IS)

In Link State Routing, every router learns the **complete global map** of the network rather than trusting neighbors' secondhand tables.

#### Five Steps of Link State Routing
1. **Discover Neighbors:** Send `HELLO` packets on each interface to identify directly connected routers.
2. **Measure Link Cost:** Estimate cost (delay via `ECHO` packet RTT, or static interface bandwidth metric).
3. **Build Link State Packet (LSP):** Construct a packet containing `[Router ID | Sequence No. | Age | List of (Neighbor, Cost)]`.
4. **Flood LSPs Reliably:** Broadcast the LSP to **all routers** in the area/network using controlled flooding (checked via Sequence Number & Age so loops stop).
5. **Compute Shortest Path Tree:** Once every router holds the identical **Link State Database (LSDB)**, each router independently runs **Dijkstra's Algorithm** to build its own routing table.

### Distance Vector vs. Link State Comparison

| Feature | Distance Vector Routing (DVR) | Link State Routing (LSR) |
| :--- | :--- | :--- |
| **Underlying Algorithm** | **Bellman-Ford Algorithm** | **Dijkstra's Shortest Path Algorithm** |
| **Network Knowledge** | Local view (knows only neighbors' vectors) | **Global view** (complete topology LSDB) |
| **What is Sent?** | Entire routing table | Only local link states (**LSP / LSA**) |
| **Sent to Whom?** | **Immediate neighbors** only | **Flooded to all routers** in area |
| **When Sent?** | Periodically (e.g., every 30s) | Only on topology change (+ slow refresh) |
| **Convergence Speed** | Slow; suffers from **Count-to-Infinity** | **Fast**; loop-free after convergence |
| **CPU & Memory Usage** | Low | Higher (stores full graph + runs Dijkstra) |
| **Protocols** | **RIP (v1/v2)**, IGRP | **OSPF**, **IS-IS** |

---

# Part B: Transport Layer (Layer 4)

## 6. Transport Layer Functions and Services

While the Network Layer (IP) provides **host-to-host** (best-effort) delivery between machines, the **Transport Layer** provides **end-to-end process-to-process** delivery between running applications.

### Core Functions
1. **Process-to-Process Delivery:** Routes segments to the exact application process using **Port Numbers**.
2. **Multiplexing & Demultiplexing:**
   - *Multiplexing (Sender):* Collects data from multiple application sockets, adds transport headers, and passes segments to IP.
   - *Demultiplexing (Receiver):* Inspects destination port (and source IP/port for TCP) to deliver data to the right socket.
3. **Segmentation & Reassembly:** Splits large application messages into transport segments (bounded by **MSS**) and reassembles them in order at the receiver.
4. **Connection Control:** Supports both **connectionless** (UDP) and **connection-oriented** (TCP) communication.
5. **Flow Control:** Prevents a fast sender from overwhelming a slow receiver's buffer (end-to-end **Sliding Window**).
6. **Error Control:** Detects corrupted, lost, or out-of-order segments via **Checksums**, **Sequence Numbers**, **ACKs**, and **Retransmission**.
7. **Congestion Control:** Throttles transmission rate when the underlying network becomes congested (`cwnd` in TCP).

---

## 7. Process-to-Process Communication

```text
Application Process (Browser) ──► Port 54321 ──┐                    ┌──► Port 80  ──► Web Server Process
Application Process (DNS)     ──► Port 51200 ──┼──► IP: 10.0.0.2 ═══╪══► Port 53  ──► DNS Server Process
                                                    (Host-to-Host)       (Process-to-Process)
```

- **Socket Address:** Uniquely identifies an application endpoint across the Internet as the pair **`(IP Address, 16-bit Port Number)`** (e.g., `93.184.216.34:443`).
- A **TCP Connection** is uniquely identified by a **4-tuple**: `(Source IP, Source Port, Destination IP, Destination Port)`.

### IANA Port Number Ranges (16-bit: `0` to `65535`)

| Range | Category | Usage & Key Examples |
| :--- | :--- | :--- |
| **`0 – 1023`** | **Well-Known Ports** | Assigned to core system services (`20/21` FTP, `22` SSH, `25` SMTP, `53` DNS, `67/68` DHCP, `80` HTTP, `110` POP3, `143` IMAP, `161/162` SNMP, `443` HTTPS) |
| **`1024 – 49151`** | **Registered Ports** | Assigned to user applications / vendor servers (`3306` MySQL, `5432` PostgreSQL, `8080` HTTP Alt) |
| **`49152 – 65535`** | **Dynamic / Ephemeral Ports** | Short-lived client ports assigned automatically by the OS |

---

## 8. User Datagram Protocol (UDP)

**UDP** is a **connectionless, unreliable, lightweight** transport protocol that adds minimal overhead on top of IP. It preserves message boundaries (each `sendto()` produces one datagram).

### UDP Header Format (Fixed 8 Bytes)

```text
 0                   1                   2                   3
 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|          Source Port          |       Destination Port        |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|         UDP Length            |         UDP Checksum          |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                        Payload / Data ...                     |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
```

| Field | Size | Purpose |
| :--- | :---: | :--- |
| **Source Port** | 16 bits | Port of sending process (`0` if reply not needed) |
| **Destination Port** | 16 bits | Port of receiving process |
| **UDP Length** | 16 bits | Total datagram length (**8-byte header + data**), min `8`, max `65,535` bytes |
| **UDP Checksum** | 16 bits | Optional in IPv4 (mandatory in IPv6); computed over **12-byte IP Pseudo-Header + UDP Header + Data** |

- **Pseudo-Header:** Includes Source IP, Dest IP, Protocol (`17`), and UDP Length—verifies the datagram arrived at the right host & protocol without modifying the wire header.
- **Why Use UDP?** Zero handshake latency (1 RTT vs 2+ RTT), no head-of-line blocking, small 8-byte header, supports **Broadcast/Multicast**.
- **Applications:** DNS, DHCP, SNMP, TFTP, VoIP, Live Video Streaming, Online Multiplayer Gaming, QUIC (HTTP/3).

---

## 9. Transmission Control Protocol (TCP)

**TCP** is a **connection-oriented, reliable, full-duplex, byte-stream** transport protocol. Applications write an unstructured stream of bytes, which TCP packages into segments.

### TCP Header Format (20 Bytes Minimum to 60 Bytes Maximum)

```text
 0                   1                   2                   3
 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|          Source Port          |       Destination Port        |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                        Sequence Number                        |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                    Acknowledgment Number                      |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
| Data  |  Res  |N|C|E|U|A|P|R|S|F|                             |
|Offset |       |S|W|C|R|C|S|S|Y|I|        Window Size          |
| (4b)  |  (3b) | |R|E|G|K|H|T|N|N|                             |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|           Checksum            |         Urgent Pointer        |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                    Options (0–40 bytes) + Padding             |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
```

| Field | Size | Description |
| :--- | :---: | :--- |
| **Source / Dest Port** | 16 bits each | Identifies sending and receiving application endpoints |
| **Sequence Number** | 32 bits | Byte number of the **first data byte** in this segment (random **ISN** during `SYN`) |
| **Acknowledgment Number** | 32 bits | **Cumulative ACK:** next sequence byte expected by receiver (valid when `ACK = 1`) |
| **Data Offset (HLEN)** | 4 bits | Header length in **32-bit words** (`5` = 20 bytes min, `15` = 60 bytes max) |
| **Control Flags** | 6 core bits | **`URG`** (Urgent data), **`ACK`** (Ack valid), **`PSH`** (Push immediately to app), **`RST`** (Reset/abort), **`SYN`** (Synchronize seq nums), **`FIN`** (Finish/close) *(plus `NS/CWR/ECE` for ECN)* |
| **Window Size (`rwnd`)** | 16 bits | Receiver's advertised buffer capacity (in bytes) for **Flow Control** (max 65,535 bytes unless Window Scale option used) |
| **Checksum** | 16 bits | **Mandatory** error detection over Pseudo-Header + TCP Header + Data |
| **Urgent Pointer** | 16 bits | Offset from Sequence Number marking end of urgent data (when `URG = 1`) |
| **Options** | 0–40 bytes | **MSS** (Max Segment Size), **Window Scaling**, **SACK** (Selective ACK), **Timestamps** |

### TCP vs. UDP Comparison

| Feature | TCP | UDP |
| :--- | :--- | :--- |
| **Connection Type** | Connection-oriented (3-way handshake) | Connectionless |
| **Reliability** | Reliable (ACKs, sequence nums, retransmission) | Unreliable (best-effort, no ACKs) |
| **Ordering** | Guarantees in-order byte delivery | No ordering guaranteed |
| **Header Size** | 20–60 bytes | Fixed 8 bytes |
| **Flow & Congestion Control** | Yes (`rwnd` sliding window + `cwnd`) | None |
| **Data Model** | Byte-stream (no message boundaries) | Datagram-oriented (preserves boundaries) |
| **Communication** | Unicast (point-to-point) only | Unicast, Broadcast, Multicast |
| **Speed / Overhead** | Slower (setup + ACK + state overhead) | Faster, minimal latency |
| **Use Cases** | HTTP/HTTPS, FTP, SMTP, SSH | DNS, DHCP, VoIP, Video Streaming, SNMP |

---

## 10. TCP Connection Management

TCP connections have three phases: **Establishment (3-Way Handshake)**, **Data Transfer**, and **Termination (4-Way Handshake)**.

### A. Connection Establishment: Three-Way Handshake

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server
    Note over C,S: Server in LISTEN state
    C->>S: 1. SYN (SYN=1, Seq = x)
    Note over C: SYN_SENT
    S-->>C: 2. SYN-ACK (SYN=1, ACK=1, Seq = y, Ack = x+1)
    Note over S: SYN_RCVD
    C->>S: 3. ACK (ACK=1, Seq = x+1, Ack = y+1)
    Note over C,S: ESTABLISHED (Full-Duplex Data Transfer Begins)
```

1. **Step 1 (`SYN`):** Client picks a random **Initial Sequence Number (ISN)** $x$, sets `SYN=1`, sends segment to server (`SYN` consumes `1` sequence number).
2. **Step 2 (`SYN-ACK`):** Server allocates buffers, picks its own ISN $y$, sets `SYN=1, ACK=1`, and sets `Ack = x + 1`.
3. **Step 3 (`ACK`):** Client confirms server's ISN with `ACK=1, Ack = y + 1` (can piggyback initial application data).

> [!NOTE]
> **Why 3-Way and not 2-Way?** A 2-way handshake fails if a delayed duplicate `SYN` from an old connection reaches the server—the server would allocate resources and enter a **half-open connection** waiting forever for a client that never meant to open a new session.
> **SYN Flood Attack:** Attacker sends thousands of `SYN`s with spoofed IPs and never sends Step 3 `ACK`, exhausting server `SYN_RCVD` backlog (mitigated via **SYN Cookies**).

### B. Connection Termination: Four-Way Handshake (`FIN`)

Because TCP is **full-duplex**, each direction must be closed independently (**Half-Close** is allowed):

```mermaid
sequenceDiagram
    participant C as Client (Active Closer)
    participant S as Server (Passive Closer)
    C->>S: 1. FIN (FIN=1, Seq = u)
    Note over C: FIN_WAIT_1
    S-->>C: 2. ACK (ACK=1, Ack = u+1)
    Note over S: CLOSE_WAIT (Server can still send data)
    Note over C: FIN_WAIT_2
    S-->>C: 3. FIN (FIN=1, Seq = v)
    Note over S: LAST_ACK
    C->>S: 4. ACK (ACK=1, Ack = v+1)
    Note over C: TIME_WAIT (Wait 2 * MSL)
    Note over S: CLOSED
    Note over C: CLOSED (after 2*MSL timer)
```

- **Why `TIME_WAIT` ($2 \times \text{MSL}$)?**
  1. Ensures the final `ACK` reaches the server (if lost, server retransmits `FIN` and client can re-`ACK`).
  2. Allows any stray old segments from this connection to expire in the network before the `(IP, Port)` 4-tuple is reused (**MSL** = Maximum Segment Lifetime, typically 30s–2min).
- **Abrupt Termination (`RST`):** Sending a segment with `RST=1` immediately tears down the connection without waiting for `FIN`/`ACK` (used on crashes or invalid ports).

### C. TCP State Transition Summary

```mermaid
stateDiagram-v2
    [*] --> CLOSED
    CLOSED --> LISTEN: Passive Open (Server)
    CLOSED --> SYN_SENT: Active Open / send SYN
    LISTEN --> SYN_RCVD: recv SYN / send SYN+ACK
    SYN_SENT --> ESTABLISHED: recv SYN+ACK / send ACK
    SYN_RCVD --> ESTABLISHED: recv ACK
    ESTABLISHED --> FIN_WAIT_1: Close / send FIN
    FIN_WAIT_1 --> FIN_WAIT_2: recv ACK
    FIN_WAIT_2 --> TIME_WAIT: recv FIN / send ACK
    TIME_WAIT --> CLOSED: Timeout (2 * MSL)
    ESTABLISHED --> CLOSE_WAIT: recv FIN / send ACK
    CLOSE_WAIT --> LAST_ACK: Close / send FIN
    LAST_ACK --> CLOSED: recv ACK
```

---

# Part C: Application Layer (Layer 7)

## 11. Application Layer Functions and Services

The **Application Layer** is the topmost layer in both OSI and TCP/IP models, providing direct network services to user applications and end users.

### Key Services
1. **Network Virtual Terminal (NVT):** Software emulation of a physical terminal for remote login (**Telnet**, **SSH**).
2. **File Transfer, Access & Management:** Upload, download, and manage remote files (**FTP**, **SFTP**, **TFTP**).
3. **Mail Services:** Email composition, routing, storage, and retrieval (**SMTP**, **POP3**, **IMAP**).
4. **Directory Services:** Distributed name-to-IP and resource lookup (**DNS**, **LDAP**).
5. **World Wide Web & Management:** Hypertext document exchange (**HTTP/HTTPS**) and device monitoring (**SNMP**).

### Application Architectures
- **Client-Server:** Always-on **Server** with fixed IP serves requests from **Clients** (e.g., Web/HTTP, DNS, Email).
- **Peer-to-Peer (P2P):** Peers act simultaneously as clients and servers without relying on a central server; self-scaling (e.g., BitTorrent).

---

## 12. Domain Name System (DNS)

**DNS** is a distributed, hierarchical directory service that translates human-readable domain names (e.g., `www.geeksforgeeks.org`) into IP addresses (`UDP Port 53` for standard queries; `TCP Port 53` for zone transfers or responses > 512 bytes).

### A. Domain Name Space (Inverted Tree Hierarchy)

```text
                        [ . ]  (Root)
             ┌────────────┼────────────┐
          [ com ]      [ org ]      [ edu ]   (Top-Level Domains / TLD)
             │            │
        [ google ]  [ geeksforgeeks ]         (Second-Level Domains)
             │            │
          [ www ]     [ write ]               (Subdomains / Hosts)
```

- **FQDN (Fully Qualified Domain Name):** Complete path from host up to the root ending in a dot, e.g., `www.geeksforgeeks.org.`.
- **Generic TLDs (gTLDs):** `.com`, `.org`, `.edu`, `.net`, `.gov`.
- **Country-Code TLDs (ccTLDs):** `.in`, `.uk`, `.jp`, `.de`.
- **Inverse Domain (`in-addr.arpa`):** Maps IP address back to domain name (Reverse DNS).

### B. DNS Resolution: Recursive vs. Iterative Queries

```mermaid
sequenceDiagram
    participant H as Client Host
    participant L as Local Resolver (ISP)
    participant R as Root Server (.)
    participant T as TLD Server (.org)
    participant A as Authoritative Server (geeksforgeeks.org)

    H->>L: 1. Recursive Query: "IP of www.geeksforgeeks.org?"
    L->>R: 2. Iterative Query
    R-->>L: Referral: Ask .org TLD Server
    L->>T: 3. Iterative Query
    T-->>L: Referral: Ask Authoritative NS
    L->>A: 4. Iterative Query
    A-->>L: Final Answer: IP Address + TTL
    L-->>H: 5. Final IP Address (cached at Local Resolver)
```

- **Recursive Query:** Client asks the resolver to **do all the work** and return only the final IP (or error).
- **Iterative Query:** Contacted server returns **either the answer** (if known/cached) **or a referral** to the next lower server in the tree.

### C. Key DNS Resource Records (RRs)

| Record Type | Meaning | Example Value |
| :---: | :--- | :--- |
| **`A`** | Maps hostname -> **IPv4** address (32-bit) | `geeksforgeeks.org -> 52.85.x.x` |
| **`AAAA`** | Maps hostname -> **IPv6** address (128-bit) | `example.com -> 2606:2800::1` |
| **`CNAME`** | Canonical Name (alias -> true hostname) | `www.site.com -> site.com` |
| **`MX`** | Mail Exchange (mail server + priority) | `10 mail.domain.com` |
| **`NS`** | Authoritative Name Server for a zone | `ns1.cloudflare.com` |
| **`PTR`** | Pointer record for Reverse DNS (`IP -> Name`) | `4.4.8.8.in-addr.arpa -> dns.google` |

---

## 13. Electronic Mail (Email)

### Email Architecture & Agents
1. **User Agent (UA):** Email client (Thunderbird, Gmail web/app) for composing and reading messages.
2. **Message Transfer Agent (MTA):** Transfers mail between sender, mail servers, and recipient mail server using **SMTP**.
3. **Message Access Agent (MAA):** Pulls messages from the recipient's mailbox server to the recipient's UA using **POP3** or **IMAP**.

```mermaid
flowchart LR
    UA1["Sender UA"] -->|"SMTP (587/25)"| MTA1["Sender Mail Server (MTA)"]
    MTA1 -->|"SMTP (25) Push"| MTA2["Receiver Mail Server (MTA/Mailbox)"]
    MTA2 -->|"POP3 (110) / IMAP (143) Pull"| UA2["Receiver UA"]
```

### Key Email Protocols
- **SMTP (Simple Mail Transfer Protocol — TCP Port 25 / 587):**
  - **Push protocol** used to send mail from `UA -> MTA` and `MTA -> MTA`.
  - Uses readable ASCII commands: `HELO/EHLO`, `MAIL FROM:<...>`, `RCPT TO:<...>`, `DATA`, `QUIT`.
  - Limitation: Originally designed for **7-bit NVT ASCII** text only.
- **MIME (Multipurpose Internet Mail Extensions):**
  - Software layer/headers (`MIME-Version`, `Content-Type`, `Content-Transfer-Encoding`) that encodes non-ASCII text, images, audio, video, and attachments (via **Base64** / Quoted-Printable) into 7-bit ASCII for transport over SMTP.
- **POP3 vs. IMAP4 (Pull Protocols):**

| Feature | POP3 (TCP Port 110) | IMAP4 (TCP Port 143) |
| :--- | :--- | :--- |
| **Storage Model** | Downloads mail to client (typically deletes from server) | **Keeps mail on server**, syncs state across devices |
| **Folders & Search** | Local folders only; no server-side search | Supports **server-side folders**, flags, & search |
| **Partial Fetch** | Must download entire message + attachments | Can inspect **headers first** before downloading body |
| **Multi-Device Use** | Poor (mail scattered per device) | **Ideal** for phone + laptop + webmail |

---

## 14. File Transfer Protocol (FTP)

**FTP** transfers files reliably between heterogeneous hosts (different OS, character sets, directory structures) using **two separate TCP connections**:

```mermaid
sequenceDiagram
    participant C as FTP Client
    participant S as FTP Server
    Note over C,S: Control Connection (TCP Port 21) — Persistent
    C->>S: USER / PASS / PORT or PASV / RETR file.txt
    S-->>C: 220 Ready / 331 Password / 150 Opening Data Conn
    Note over C,S: Data Connection (TCP Port 20 in Active) — Non-Persistent
    S->>C: File bytes transferred & Data Connection closed
    S-->>C: 226 Transfer Complete
```

1. **Control Connection (TCP Port 21):** Remains open (**persistent**) throughout the entire FTP session to carry ASCII commands (`USER`, `PASS`, `LIST`, `RETR`, `STOR`, `QUIT`) and 3-digit reply codes (`200`, `220`, `226`, `530`).
2. **Data Connection (TCP Port 20 in Active Mode):** Opened **per file/directory transfer** and closed immediately afterward (**non-persistent**).

### Active Mode vs. Passive Mode (`PASV`)

| Aspect | Active Mode (Default) | Passive Mode (`PASV`) |
| :--- | :--- | :--- |
| **Who initiates Data Connection?** | **Server** (from port `20` -> client's ephemeral port) | **Client** (from client port -> server's advertised high port) |
| **Command Sent** | Client sends `PORT h1,h2,h3,h4,p1,p2` | Client sends `PASV`; Server replies with port |
| **Firewall Friendliness** | **Blocked often** by client NAT/firewalls (inbound connection) | **Firewall-friendly** (all connections outbound from client) |

- **FTP Data Types:** **ASCII** (text line-ending translation), **Binary / Image** (raw bit-for-bit copy for executables/images), **EBCDIC**.
- **Anonymous FTP:** Public access using username `anonymous` and email as password.

---

## 15. Hypertext Transfer Protocol (HTTP)

**HTTP** is the **stateless**, application-layer request-response protocol powering the World Wide Web, running over **TCP Port 80** (**HTTPS** wraps HTTP inside **TLS/SSL** on **TCP Port 443**).

### Non-Persistent vs. Persistent HTTP
- **Non-Persistent HTTP (HTTP/1.0):** Opens a **new TCP connection for every single object** (HTML, each image, CSS). Cost per object = $2\text{ RTT} + T_{\text{transmit}}$ (1 RTT for TCP handshake + 1 RTT for HTTP request/response).
- **Persistent HTTP (HTTP/1.1 / HTTP/2):** Keeps the TCP connection open (`Connection: keep-alive`) to fetch multiple objects sequentially or **pipelined**, saving repeated handshake & slow-start delays.

### HTTP Methods & Properties

| Method | Purpose | Safe? | Idempotent? |
| :--- | :--- | :---: | :---: |
| **`GET`** | Retrieve a resource from server (no body) | Yes | Yes |
| **`HEAD`** | Retrieve response headers only (diagnostics/caching check) | Yes | Yes |
| **`POST`** | Submit data to create/process a resource | No | No |
| **`PUT`** | Replace/upload a resource at a target URI | No | Yes |
| **`DELETE`** | Remove the specified resource | No | Yes |

### HTTP Status Code Classes
- **`1xx` (Informational):** Request received, continuing (`100 Continue`, `101 Switching Protocols`).
- **`2xx` (Success):** Action succeeded (`200 OK`, `201 Created`, `204 No Content`).
- **`3xx` (Redirection):** Further action needed (`301 Moved Permanently`, `302 Found`, `304 Not Modified`).
- **`4xx` (Client Error):** Bad syntax or unauthorized (`400 Bad Request`, `401 Unauthorized`, `403 Forbidden`, `404 Not Found`).
- **`5xx` (Server Error):** Server failed valid request (`500 Internal Server Error`, `502 Bad Gateway`, `503 Service Unavailable`).

### State & Performance Helpers
- **Cookies:** Since HTTP is **stateless**, servers send `Set-Cookie` headers and clients return `Cookie` headers to maintain sessions, logins, and carts.
- **Web Caching (Proxy Server):** Stores copies of recently requested objects closer to clients, reducing user latency and WAN link traffic (validated using `If-Modified-Since` -> `304 Not Modified`).

---

## 16. Simple Network Management Protocol (SNMP)

**SNMP** is an application-layer framework for monitoring, configuring, and troubleshooting network devices (routers, switches, servers, printers) over **UDP**.

### Core Architecture Components
1. **SNMP Manager (NMS):** Central host/console that queries agents, alters configurations, and receives alerts.
2. **SNMP Agent:** Background software running on every managed device that collects local metrics and answers manager requests.
3. **SMI (Structure of Management Information):** Rules defining data types and how managed objects are named.
4. **MIB (Management Information Base):** Hierarchical tree database of **Managed Objects** identified by **OIDs** (Object Identifiers, e.g., `1.3.6.1.2.1.1.3` for `sysUpTime`).

```mermaid
flowchart LR
    MGR["SNMP Manager (NMS)"] -->|"UDP Port 161: Get / GetNext / Set"| AGT["SNMP Agent + MIB (Router/Switch)"]
    AGT -->|"UDP Port 161: GetResponse"| MGR
    AGT -.->|"UDP Port 162: Trap (Async Alert)"| MGR
```

### SNMP Operations (PDUs)

| Message / PDU | Direction | Transport Port | Purpose |
| :--- | :---: | :---: | :--- |
| **`GetRequest`** | Manager -> Agent | UDP `161` | Read one or more specific MIB variable values |
| **`GetNextRequest`** | Manager -> Agent | UDP `161` | Read the next OID in the MIB tree (used to walk tables) |
| **`GetBulkRequest`** | Manager -> Agent | UDP `161` | *(SNMPv2c/v3)* Fetch large blocks of table rows efficiently |
| **`SetRequest`** | Manager -> Agent | UDP `161` | Modify a MIB variable (configure device remotely) |
| **`GetResponse`** | Agent -> Manager | UDP `161` | Returns requested values or error status |
| **`Trap`** | Agent -> Manager | **UDP `162`** | Unsolicited alert sent when an event occurs (link down, reboot) |

- **SNMP Versions:** **SNMPv1** (plain community strings), **SNMPv2c** (adds `GetBulkRequest` & `InformRequest`), **SNMPv3** (adds **authentication & encryption** for secure management).
