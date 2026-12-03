# Computer Networks: Unit 4 — Congestion Control, QoS, LAN/MAN/WAN Architectures & Network Security

Related links: [Unit 1 Notes](./unit1_osi_physical_datalink.md) | [Unit 2 Notes](./unit2_mac_network_devices.md) | [Unit 3 Notes](./unit3_routing_transport_application.md) | [PyNetStack Simulator](../Practical/pynetstack/README.md)

---

## Syllabus Topics Covered

1. **Congestion Control & QoS:** [Congestion Control](#1-congestion-control) · [Leaky Bucket & Token Bucket](#2-traffic-shaping-leaky-bucket-vs-token-bucket) · [TCP Congestion Control](#3-tcp-congestion-control) · [Quality of Service (QoS)](#4-quality-of-service-qos) · [QoS Improving Techniques](#5-qos-improving-techniques)
2. **LAN, MAN & WAN Architectures:** [LAN: Ethernet, Token Bus, Token Ring](#6-lan-architectures-ethernet-token-bus-token-ring) · [MAN: DQDB (IEEE 802.6)](#7-man-architecture-dqdb-ieee-8026) · [WAN: Frame Relay](#8-wan-architecture-frame-relay) · [WAN: ATM](#9-wan-architecture-atm-asynchronous-transfer-mode) · [WAN: SONET / SDH](#10-wan-architecture-sonet--sdh)
3. **Network Security:** [Security Goals](#11-network-security-goals) · [Types of Attacks](#12-types-of-attacks-passive-vs-active) · [Firewalls](#13-firewalls) · [Introduction to Cryptography](#14-introduction-to-cryptography) · [Symmetric & Asymmetric Key Ciphers](#15-types-of-ciphers-symmetric-vs-asymmetric-key)

---

# Part A: Congestion Control & Quality of Service (QoS)

## 1. Congestion Control

**Network Congestion** occurs when the offered load (packets injected into the network) exceeds the available capacity of routers and links, causing router queues to grow, packet delays to spike, buffers to overflow, and packets to drop.

- **Congestion Collapse:** When dropped packets trigger aggressive sender retransmissions, useful throughput (**Goodput**) drops sharply toward zero even though offered load keeps rising.

```text
Throughput                                  Delay
   ▲     Ideal (Infinite buffer/BW)            ▲         Congestion Knee
   │        ╱──────────────                    │              │     ╱
   │       ╱                                   │              │    ╱
   │      ╱   Actual (Congestion               │              │   ╱
   │     ╱     Collapse!)                      │              │  ╱
   │    ╱         ╲                            │      ────────┴─╱
   └───────────────────────► Offered Load      └──────────────────────► Offered Load
```

### Flow Control vs. Congestion Control

| Feature | Flow Control | Congestion Control |
| :--- | :--- | :--- |
| **Scope** | Point-to-point (between **one sender and one receiver**) | Network-wide (protects **all intermediate routers & links**) |
| **Goal** | Prevent fast sender from overflowing receiver buffer (`rwnd`) | Prevent aggregate traffic from overloading subnet (`cwnd`) |
| **Layers** | Data Link Layer & Transport Layer | Network Layer & Transport Layer |

### Categories of Congestion Control

```mermaid
flowchart TB
    CC["Congestion Control Policies"]
    CC --> OL["Open-Loop (Prevention — Before Congestion)"]
    CC --> CL["Closed-Loop (Removal — After Congestion)"]

    OL --> OL1["Retransmission Policy"]
    OL --> OL2["Window Policy (Selective Repeat)"]
    OL --> OL3["Acknowledgment Policy"]
    OL --> OL4["Discarding Policy (Drop less critical)"]
    OL --> OL5["Admission Control"]

    CL --> CL1["Backpressure (Hop-by-hop slowdown)"]
    CL --> CL2["Choke Packet (Router -> Source warning)"]
    CL --> CL3["Implicit Signaling (Timeout / RTT spike)"]
    CL --> CL4["Explicit Signaling (FECN / BECN / ECN)"]
```

- **Open-Loop (Preventative):** Designs the network to prevent congestion beforehand using careful retransmission timers, **Selective Repeat** instead of Go-Back-N, delayed/piggybacked ACKs, priority discarding (e.g., audio drop), and **Admission Control** (reject new virtual circuits if network is near capacity).
- **Closed-Loop (Reactive):**
  1. **Backpressure:** Congested router tells its **upstream neighbor** to slow down, propagating backward hop-by-hop to the source.
  2. **Choke Packet:** Congested router sends an explicit control packet directly back to the **source** telling it to cut its sending rate (e.g., ICMP Source Quench).
  3. **Implicit Signaling:** No special packet—source infers congestion from **packet loss or rising RTT**.
  4. **Explicit Signaling:** Routers mark a bit inside passing data packets—**BECN** (Backward) or **FECN** (Forward) in Frame Relay, or **ECN** in IP/TCP.

---

## 2. Traffic Shaping: Leaky Bucket vs. Token Bucket

**Traffic Shaping** regulates the average rate and burstiness of data entering a network so traffic adheres to a Service Level Agreement (SLA).

### A. Leaky Bucket Algorithm
- **Analogy:** A bucket with a tiny hole at the bottom leaks water at a **strictly constant rate** regardless of how fast bursty water is poured in; excess water overflows and spills.
- **Mechanism:** Incoming variable-rate packets enter a finite FIFO queue of size $B$. Packets are transmitted onto the network at a **constant fixed output rate** $r$. If a packet arrives when the queue is full, it is **discarded**.
- **Limitation:** Does **not** permit bursts even if the network has been idle for a long time.

### B. Token Bucket Algorithm
- **Analogy:** A bucket generates **tokens** at a constant rate $r$ up to a maximum capacity $B$. Sending a packet (or byte) requires **removing a token**.
- **Mechanism:**
  - During idle periods, tokens accumulate up to capacity $B$.
  - When a burst arrives, the host can transmit **immediately at peak rate** using saved tokens, then settles down to sustained rate $r$.
  - **Max Burst Size Equation:** For peak transmit rate $M$, bucket capacity $B$, token rate $r$, and burst duration $S$:
    $$B + r \cdot S = M \cdot S \implies S = \frac{B}{M - r}$$

```text
Leaky Bucket (Smooths bursts completely)        Token Bucket (Allows controlled bursts)
  Bursty Input ──► [ FIFO Queue (B) ]             Tokens @ rate r ──► [ Bucket (max B) ]
                         │                                                    │ (1 token/pkt)
                         ▼ Constant Rate r        Bursty Input ───────────────┴──► Burst up to B,
                   Smooth Output                                                   Avg rate r
```

| Feature | Leaky Bucket | Token Bucket |
| :--- | :--- | :--- |
| **Output Pattern** | Strictly **constant rate** (never bursts) | Allows **controlled bursts** up to bucket size $B$ |
| **Idle Credit** | Idle time is wasted (no credit saved) | Idle time saves tokens (up to $B$) for future bursts |
| **Overflow Action** | Excess **packets are dropped** | Excess **tokens are discarded** (packets queue or drop) |
| **Best Suited For** | Fixed-rate links (e.g., ATM CBR) | Variable-rate data networks (IP/Ethernet/Frame Relay) |

---

## 3. TCP Congestion Control

TCP maintains a **Congestion Window (`cwnd`)** alongside the receiver's flow-control window (`rwnd`). The effective sending window is $\min(\text{cwnd}, \text{rwnd})$.

1. **Slow Start:** Starts with `cwnd = 1 MSS` and **doubles `cwnd` every RTT** (exponential growth: `1 -> 2 -> 4 -> 8...`) until `cwnd` reaches **Slow Start Threshold (`ssthresh`)**.
2. **Congestion Avoidance (AIMD — Additive Increase, Multiplicative Decrease):** Above `ssthresh`, `cwnd` grows **linearly** (`+1 MSS` per RTT) to probe gently for bandwidth.
3. **Congestion Detection:**
   - **Timeout (Severe Congestion — Tahoe/Reno):** Sets `ssthresh = cwnd / 2`, resets `cwnd = 1 MSS`, and restarts Slow Start.
   - **3 Duplicate ACKs (Mild Congestion — Fast Retransmit & Fast Recovery in TCP Reno):** Retransmits missing segment immediately without waiting for timeout, sets `ssthresh = cwnd / 2`, sets `cwnd = ssthresh` (skips Slow Start), and resumes linear growth.

---

## 4. Quality of Service (QoS)

**Quality of Service (QoS)** is the ability of a network to provide predictable, prioritized performance for different traffic flows (voice, video, real-time control, bulk data).

### Four Core Flow Characteristics
1. **Reliability:** Percentage of packets delivered without loss or corruption (critical for Email/Banking/File Transfer; moderate tolerance in voice).
2. **Delay (Latency):** Total end-to-end time from packet departure to arrival (propagation + transmission + queuing + processing).
3. **Jitter:** Variation in packet inter-arrival delay ($\text{Max Delay} - \text{Min Delay}$). High jitter ruins real-time audio/video even if average delay is low.
4. **Bandwidth (Throughput):** Minimum guaranteed data rate required by an application.

| Application | Reliability | Delay Sensitivity | Jitter Sensitivity | Bandwidth Need |
| :--- | :---: | :---: | :---: | :---: |
| **Email / File Transfer** | **High** | Low | Low | Low–Medium |
| **Web Browsing** | **High** | Medium | Low | Medium |
| **VoIP (Voice)** | Low–Medium | **High (< 150 ms)** | **Very High** | Low (64 kbps) |
| **Video Conferencing** | Low–Medium | **High** | **Very High** | **High** |

---

## 5. QoS Improving Techniques

### A. Packet Scheduling Techniques (At Router Output Queues)
1. **FIFO Queuing (First-In, First-Out):** Single queue; packets leave in arrival order. Full queue causes **Tail Drop**. Simple, but greedy bulk flows can starve interactive flows.
2. **Priority Queuing (PQ):** Packets are sorted into priority classes (High, Medium, Low). Router always empties higher-priority queues first. **Drawback:** Lower-priority traffic can suffer **starvation**.
3. **Weighted Fair Queuing (WFQ):** Creates separate queues per flow/class and services them in weighted round-robin fashion—each queue receives bandwidth proportional to its weight $w_i$, **preventing starvation** while giving priority traffic larger shares.

### B. Resource Reservation & Admission Control
- **RSVP (Resource Reservation Protocol):** Receiver-driven signaling protocol where the sender transmits `PATH` messages downstream and receivers send `RESV` messages upstream to lock in bandwidth/buffer reservations at each router (**soft state**, refreshed periodically).
- **Admission Control:** Routers check available resources before accepting a new flow; if capacity cannot meet the requested QoS without hurting existing flows, the new request is rejected.

### C. QoS Architectures: IntServ vs. DiffServ

| Feature | Integrated Services (IntServ) | Differentiated Services (DiffServ) |
| :--- | :--- | :--- |
| **Granularity** | **Per-flow** (individual TCP/UDP session) | **Per-class / Aggregate** (traffic grouped into classes) |
| **Signaling** | Explicit end-to-end signaling via **RSVP** | No signaling; uses **DSCP (6-bit)** in IP header ToS/Traffic Class |
| **Router Behavior** | Routers store state for every active flow | Edge marks packets; Core applies **PHB** (Per-Hop Behavior: EF, AF, Best-Effort) |
| **Scalability** | **Low** (fails at Internet core scale) | **High** (standard in modern ISP/enterprise backbones) |

---

# Part B: LAN, MAN & WAN Architectures

## 6. LAN Architectures: Ethernet, Token Bus, Token Ring

### A. Ethernet (IEEE 802.3)
The dominant LAN standard worldwide. Classic shared-bus Ethernet uses **CSMA/CD** (1-persistent) and **Manchester encoding**, while modern switched Ethernet runs **full-duplex** over UTP/Fiber with zero collisions.

#### IEEE 802.3 Ethernet Frame Format

```text
┌──────────┬─────┬──────────┬──────────┬───────────┬─────────────────────┬───────────┐
│ Preamble │ SFD │ Dest MAC │ Src MAC  │ Length /  │   Data & Padding    │ CRC / FCS │
│ (7 Bytes)│(1 B)│ (6 Bytes)│ (6 Bytes)│ Type (2B) │  (46 – 1500 Bytes)  │ (4 Bytes) │
└──────────┴─────┴──────────┴──────────┴───────────┴─────────────────────┴───────────┘
```
- **Preamble (`7B`) + SFD (`1B`, `10101011`):** Clock synchronization and Start-of-Frame Delimiter.
- **Min/Max Frame Size (excluding Preamble+SFD):** **64 Bytes** minimum (padded if data < 46 B to satisfy CSMA/CD collision detection $L_{\min} \ge 2 T_p \cdot BW$), **1518 Bytes** maximum (1500 B MTU).
- **Speed Generations:** Standard Ethernet (`10 Mbps`), Fast Ethernet (`100 Mbps`, 802.3u), Gigabit Ethernet (`1 Gbps`, 802.3z/ab), 10-Gigabit Ethernet (`10 Gbps`, 802.3ae, full-duplex fiber/twisted pair only).

### B. Token Bus (IEEE 802.4)
- **Physical Topology:** **Bus / Tree** (75-ohm broadband coaxial cable).
- **Logical Topology:** **Ring** — stations are ordered by decreasing MAC address; a control frame (**Token**) passes sequentially around the logical ring.
- **Working:** Only the station holding the token can transmit, up to a bounded **Token Holding Time (THT)**, guaranteeing **deterministic maximum waiting delay**.
- **Priority Support:** Defines 4 priority classes (`0, 2, 4, 6`). Used historically in factory automation (**MAP** — Manufacturing Automation Protocol).

### C. Token Ring (IEEE 802.5)
- **Physical Topology:** Physical **Star** wired through a central **MAU (Multistation Access Unit)** forming a **Logical/Physical Ring**.
- **Encoding & Speed:** Differential Manchester encoding at `4 Mbps` or `16 Mbps`.
- **Frames:**
  - **3-Byte Free Token (`SD | AC | ED`):** Circulates continuously. A station wishing to send flips the `T` (Token) bit in `AC` to convert it into a **Start-of-Frame** and appends data.
  - **Active Monitor Station:** One designated station removes endlessly circulating orphan frames, regenerates lost tokens, and provides the master ring clock.

### LAN Standards Comparison

| Feature | Ethernet (IEEE 802.3) | Token Bus (IEEE 802.4) | Token Ring (IEEE 802.5) |
| :--- | :--- | :--- | :--- |
| **Physical Topology** | Bus (legacy) / Star (switched) | Linear Bus / Tree | Star-wired Ring (via MAU) |
| **Access Method** | **CSMA/CD** (contention) | **Token Passing** (logical ring) | **Token Passing** (physical ring) |
| **Collisions** | Possible on shared media | **Collision-free** | **Collision-free** |
| **Delay Guarantee** | Non-deterministic under heavy load | **Deterministic** | **Deterministic** |
| **Priority Mechanism** | None in classic 802.3 | 4 classes (`0, 2, 4, 6`) | 8 priority levels (via `AC` byte) |

---

## 7. MAN Architecture: DQDB (IEEE 802.6)

**DQDB (Distributed Queue Dual Bus)** is the IEEE 802.6 Metropolitan Area Network (MAN) standard designed to cover city-wide distances (~50 km) at high speed, carrying voice, video, and data.

```text
Bus A (Head A) ──[Slot Gen A]──►──[N1]──►──[N2]──►──[N3]──►──[Terminator]
Bus B (Terminator) ◄──[N1]──◄──[N2]──◄──[N3]──◄──[Slot Gen B]── (Head B)
```

### Key Architectural Features
1. **Dual Unidirectional Buses:** **Bus A** carries slots left-to-right; **Bus B** carries slots right-to-left. Every node taps onto **both buses**.
2. **Head of Bus (HOB):** Slot generator at the head of each bus continuously emits **53-byte fixed slots** (`5B header + 48B payload`, intentionally compatible with ATM).
3. **Two Slot Types:**
   - **PA (Pre-Arbitrated):** Reserved for constant-bit-rate **isochronous** traffic (voice/video).
   - **QA (Queued Arbitrated):** Used for bursty packet data via a **Distributed Queue**.
4. **Distributed Queue Operation (`REQ` & `BUSY` bits):**
   - To send a packet downstream on **Bus A**, node $N$ sends a **`REQ` (Request)** bit **upstream on Bus B** so upstream nodes know someone is waiting.
   - Each node maintains two counters—**Request Counter (`RQ`)** (tracks downstream requests) and **Countdown Counter (`CD`)** (tracks how many queued upstream/downstream requests must pass before it can grab an empty `BUSY=0` slot). This makes all distributed stations behave like a **single fair global FIFO queue** with near-100% channel utilization.

---

## 8. WAN Architecture: Frame Relay

**Frame Relay** is a streamlined, high-speed, **connection-oriented packet-switched WAN protocol** operating at Layer 1 and Layer 2 (LAPF — Link Access Procedure for Frame-Mode Bearer Services), replacing legacy **X.25**.

### Why Frame Relay is Faster than X.25
- Designed for reliable digital/optical lines, Frame Relay **eliminates Layer 3 routing overhead and hop-by-hop error/flow recovery** inside the WAN switches.
- Switches only check the **FCS (CRC)**; corrupted frames are simply **dropped** silently (upper-layer TCP handles retransmission).

### Key Concepts
- **Virtual Circuits (VCs):**
  - **PVC (Permanent Virtual Circuit):** Pre-configured fixed path between two sites (always up).
  - **SVC (Switched Virtual Circuit):** Dynamically established on demand and torn down after use.
- **DLCI (Data Link Connection Identifier):** A **10-bit local identifier** in the Frame Relay header that identifies a specific VC on a link (like a virtual port number; only locally significant).
- **Bandwidth & Congestion Parameters:**
  - **CIR (Committed Information Rate):** Guaranteed average data rate (bps) the ISP promises to deliver.
  - **$B_c$ (Committed Burst) & $B_e$ (Excess Burst):** Data allowed within CIR and above CIR during temporary bursts.
  - **DE (Discard Eligibility) Bit:** Packets exceeding CIR get `DE = 1`, meaning switches drop them **first** if congestion occurs.
  - **FECN / BECN:** Explicit congestion bits set by switches to warn downstream receivers (`FECN`) or upstream senders (`BECN`) to slow down.

---

## 9. WAN Architecture: ATM (Asynchronous Transfer Mode)

**ATM** is a high-speed, connection-oriented **cell-switching** technology created for **B-ISDN** (Broadband ISDN) to carry **voice, video, and data** simultaneously over one unified network with strict QoS guarantees.

### Fixed 53-Byte ATM Cell Structure

```text
┌──────────────────────────────┬────────────────────────────────────────┐
│       Header (5 Bytes)       │            Payload (48 Bytes)          │
└──────────────────────────────┴────────────────────────────────────────┘
```
- **Why 53-Byte Fixed Cells?** Small fixed cells ensure **predictable low jitter** for real-time voice/video (a huge data packet never blocks a voice packet) and allow **ultra-fast hardware switching** in ASICs. *(48 bytes was a compromise between US 64-byte and European 32-byte proposals.)*

### Addressing & Interfaces
- **VPI (Virtual Path Identifier)** & **VCI (Virtual Channel Identifier):** Hierarchical virtual circuit labels inside the 5-byte header.
- **UNI (User-Network Interface):** Between user end-device and ATM switch (includes 4-bit `GFC` flow control, 8-bit `VPI`, 16-bit `VCI`, `PT`, `CLP`, `HEC`).
- **NNI (Network-Network Interface):** Between two ATM switches (`GFC` bits repurposed to expand `VPI` to 12 bits).
- **CLP (Cell Loss Priority):** `1-bit` flag indicating cells eligible to be dropped first during congestion.
- **HEC (Header Error Control):** `8-bit` CRC protecting the **5-byte header only**.

### ATM Protocol Reference Model (3 Layers)
1. **Physical Layer:** Bit transmission over SONET/optical/copper media.
2. **ATM Layer:** Cell routing/switching via VPI/VCI tables, cell multiplexing, and header generation.
3. **ATM Adaptation Layer (AAL):** Segments upper-layer variable data into 48-byte payloads and reassembles them (**SAR** & **CS** sublayers):
   - **AAL1:** Constant Bit Rate (CBR) — voice/uncompressed video.
   - **AAL2:** Variable Bit Rate Real-Time (VBR-RT) — compressed audio/video.
   - **AAL3/4 & AAL5:** Data traffic (**AAL5 / SEAL** is lightweight and carries IP packets over ATM).

---

## 10. WAN Architecture: SONET / SDH

**SONET (Synchronous Optical Networking)** (ANSI, North America) and **SDH (Synchronous Digital Hierarchy)** (ITU-T, International) are global physical-layer standards for **synchronous optical Time-Division Multiplexing (TDM)** over fiber.

### Rate Hierarchy

| SONET Electrical | SONET Optical | SDH Equivalent | Data Rate |
| :---: | :---: | :---: | :---: |
| **STS-1** | **OC-1** | — | **`51.84 Mbps`** (Base rate) |
| **STS-3** | **OC-3** | **STM-1** | **`155.52 Mbps`** |
| **STS-12** | **OC-12** | **STM-4** | **`622.08 Mbps`** |
| **STS-48** | **OC-48** | **STM-16** | **`2.488 Gbps`** |
| **STS-192** | **OC-192** | **STM-64** | **`9.953 Gbps`** |

### STS-1 Frame Format (`810 Bytes` every `125 µs`)
- Organized logically as a **9 rows × 90 columns** byte matrix = **810 bytes**.
- Transmitted **8,000 times per second** ($1 / 125\ \mu\text{s} = 8000\text{ Hz}$ — matching PCM voice sampling!):
  $$\text{Bit Rate} = 810\text{ bytes} \times 8\text{ bits/byte} \times 8000\text{ frames/s} = \mathbf{51.84\text{ Mbps}}$$
- **First 3 Columns (27 Bytes):** Transport Overhead (**Section Overhead** = rows 1–3; **Line Overhead** = rows 4–9).
- **Remaining 87 Columns (783 Bytes):** **SPE (Synchronous Payload Envelope)** carrying user payload + 1 column of **Path Overhead**.

### Four SONET Layers & Self-Healing Rings
1. **Photonic Layer:** Converts electrical bits to optical laser pulses (fiber specs).
2. **Section Layer:** Framing, scrambling, error monitoring between adjacent **Repeaters/Regenerators**.
3. **Line Layer:** Multiplexing & synchronization between **Add-Drop Multiplexers (ADMs)** and protection switching.
4. **Path Layer:** End-to-end payload mapping between **STS Multiplexers** (source to destination).
- **Self-Healing Rings (UPSR / BLSR):** Dual counter-rotating fiber rings automatically reroute traffic in **< 50 ms** if a fiber cable is cut.

---

# Part C: Network Security

## 11. Network Security Goals

Information & network security rests on the **CIA Triad** plus three extended assurance properties:

```mermaid
flowchart TB
    SEC["Network Security Goals"]
    SEC --> C["Confidentiality (Prevent unauthorized reading -> Encryption)"]
    SEC --> I["Integrity (Prevent unauthorized alteration -> Hashing / MAC)"]
    SEC --> A["Availability (Ensure continuous uptime -> Redundancy / Anti-DDoS)"]
    SEC --> EX["Extended Goals: Authentication · Non-Repudiation · Access Control"]
```

1. **Confidentiality:** Only authorized entities can read sensitive data (achieved via **encryption** and access controls).
2. **Integrity:** Data arrives accurately without unauthorized modification, deletion, or injection (achieved via **cryptographic hashes** like SHA-256 and digital signatures).
3. **Availability:** Systems, services, and bandwidth remain accessible to legitimate users whenever needed (protected via firewalls, load balancers, failover, DDoS mitigation).
4. **Authentication:** Verifying the true identity of a communicating user or host (passwords, certificates, MFA).
5. **Non-Repudiation:** Ensuring a sender cannot falsely deny having sent a message or signed a transaction (achieved via **Digital Signatures**).

---

## 12. Types of Attacks (Passive vs. Active)

### A. Passive Attacks
The attacker **observes, intercepts, or monitors** transmissions without altering data or disrupting system operation. **Hard to detect**, so defense focuses on **prevention (encryption)**.
1. **Release of Message Contents (Eavesdropping / Sniffing):** Reading unencrypted emails, passwords, or files on the wire.
2. **Traffic Analysis:** Even when messages are encrypted, observing **who talks to whom, packet frequency, and packet lengths** to deduce sensitive patterns.

### B. Active Attacks
The attacker **modifies data streams, injects false messages, or disrupts resources**. Threatens **Integrity, Availability, and Authentication**; usually detectable via logs/IDS.
1. **Masquerade (Spoofing):** Attacker pretends to be a trusted/authorized entity (e.g., IP spoofing, phishing).
2. **Replay Attack:** Capturing a valid authenticated message/token and retransmitting it later to gain unauthorized effect.
3. **Modification of Messages (Man-in-the-Middle / MITM):** Intercepting and altering parts of a legitimate message before forwarding it.
4. **Denial of Service (DoS / DDoS):** Flooding a server or link with bogus traffic (e.g., **SYN Flood**, Ping of Death, botnet HTTP floods) so legitimate users are denied access.

| Aspect | Passive Attack | Active Attack |
| :--- | :--- | :--- |
| **Impact on Data** | Reads/monitors only; **no modification** | **Alters, injects, replays, or blocks** data |
| **Primary Target** | **Confidentiality** | **Integrity, Availability, Authenticity** |
| **Detection** | Very difficult (leaves no trace) | Easier to detect (anomalies/logs/errors) |
| **Defense Focus** | **Prevention** (strong encryption, VPN) | **Detection & Recovery** (IDS, Firewalls, Auth) |
| **Examples** | Wiretapping, Sniffing, Traffic Analysis | MITM, Spoofing, Replay, DoS/DDoS |

---

## 13. Firewalls

A **Firewall** is a hardware or software security barrier placed between a **trusted internal network** and an **untrusted external network (Internet)** to inspect and filter traffic according to configured security policies.

```text
[ Internet ] ◄────► [ External Firewall ] ◄────► [ DMZ (Web/Mail Servers) ]
                                                        │
                                          [ Internal Firewall ]
                                                        │
                                              [ Trusted LAN ]
```
*(**DMZ — Demilitarized Zone:** A semi-trusted isolated subnet hosting public-facing servers so a compromised web server cannot directly access the internal corporate LAN.)*

### Types of Firewalls

| Firewall Type | OSI Layer | How It Works | Pros & Cons |
| :--- | :---: | :--- | :--- |
| **Packet Filtering (Stateless)** | L3 / L4 | Inspects each packet header independently (Src/Dst IP, Port, Protocol, Flags) against ACL rules | **Very fast**, low cost; cannot inspect payload or track TCP session state |
| **Stateful Inspection** | L3 / L4 (+ state) | Maintains a **State Table** of active connections (e.g., tracks 3-way handshake) | Blocks unsolicited inbound packets; moderate overhead |
| **Circuit-Level Gateway** | L5 (Session) | Validates TCP handshaking/sessions without inspecting payload; relays traffic (e.g., SOCKS) | Hides internal IPs; cannot detect app-level malware |
| **Application-Level Gateway (Proxy)** | **L7 (Application)** | Terminates client connection, inspects **full application payload** (HTTP/FTP/SMTP), opens separate server connection | **Deepest security** & caching; slower, requires proxy per app |
| **Next-Gen Firewall (NGFW)** | L3–L7 | Combines stateful inspection + **Deep Packet Inspection (DPI)** + **IPS** + App control | High protection against modern threats; higher cost |

- **Limitations of Firewalls:** Cannot block attacks bypassing the firewall (infected USB drives, rogue internal Wi-Fi), **insider threats**, or malicious encrypted payloads unless TLS inspection is enabled.

---

## 14. Introduction to Cryptography

**Cryptography** is the science of transforming readable information (**Plaintext**) into unreadable form (**Ciphertext**) to protect secrecy, integrity, and authenticity.

### Key Terminology
- **Plaintext ($P$):** Original readable message.
- **Ciphertext ($C$):** Scrambled unreadable message.
- **Encryption ($E_K(P) = C$):** Process of converting Plaintext to Ciphertext using a key $K$.
- **Decryption ($D_K(C) = P$):** Recovering Plaintext from Ciphertext using a key.
- **Cryptanalysis:** Art/science of breaking ciphers without knowing the key.
- **Kerckhoffs's Principle:** A cryptosystem should remain secure even if the **algorithm is completely public**—only the **Key** needs to be secret.

### Classical Cipher Techniques (Building Blocks)
1. **Substitution Techniques** *(replace characters/symbols with others)*:
   - **Caesar Cipher (Additive):** Shift each letter by $k$ positions mod 26:
     $$C = (P + k) \bmod 26, \qquad P = (C - k) \bmod 26$$
     *Example ($k = 3$):* `HELLO` -> `KHOOR` *(easily broken by brute-force of 25 keys or frequency analysis)*.
   - **Monoalphabetic Cipher:** Fixed arbitrary 1-to-1 permutation of 26 letters ($26!$ keys, still vulnerable to letter frequency analysis).
   - **Playfair & Polyalphabetic (Vigenère) Ciphers:** Encrypt digrams or vary the shift across positions using a repeating keyword to flatten letter frequencies.
2. **Transposition Techniques** *(rearrange letter positions without changing characters)*:
   - **Rail Fence Cipher:** Write text diagonally across $r$ rails and read row-by-row.
   - **Columnar Transposition:** Write plaintext row-wise into a matrix of width $n$ and read columns in a key-defined permutation order.
- **Stream Cipher vs. Block Cipher:** Stream ciphers encrypt **1 bit or byte at a time** using a keystream (e.g., RC4, ChaCha20); Block ciphers encrypt fixed-size **blocks** (e.g., 64-bit DES, 128-bit AES).

---

## 15. Types of Ciphers: Symmetric vs. Asymmetric Key

### A. Symmetric Key Ciphers (Secret-Key Cryptography)
Uses the **exact same single shared key $K$** for both encryption and decryption.

```text
Plaintext ──► [ Encrypt (K) ] ──► Ciphertext ──► [ Decrypt (K) ] ──► Plaintext
                                     ▲
                     (Same secret key K shared securely)
```

- **Major Algorithms:**
  - **DES (Data Encryption Standard):** Legacy 64-bit block cipher, **56-bit effective key**, 16-round Feistel network (now insecure against brute force).
  - **3DES (Triple DES):** Applies DES three times (112/168-bit effective key) — slow, deprecated.
  - **AES (Advanced Encryption Standard / Rijndael):** Current gold standard; **128-bit block size** with **128 / 192 / 256-bit keys** (`10 / 12 / 14` rounds of SubBytes, ShiftRows, MixColumns, AddRoundKey).
- **Pros:** **Extremely fast** (orders of magnitude faster than asymmetric), ideal for bulk data encryption.
- **Cons:** **Key Distribution Problem** (how to share $K$ safely beforehand? $n$ users need $\frac{n(n-1)}{2}$ pairwise keys) and **no Non-Repudiation** (both parties hold the same key).

### B. Asymmetric Key Ciphers (Public-Key Cryptography)
Uses a mathematically linked **pair of keys**: a **Public Key ($K_{\text{pub}}$)** shared openly with everyone, and a **Private Key ($K_{\text{priv}}$)** kept strictly secret by the owner.

- **Two Core Modes:**
  1. **Confidentiality:** Alice encrypts with **Bob's Public Key** -> only **Bob's Private Key** can decrypt.
  2. **Authentication / Digital Signature:** Alice signs with **Alice's Private Key** -> anyone can verify with **Alice's Public Key** (proves Alice sent it -> **Non-Repudiation**).

#### RSA Algorithm (Rivest–Shamir–Adleman)
Security relies on the computational difficulty of **factoring the product of two huge prime numbers**.

1. **Key Generation:**
   - Choose two distinct large primes $p$ and $q$.
   - Compute modulus $n = p \times q$ and Euler's totient $\phi(n) = (p - 1)(q - 1)$.
   - Choose public exponent $e$ such that $1 < e < \phi(n)$ and $\gcd(e, \phi(n)) = 1$.
   - Compute private exponent $d$ such that $d \cdot e \equiv 1 \pmod{\phi(n)}$.
   - **Public Key:** $(e, n)$ | **Private Key:** $(d, n)$.
2. **Encryption & Decryption (for message $M < n$):**
   $$C = M^e \bmod n, \qquad M = C^d \bmod n$$

**Worked Small Numerical Example:**
- Pick $p = 3, q = 11 \implies n = 33$, $\phi(n) = (3-1)(11-1) = 20$.
- Pick $e = 3$ (since $\gcd(3, 20) = 1$). Find $d$ such that $3d \equiv 1 \pmod{20} \implies d = 7$ ($3 \times 7 = 21 \equiv 1 \pmod{20}$).
- Let plaintext $M = 4$:
  - **Encrypt:** $C = 4^3 \bmod 33 = 64 \bmod 33 = \mathbf{31}$.
  - **Decrypt:** $M = 31^7 \bmod 33 \equiv (-2)^7 \bmod 33 = -128 \bmod 33 = \mathbf{4}$ (original message recovered!).

- **Other Asymmetric Algorithms:** **Diffie-Hellman** (secure key exchange over insecure channels), **ECC (Elliptic Curve Cryptography)** (same security as 3072-bit RSA using tiny 256-bit keys — widely used in TLS & mobile), **DSA**.

### Symmetric vs. Asymmetric Cryptography Comparison

| Feature | Symmetric Key Cryptography | Asymmetric Key Cryptography |
| :--- | :--- | :--- |
| **Number of Keys** | **1 shared secret key** | **2 keys** (Public Key + Private Key) |
| **Key Management** | Hard (**$O(n^2)$** keys; distribution risk) | Easy (**$O(n)$** key pairs; public keys shared freely) |
| **Speed & Computation** | **Very fast** (bitwise XOR, shifts, S-boxes) | **Slow** (large modular exponentiation) |
| **Payload Size** | Ideal for **bulk data** (GBs of files/video) | Used for **small data** (session keys, hashes/signatures) |
| **Non-Repudiation** | Not supported | **Supported** (via Digital Signatures) |
| **Examples** | **AES**, DES, 3DES, Blowfish, ChaCha20 | **RSA**, ECC, Diffie-Hellman, ElGamal |

> [!TIP]
> **Real-World Hybrid Approach (TLS / HTTPS):** Modern protocols combine both worlds—**Asymmetric cryptography** (RSA/ECDHE) authenticates the server and safely negotiates a temporary shared **Session Key**, and then **Symmetric cryptography** (AES-GCM / ChaCha20) encrypts all actual web traffic at high speed.
