# Computer Networks: Unit 3 & Unit 4 — Revision Sheet & Exam Q&A

Quick-revision guide consolidating the highest-yield algorithms, protocol headers, port numbers, formulas, comparison tables, and viva/exam questions from **Unit 3** and **Unit 4**.

- Full Unit 3 Notes: [unit3_routing_transport_application.md](unit3_routing_transport_application.md)
- Full Unit 4 Notes: [unit4_congestion_qos_networks_security.md](unit4_congestion_qos_networks_security.md)
- Unit 1–2 Simulator: [PyNetStack README](../Practical/pynetstack/README.md)
- Integrated Revision Practice & Simulator Script: [unit3_unit4_revision_practice.py](../Practical/unit3_unit4_revision_practice.py)

---

## Part A: Unit 3 Revision (Routing, Transport & Application Layers)

### 1. Routing Algorithms — Core Summary
- **Routing (Control Plane) vs. Forwarding (Data Plane):** Routing builds the network-wide routing table; Forwarding performs local per-packet Longest Prefix Match to pick the outgoing interface.
- **Optimality Principle:** If router $J$ lies on the optimal path from $I$ to $K$, the optimal path from $J$ to $K$ follows the same route. The union of optimal paths to one destination forms a loop-free **Sink Tree**.
- **Flooding & Damping:** Forwards packet on every link except incoming link. Controlled via **Hop Counter (TTL)**, **Sequence Numbers** `(Source, Seq)`, and **Selective Flooding**.
- **Hierarchical Routing (Kamoun & Kleinrock):** For $N$ routers, optimal hierarchy has $k = \ln N$ levels, shrinking table entries from $N$ down to **$e \cdot \ln N$** (trade-off: smaller tables vs. slightly suboptimal paths).

| Feature | Distance Vector Routing (DVR) | Link State Routing (LSR) |
| :--- | :--- | :--- |
| **Algorithm** | **Bellman-Ford** ($D_X(Y) = \min_V \{c(X,V) + D_V(Y)\}$) | **Dijkstra** (greedy min-heap: $O((V+E)\log V)$) |
| **Knowledge Scope** | Local (neighbors' distance vectors only) | Global (**LSDB** — full topology map) |
| **Update Content & Target** | Full routing table $\to$ **immediate neighbors** | Local link states (**LSP/LSA**) $\to$ **flooded to all** |
| **Trigger** | Periodic (e.g., every 30s in RIP) | Topology change (+ slow refresh) |
| **Convergence & Issue** | Slow; suffers from **Count-to-Infinity** | Fast; loop-free after LSDB sync |
| **Protocols** | **RIP** (max metric `16` = infinity), IGRP | **OSPF**, **IS-IS** |

- **Count-to-Infinity Fixes:** Define small infinity (`16` in RIP), **Split Horizon** (do not advertise route back on learned interface), **Poison Reverse** (advertise back with metric $\infty$), Triggered Updates & Hold-Down Timers.

### 2. Transport Layer (UDP & TCP) & Port Numbers
- **Socket Address:** `(IP Address, 16-bit Port Number)`; **TCP Connection 4-Tuple:** `(Src IP, Src Port, Dst IP, Dst Port)`.
- **Port Ranges:** `0–1023` (**Well-Known**), `1024–49151` (**Registered**), `49152–65535` (**Dynamic/Ephemeral**).

| Protocol | Port(s) | Transport | Key Fact |
| :--- | :---: | :---: | :--- |
| **FTP** | `21` (Control), `20` (Active Data) | TCP | Persistent control + non-persistent data; `PASV` is firewall-friendly |
| **SSH / Telnet** | `22` / `23` | TCP | Encrypted vs. plaintext remote terminal |
| **SMTP** | `25` / `587` | TCP | Push protocol for email; uses **MIME** for binary/non-ASCII |
| **DNS** | `53` | UDP / TCP | UDP for standard queries; TCP for zone transfers / $>512$ B |
| **DHCP** | `67` (Server), `68` (Client) | UDP | Dynamic IP assignment (`DORA` process) |
| **HTTP / HTTPS** | `80` / `443` | TCP | Stateless request/response; HTTP/1.1 persistent (`keep-alive`) |
| **POP3 / IMAP4** | `110` / `143` | TCP | Pull mail; POP3 downloads & deletes, IMAP4 syncs server folders |
| **SNMP** | `161` (Queries), `162` (Traps) | UDP | Manager/Agent + SMI + MIB (OIDs); SNMPv3 adds auth & encryption |

| Feature | UDP | TCP |
| :--- | :--- | :--- |
| **Header Size** | Fixed **8 Bytes** | **20–60 Bytes** (`Data Offset` 5–15 words) |
| **Model** | Connectionless datagrams (preserves boundaries) | Connection-oriented **byte stream** |
| **Reliability & Order** | Unreliable, unordered | Reliable (Seq, Cumulative ACK, Checksum, Retransmission) |
| **Controls** | None | Flow control (`rwnd`) + Congestion control (`cwnd`) |
| **Checksum** | Optional in IPv4, mandatory in IPv6 (uses 12B pseudo-header) | **Mandatory** (uses 12B pseudo-header) |

### 3. TCP Connection Management
- **3-Way Handshake (Establish):** `SYN (Seq=x)` $\to$ `SYN-ACK (Seq=y, Ack=x+1)` $\to$ `ACK (Seq=x+1, Ack=y+1)`. Prevents half-open connections from delayed duplicate `SYN`s.
- **4-Way Handshake (Terminate / Half-Close):** `FIN` $\to$ `ACK` (`CLOSE_WAIT` / `FIN_WAIT_2`) $\to$ `FIN` $\to$ `ACK` (`TIME_WAIT` = **$2 \times \text{MSL}$**).
- **Why `TIME_WAIT` ($2 \times \text{MSL}$)?** (1) Ensures lost final `ACK` can be retransmitted if server resends `FIN`; (2) Lets stray old packets expire before reusing the 4-tuple.
- **HTTP RTT Cost:** Non-persistent HTTP/1.0 = $2\text{ RTT} + T_{\text{tx}}$ per object; Persistent HTTP/1.1 reuses one TCP connection.

---

## Part B: Unit 4 Revision (Congestion, QoS, LAN/MAN/WAN & Security)

### 1. Congestion Control, Traffic Shaping & QoS
- **Flow Control vs. Congestion Control:** Flow control protects a single receiver's buffer (`rwnd`); Congestion control protects intermediate routers & links (`cwnd`). Effective window = $\min(\text{cwnd}, \text{rwnd})$.
- **Open-Loop (Prevention):** Retransmission, Selective Repeat window, ACK, Priority Discarding, Admission Control.
- **Closed-Loop (Reactive):** Backpressure, Choke Packet (ICMP Source Quench), Implicit Signaling (timeout/RTT), Explicit Signaling (**FECN/BECN** in Frame Relay, **ECN** in IP/TCP).

| Traffic Shaper | Output Behavior | Overflow Action | Burst Formula |
| :--- | :--- | :--- | :--- |
| **Leaky Bucket** | Strictly **constant rate $r$** (no bursts) | Excess **packets dropped** | — |
| **Token Bucket** | Allows **controlled bursts** up to $B$ | Excess **tokens discarded** | $S = \dfrac{B}{M - r}$ ($M=$ peak rate, $r=$ token rate) |

- **TCP Congestion Control Phases:**
  1. **Slow Start:** `cwnd` starts at `1 MSS`, **doubles every RTT** (exponential) until `cwnd >= ssthresh`.
  2. **Congestion Avoidance (AIMD):** `cwnd` increases linearly (`+1 MSS` per RTT).
  3. **Loss Events:**
     - **Timeout (Severe):** `ssthresh = cwnd / 2`, `cwnd = 1 MSS` $\to$ restart Slow Start.
     - **3 Duplicate ACKs (Mild — TCP Reno Fast Recovery):** `ssthresh = cwnd / 2`, `cwnd = ssthresh` $\to$ skip Slow Start, stay in linear avoidance.

- **QoS Metrics & Scheduling:** Four metrics = **Reliability, Delay, Jitter ($\Delta$ delay), Bandwidth**.
  - **FIFO:** Tail drop; bulk traffic can starve interactive flows.
  - **Priority Queuing (PQ):** Strict priority; lower queues risk **starvation**.
  - **Weighted Fair Queuing (WFQ):** Serves queues proportional to weights $w_i$ — **no starvation**.
  - **IntServ (RSVP `PATH`/`RESV`, per-flow, low scalability)** vs. **DiffServ (DSCP 6-bit, PHB per-class, high scalability)**.

### 2. LAN, MAN & WAN Architectures

| Technology | Standard / Layer | Key Mechanics & Numbers |
| :--- | :--- | :--- |
| **Ethernet** | IEEE **802.3** (L1/L2) | CSMA/CD (shared) / Full-duplex (switched); frame **64 B min** ($L_{\min} \ge 2T_p \cdot BW$), **1518 B max** (1500 B MTU) |
| **Token Bus** | IEEE **802.4** (L1/L2) | Physical bus, **logical ring**; deterministic delay via THT; 4 priority classes (`0, 2, 4, 6`) |
| **Token Ring** | IEEE **802.5** (L1/L2) | Physical star via **MAU**, logical ring; 4/16 Mbps Differential Manchester; Active Monitor cleans orphan frames |
| **DQDB** | IEEE **802.6** (MAN) | Dual unidirectional buses (A & B); **53-byte slots** (`5B+48B`); `REQ`/`BUSY` bits form distributed FIFO queue |
| **Frame Relay** | WAN (L1/L2 LAPF) | Faster than X.25 (drops bad frames, no L3/hop recovery); **10-bit DLCI**; **CIR**, $B_c$, $B_e$, **DE bit**, **FECN/BECN** |
| **ATM** | B-ISDN WAN | **53-byte fixed cell** (`5B header + 48B payload`) for low jitter; **VPI/VCI** (`UNI` vs `NNI`), **HEC**, **AAL1–5** |
| **SONET / SDH** | Optical Physical TDM | **STS-1 / OC-1** = $9 \times 90\text{ B} = 810\text{ B}$ every $125\ \mu\text{s}$ ($8000\text{ Hz}$) = **$51.84\text{ Mbps}$**; **STS-3 / STM-1** = $155.52\text{ Mbps}$; self-healing rings recover in **$< 50\text{ ms}$** |

### 3. Network Security & Cryptography
- **Goals:** **CIA Triad** (Confidentiality $\to$ Encryption, Integrity $\to$ Hash/MAC, Availability $\to$ Redundancy/Anti-DDoS) + **Authentication** + **Non-Repudiation** (Digital Signatures).
- **Passive Attacks** (Eavesdropping, Traffic Analysis — hard to detect, prevent via encryption) vs. **Active Attacks** (Masquerade/Spoofing, Replay, MITM Modification, DoS/DDoS — easier to detect, mitigate via IDS/Firewalls/Auth).
- **Firewalls:** Stateless Packet Filter (L3/L4) $\to$ Stateful Inspection (tracks connection table) $\to$ Circuit-Level Gateway (L5, SOCKS) $\to$ Application Proxy (L7, inspects payload) $\to$ NGFW (DPI + IPS). **DMZ** isolates public servers from the internal LAN.
- **Kerckhoffs's Principle:** Security must depend solely on secrecy of the **key**, not the algorithm.

| Feature | Symmetric Key (Secret Key) | Asymmetric Key (Public Key) |
| :--- | :--- | :--- |
| **Keys** | 1 shared secret key $K$ | 2 keys: Public $(e,n)$ + Private $(d,n)$ |
| **Key Scaling** | $O(n^2)$ pairwise keys ($\frac{n(n-1)}{2}$) | $O(n)$ key pairs |
| **Speed & Use** | Very fast; **bulk encryption** | Slow; **key exchange & digital signatures** |
| **Non-Repudiation** | No | **Yes** (sign with Private Key) |
| **Algorithms** | **AES** (128-bit block; 128/192/256-bit key), DES (56-bit, broken), 3DES | **RSA**, Diffie-Hellman, ECC (256-bit $\approx$ 3072-bit RSA) |

- **RSA Formulas:** Pick primes $p, q \implies n = pq,\ \phi(n) = (p-1)(q-1)$; pick $e$ with $\gcd(e, \phi(n)) = 1$; find $d \equiv e^{-1} \pmod{\phi(n)}$.
  $$\text{Encrypt: } C = M^e \bmod n \qquad \text{Decrypt: } M = C^d \bmod n$$
  *(Example: $p=3, q=11 \implies n=33, \phi=20, e=3, d=7$; for $M=4$: $C = 4^3 \bmod 33 = 31$, $31^7 \bmod 33 = 4$.)*

---

## High-Yield Viva / Exam Questions (Quick Answers)

1. **Why is Dijkstra's algorithm unsuitable for links with negative weights, whereas Bellman-Ford handles them?**
   Dijkstra greedily marks the minimum tentative node as permanent assuming future edges cannot reduce its cost. With negative weights, an unexplored path could later yield a smaller total cost.
2. **Why does TCP use a 3-way handshake instead of a 2-way handshake, and why is `TIME_WAIT` set to $2 \times \text{MSL}$?**
   A 2-way handshake cannot reject delayed duplicate `SYN` packets from earlier sessions, creating half-open server connections. `TIME_WAIT = 2 * MSL` guarantees the final `ACK` can be re-sent if lost and ensures stale segments vanish before reusing the 4-tuple.
3. **Compare Leaky Bucket and Token Bucket when traffic is idle and then sends a sudden burst.**
   Leaky Bucket wastes idle time and always emits packets at a fixed rate (dropping queue overflow). Token Bucket saves tokens during idle periods up to capacity $B$, allowing an immediate burst of duration $S = \frac{B}{M - r}$ before settling to average rate $r$.
4. **Why does ATM fix cell size at 53 bytes (`5B header + 48B payload`) instead of variable-length packets?**
   Small fixed-size cells bound queuing jitter for real-time voice/video (a large data packet cannot stall a voice cell) and enable deterministic hardware switching in ASICs.
5. **Why does HTTPS/TLS combine both Asymmetric and Symmetric cryptography instead of using RSA for everything?**
   Asymmetric crypto solves key distribution and server authentication via certificates, but modular exponentiation is orders of magnitude slower than AES. TLS therefore uses asymmetric crypto (RSA/ECDHE) only during the handshake to agree on a session key, then switches to symmetric crypto (AES-GCM/ChaCha20) for bulk data.
