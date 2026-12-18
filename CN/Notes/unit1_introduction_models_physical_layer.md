# Computer Networks: Unit 1 — Introduction, Network Models, Physical Layer & Data Link Layer

Related links: [Unit 1–2 Detailed Link & Protocol Notes](./unit1_osi_physical_datalink.md) | [Unit 1–2 Revision Sheet](./unit1_unit2_revision_sheet.md) | [Unit 2 Notes](./unit2_mac_network_devices.md) | [PyNetStack Simulator](../Practical/pynetstack/README.md)

---

## Syllabus Topics Covered

1. **Introduction:** [Data Communication](#1-data-communication) · [Components](#2-components-of-data-communication) · [Computer Networks & Historical Development](#3-computer-networks-and-historical-development) · [Distributed Processing](#4-distributed-processing) · [The Internet](#5-the-internet)
2. **Network Models:** [OSI Reference Model](#6-osi-reference-model-7-layers) · [TCP/IP Model](#7-tcpip-model) · [OSI vs. TCP/IP Comparison](#8-osi-vs-tcpip-comparison)
3. **Physical Layer:** [Physical Layer Functions](#9-physical-layer-functions) · [Data Representation](#10-data-representation) · [Simplex, Half-Duplex & Full-Duplex](#11-simplex-half-duplex-and-full-duplex-transmission) · [Modulation & Multiplexing](#12-modulation-and-multiplexing) · [Packet & Circuit Switching](#13-packet-and-circuit-switching) · [Transmission Media](#14-transmission-media) · [Network Topologies](#15-network-topologies) · [Connectionless & Connection-Oriented Services](#16-connectionless-and-connection-oriented-services)
4. **Data Link Layer:** [Functions & Services](#17-data-link-layer-functions-and-services) · [MAC Addressing](#18-mac-addressing) · [Framing](#19-framing) · [Sliding Window Protocol](#20-sliding-window-protocol) · [Stop-and-Wait ARQ](#21-stop-and-wait-arq) · [Go-Back-N ARQ](#22-go-back-n-gbn-arq) · [Selective Repeat ARQ](#23-selective-repeat-sr-arq)
5. **Exam Prep:** [High-Yield Exam & Viva Q&A](#24-high-yield-exam--viva-qa)

---

# Part A: Introduction

## 1. Data Communication

**Data communication** is the exchange of data (in binary/digital or analog form) between two or more devices via a transmission medium (wired cable or wireless channel).

### Four Fundamental Characteristics of Effective Data Communication
1. **Delivery:** The system must deliver data to the **correct destination** and the intended user/application.
2. **Accuracy:** Data must arrive **unaltered** without undetected bit corruption or distortion.
3. **Timeliness:** Data must arrive within a bounded, useful time window. Real-time audio/video requires low latency—late data is useless.
4. **Jitter:** Jitter is the **variation in packet arrival time** (uneven delay). High jitter degrades voice calls and video streaming even when average latency is acceptable.

---

## 2. Components of Data Communication

A data communication system consists of **five essential components**:

```text
+------------+         +-----------------------------+         +------------+
|   Sender   | ──────► |     Transmission Medium     | ──────► |  Receiver  |
+------------+         |   (Copper / Fiber / Air)    |         +------------+
      │                +-----------------------------+               ▲
      │                           Message                            │
      └────────────── Governed by Protocol (Rules) ──────────────────┘
```

1. **Message:** The information/data to be communicated—text, numbers, images, audio, or video.
2. **Sender:** The device that creates and transmits the message (computer, workstation, phone, sensor, server).
3. **Receiver:** The device that receives the transmitted message (host, printer, server, TV).
4. **Transmission Medium:** The physical path over which the signal travels from sender to receiver (twisted-pair cable, coaxial cable, optical fiber, or radio/airwaves).
5. **Protocol:** A formal set of rules governing communication between devices. Without a shared protocol, devices can connect physically yet fail to understand one another. A protocol defines:
   - **Syntax:** Structure/format of data (e.g., header fields, bit order).
   - **Semantics:** Meaning of each section of bits and what action to take.
   - **Timing:** When data should be sent and how fast (rate matching, synchronization).

---

## 3. Computer Networks and Historical Development

A **computer network** is a collection of interconnected autonomous computing devices (nodes/hosts) connected by communication links to share data, hardware resources, and services.

### Key Criteria of a Computer Network
- **Performance:** Measured by **transit time** (time for a message to travel from one device to another), **response time** (time between inquiry and response), **throughput**, and **delay**.
- **Reliability:** Measured by frequency of failure, recovery time after failure, and robustness against catastrophic events.
- **Security:** Protecting data from unauthorized access, modification, or damage, and enforcing recovery policies after breaches.

### Classification by Geographical Scale
| Network Type | Full Name | Typical Span | Example |
| :--- | :--- | :--- | :--- |
| **PAN** | Personal Area Network | 1–10 m | Bluetooth headphones, smartwatch |
| **LAN** | Local Area Network | Room / Building / Campus (up to a few km) | Office Ethernet, Campus Wi-Fi |
| **MAN** | Metropolitan Area Network | City (10–50 km) | City cable TV / Metro fiber ring |
| **WAN** | Wide Area Network | Country / Continent / Global | Corporate MPLS WAN, The Internet |

### Historical Development of Computer Networks

| Era / Year | Milestone | Significance |
| :--- | :--- | :--- |
| **1950s** | **SAGE & Mainframe Terminals** | Point-to-point leased phone lines connected dumb terminals to central mainframes (batch/time-sharing). |
| **1960s** | **Packet Switching Theory** | Leonard Kleinrock, Paul Baran, and Donald Davies independently proposed breaking messages into small packets for fault-tolerant routing. |
| **1969** | **ARPANET** | Funded by US DoD (ARPA); first 4-node packet-switched network (UCLA, SRI, UCSB, Utah) using IMPs (Interface Message Processors). |
| **1971** | **ALOHANET & Email** | University of Hawaii demonstrated shared wireless packet radio (ALOHA); Ray Tomlinson sent the first network email (`user@host`). |
| **1973–1974** | **Ethernet & TCP Concept** | Bob Metcalfe developed Ethernet at Xerox PARC; Vint Cerf & Bob Kahn published the **TCP** internetworking paper. |
| **1983** | **TCP/IP Flag Day & DNS** | ARPANET officially switched from NCP to **TCP/IP** (Jan 1, 1983); **DNS** was introduced to map hostnames to IP addresses. |
| **1986** | **NSFNET** | National Science Foundation built a high-speed backbone linking US supercomputer centers and universities, accelerating commercial growth. |
| **1989–1991** | **World Wide Web (WWW)** | Tim Berners-Lee at CERN invented **HTTP, HTML, and URLs**, turning the Internet into a hypertext information space. |
| **1995–Present** | **Commercial Internet, Broadband, IPv6, Cloud & 5G** | Privatization of backbones, ADSL/Fiber-to-the-Home, Wi-Fi (IEEE 802.11), **IPv6** (128-bit addressing), SDN, Cloud, and IoT. |

---

## 4. Distributed Processing

**Distributed processing** is a computing architecture in which a single logical task or workload is divided across **multiple independent networked computers** rather than executed on a single monolithic machine.

### Centralized vs. Distributed Processing
| Aspect | Centralized Processing | Distributed Processing |
| :--- | :--- | :--- |
| **Architecture** | One powerful mainframe/server executes all jobs; terminals only display I/O | Multiple autonomous nodes execute subtasks and coordinate via messages |
| **Single Point of Failure** | High — if central host fails, everything stops | Low — failure of one node can be masked or bypassed |
| **Scalability** | Vertical scaling (expensive hardware upgrades) | Horizontal scaling (add more commodity nodes) |
| **Complexity** | Simpler synchronization and security | Harder concurrency, consensus, and network latency handling |

### Key Advantages of Distributed Processing
1. **Security & Encapsulation:** Each user/department can restrict access to its local machine while sharing selected services.
2. **Distributed Databases:** Data is stored close to where it is generated/used, improving access speed and availability.
3. **Faster Problem Solving:** Parallel execution across many CPUs solves large workloads (e.g., MapReduce, scientific simulations, web search indexing) much faster.
4. **Fault Tolerance & Higher Availability:** Redundant nodes allow graceful degradation instead of total outage.
5. **Resource Sharing & Cost Efficiency:** Printers, storage clusters, and GPUs can be pooled across many users using commodity hardware.

---

## 5. The Internet

The **Internet** is a global **"network of networks"**—millions of private, public, academic, business, and government networks interconnected through standardized communication protocols (**TCP/IP**).

### Hierarchical Structure of the Internet
```text
 [ Tier-1 ISP ] ◄════════ Peering ════════► [ Tier-1 ISP ]
   (Global Backbone)                         (Global Backbone)
         │                                          │
    Transit / IXP                              Transit / IXP
         ▼                                          ▼
 [ Tier-2 ISP ]                            [ Tier-2 ISP ]
   (Regional / National)                     (Regional / National)
         │                                          │
         ▼                                          ▼
 [ Tier-3 / Access ISP ]                   [ Tier-3 / Access ISP ]
   (Local Broadband / Mobile)                (Local Broadband / Mobile)
         │                                          │
    Home / Campus LAN                          Enterprise / Cloud
```

- **End Systems (Hosts):** Laptops, smartphones, servers, IoT devices sitting at the network edge.
- **Access / Tier-3 ISPs:** Local providers connecting end users via FTTH, DSL, Cable, or 4G/5G.
- **Regional / Tier-2 ISPs & IXPs:** Connect access ISPs and exchange traffic at **Internet Exchange Points (IXPs)**.
- **Tier-1 ISPs:** Global backbone networks interconnected via settlement-free **peering** (no upstream transit provider).
- **Internet Standards Bodies:**
  - **IETF (Internet Engineering Task Force):** Develops Internet protocols via **RFCs** (Request for Comments).
  - **IEEE:** Standardizes LAN/MAN technologies (e.g., 802.3 Ethernet, 802.11 Wi-Fi).
  - **ITU-T:** International telecommunication & physical/optical transmission standards.
  - **W3C:** Web standards (HTML, CSS, XML).
  - **ICANN / IANA:** Coordinates IP address blocks and Domain Name System (DNS) root zones.

---

# Part B: Network Models

A **layered network model** breaks complex communication into modular layers. Each layer provides services to the layer above it and relies on services from the layer below it, enabling interoperability across vendors.

## 6. OSI Reference Model (7 Layers)

Developed by **ISO (International Organization for Standardization)** in 1984 as a conceptual, protocol-independent framework with **7 layers**.

```mermaid
flowchart LR
    subgraph Sender["Sender Host"]
        S7["7. Application (Data)"] --> S6["6. Presentation (Data)"]
        S6 --> S5["5. Session (Data)"]
        S5 --> S4["4. Transport (Segment)"]
        S4 --> S3["3. Network (Packet)"]
        S3 --> S2["2. Data Link (Frame)"]
        S2 --> S1["1. Physical (Bits)"]
    end

    subgraph Receiver["Receiver Host"]
        R1["1. Physical (Bits)"] --> R2["2. Data Link (Frame)"]
        R2 --> R3["3. Network (Packet)"]
        R3 --> R4["4. Transport (Segment)"]
        R4 --> R5["5. Session (Data)"]
        R5 --> R6["6. Presentation (Data)"]
        R6 --> R7["7. Application (Data)"]
    end

    S1 -- "Physical Medium (Signals)" --> R1
```

### Encapsulation & Decapsulation
As data travels down the sender stack, each layer attaches its **header** (and Layer 2 attaches a **trailer/FCS**). Each layer's unit of data is its **PDU (Protocol Data Unit)**. The receiver strips headers in reverse order (**decapsulation**).

### Layer-by-Layer Responsibilities

| Layer | Name | PDU | Core Functions & Responsibilities | Protocols / Examples |
| :---: | :--- | :--- | :--- | :--- |
| **7** | **Application** | Data | Network interface for end-user software; file transfer, email, directory services | HTTP/HTTPS, FTP, SMTP, DNS, DHCP, Telnet |
| **6** | **Presentation** | Data | **Translation** (ASCII/UTF-8), **Encryption/Decryption**, **Compression** | TLS/SSL, JPEG, MPEG, MIME, ASCII |
| **5** | **Session** | Data | **Dialog control** (half/full duplex turns), **Synchronization** (checkpoints), session setup/teardown | NetBIOS, RPC, PPTP, SIP |
| **4** | **Transport** | Segment / Datagram | **Process-to-process** delivery (port numbers), segmentation & reassembly, connection control, flow & error control | TCP, UDP, SCTP |
| **3** | **Network** | Packet | **Source-to-destination** delivery across networks, logical addressing (**IP**), **routing** & forwarding | IPv4, IPv6, ICMP, OSPF, BGP, RIP |
| **2** | **Data Link** | Frame | **Node-to-node** (hop-to-hop) delivery, framing, physical addressing (**MAC**), error control (**CRC**), flow control (**ARQ**), access control | Ethernet (802.3), Wi-Fi (802.11), PPP, HDLC |
| **1** | **Physical** | Bit | Raw bit stream over medium, electrical/optical specs, bit sync, data rate, line coding, topology, transmission mode | RJ45, Optical Fiber, Coax, Hubs, Repeaters |

---

## 7. TCP/IP Model

The **TCP/IP Protocol Suite** (developed by DARPA prior to OSI) is the practical architecture powering the modern Internet. Originally defined with **4 layers** (and often taught as a **5-layer hybrid** splitting Physical and Data Link):

```text
  OSI (7 Layers)              TCP/IP (4 Layers)            TCP/IP (5-Layer Hybrid)
┌─────────────────┐         ┌───────────────────┐         ┌───────────────────────┐
│ 7. Application  │         │                   │         │ 5. Application        │
│ 6. Presentation │ ──────► │ 4. Application    │ ──────► │    (HTTP, DNS, SMTP)  │
│ 5. Session      │         │                   │         ├───────────────────────┤
├─────────────────┤         ├───────────────────┤         │ 4. Transport          │
│ 4. Transport    │ ──────► │ 3. Transport      │ ──────► │    (TCP, UDP)         │
├─────────────────┤         ├───────────────────┤         ├───────────────────────┤
│ 3. Network      │ ──────► │ 2. Internet       │ ──────► │ 3. Network (IP)       │
├─────────────────┤         ├───────────────────┤         ├───────────────────────┤
│ 2. Data Link    │         │ 1. Network Access │         │ 2. Data Link (MAC)    │
│ 1. Physical     │ ──────► │    (Host-to-Net)  │         ├───────────────────────┤
└─────────────────┘         └───────────────────┘         │ 1. Physical           │
                                                          └───────────────────────┘
```

### TCP/IP 4 Layers Summary
1. **Network Access (Host-to-Network / Link) Layer:** Combines OSI Layers 1 & 2. Handles physical transmission, framing, MAC addressing, and local media access (Ethernet, Wi-Fi, PPP, ARP).
2. **Internet Layer:** Corresponds to OSI Layer 3. Provides **best-effort, connectionless** packet routing across interconnected networks using **IP** (`IPv4`/`IPv6`), plus diagnostics (**ICMP**) and address mapping (**ARP**).
3. **Transport Layer:** Corresponds to OSI Layer 4. Provides end-to-end **process-to-process** communication via **TCP** (reliable, connection-oriented) and **UDP** (fast, connectionless).
4. **Application Layer:** Combines OSI Layers 5, 6, & 7. Applications directly handle session, formatting, and encryption (HTTP, DNS, SMTP, FTP, SSH, TLS).

---

## 8. OSI vs. TCP/IP Comparison

| Criterion | OSI Model | TCP/IP Model |
| :--- | :--- | :--- |
| **Full Form** | Open Systems Interconnection | Transmission Control Protocol / Internet Protocol |
| **Number of Layers** | **7 layers** | **4 layers** (or 5 in hybrid view) |
| **Development Order** | **Model first**, protocols defined later | **Protocols first**, model derived afterward |
| **Protocol Dependency** | **Protocol-independent** reference standard | Built specifically around the **TCP/IP suite** |
| **Presentation & Session** | Separate layers (Layers 5 and 6) | Merged into the **Application layer** |
| **Physical & Data Link** | Separate layers (Layers 1 and 2) | Merged into **Network Access** (4-layer view) |
| **Network Layer Service** | Supports both **connectionless** and **connection-oriented** | Only **connectionless** (`IP`) |
| **Transport Layer Service** | Both connection-oriented and connectionless | Both connection-oriented (`TCP`) and connectionless (`UDP`) |
| **Practical Adoption** | Used primarily for teaching and conceptual design | Used universally across the **Internet** |

---

# Part C: Physical Layer

The **Physical Layer (Layer 1)** coordinates the functions required to carry a raw **bit stream** over a physical medium. It deals with mechanical, electrical, optical, and procedural specifications of the transmission interface.

## 9. Physical Layer Functions

The major responsibilities of the Physical Layer are:
1. **Physical Characteristics of Interfaces and Media:** Defines connector types (e.g., RJ45, LC fiber), pinouts, voltage levels, and cable/wireless media specifications.
2. **Representation of Bits:** Converts raw binary `0`s and `1`s into electromagnetic, electrical, or optical signals using **line coding** (e.g., NRZ, Manchester) or modulation.
3. **Data Rate (Transmission Rate):** Defines the **bit duration**—how many bits are transmitted per second (**bps**).
4. **Synchronization of Bits:** Sender and receiver clocks must be synchronized at the bit level so the receiver samples each bit at the exact right interval.
5. **Line Configuration:** Defines how devices connect to the link:
   - **Point-to-Point:** Dedicated link shared solely between two devices.
   - **Multipoint (Multidrop):** Single shared link used by three or more devices (spatially or temporally shared).
6. **Physical Topology:** Defines the geometric layout of devices and links (Mesh, Star, Bus, Ring, Tree, Hybrid).
7. **Transmission Mode:** Defines the direction of signal flow between connected devices (**Simplex**, **Half-Duplex**, **Full-Duplex**).

---

## 10. Data Representation

Before transmission, information of any form must be encoded into binary patterns (`0`s and `1`s):

| Data Type | How It Is Represented in Binary | Standards / Formats |
| :--- | :--- | :--- |
| **Text** | Each character/symbol is mapped to a unique binary bit pattern (code point). | **ASCII** (7-bit, 128 chars), **Extended ASCII** (8-bit), **Unicode / UTF-8** (up to 32-bit, covers all world scripts & emojis) |
| **Numbers** | Directly converted into binary (no ASCII lookup needed for arithmetic). | Unsigned binary, **Two's Complement** (signed integers), **IEEE 754** (floating point) |
| **Images** | **Bitmap (Raster):** Matrix of pixels; each pixel stores color bits (e.g., 1-bit B&W, 8-bit grayscale, 24-bit RGB). **Vector:** Mathematical formulas for lines/curves. | JPEG, PNG, GIF (raster); SVG, PDF (vector) |
| **Audio** | Continuous sound wave converted to digital via **Sampling $\to$ Quantization $\to$ Encoding** (**PCM**). | WAV (uncompressed PCM), MP3, AAC |
| **Video** | Sequence of still frames (images) displayed rapidly (e.g., 24–60 fps) synchronized with audio, usually compressed. | H.264 / MP4, H.265, VP9, AV1 |

---

## 11. Simplex, Half-Duplex, and Full-Duplex Transmission

Transmission mode defines the **direction of data flow** between two communicating devices:

```text
1. Simplex (Unidirectional — 100% channel capacity in one direction only)
   [ Sender ] ───────────────────────────────────────────► [ Receiver ]

2. Half-Duplex (Bidirectional — both can send, ONLY ONE at a time)
   [ Station A ] ◄────────── (Turn-based sharing) ────────► [ Station B ]

3. Full-Duplex (Simultaneous Bidirectional — both send & receive at once)
   [ Station A ] ═════════════════════════════════════════► [ Station B ]
                 ◄═════════════════════════════════════════
```

| Feature | Simplex | Half-Duplex | Full-Duplex |
| :--- | :--- | :--- | :--- |
| **Direction of Flow** | **One-way only** (unidirectional) | **Two-way, alternate** (one at a time) | **Two-way, simultaneous** |
| **Channel Utilization** | Entire capacity used by sender | Entire capacity used by whichever station transmits | Capacity split (two separate channels or echo cancellation) |
| **Collisions / Turnaround** | None | Turnaround delay; risk of collision if both transmit | None (dedicated send/receive paths) |
| **Examples** | Keyboard $\to$ PC, TV/Radio broadcast, Monitor | Walkie-Talkie, CB radio, classic Ethernet Hub | Telephone call, Switched Ethernet, 4G/5G FDD |

---

## 12. Modulation and Multiplexing

### A. Line Coding (Digital-to-Digital Encoding)
Maps binary `0` and `1` into baseband voltage pulses before putting bits on a wire:
- **NRZ-L (Non-Return-to-Zero Level):** `0 = +V`, `1 = -V`. Simple, low bandwidth, but loses clock sync on long runs of identical bits and has DC wander.
- **NRZ-I (NRZ Inverted):** Inversion at bit start encodes `1`, no transition encodes `0`. Solves long `1` runs, still fails on long `0` runs.
- **Manchester (IEEE 802.3):** Transition in the **middle of every bit** (`0`: High$\to$Low, `1`: Low$\to$High). **Self-synchronizing** and zero DC component, but **Baud Rate $= 2 \times$ Bit Rate**.
- **Differential Manchester (IEEE 802.5):** Mid-bit transition always occurs for clock sync; start-of-bit transition encodes `0`, no start transition encodes `1`. Immune to wire polarity swaps.
- **Bipolar AMI:** `0` = zero voltage, `1` = alternating $+V$ and $-V$. Eliminates DC component.

### B. Digital-to-Analog Modulation (Passband Transmission)
Used when digital bits must travel over an analog medium (telephone modems, Wi-Fi, cellular) by varying a high-frequency **carrier wave** $s(t) = A \sin(2\pi f t + \phi)$:

| Technique | Varied Parameter | How Bits Are Encoded | Characteristics |
| :--- | :--- | :--- | :--- |
| **ASK** (Amplitude Shift Keying) | **Amplitude ($A$)** | `1` = carrier amplitude $A$, `0` = low/zero amplitude | Simple, low bandwidth, **poor noise immunity** |
| **FSK** (Frequency Shift Keying) | **Frequency ($f$)** | `1` = frequency $f_1$, `0` = frequency $f_2$ | Better noise immunity than ASK; requires **wider bandwidth** |
| **PSK** (Phase Shift Keying) | **Phase ($\phi$)** | BPSK: `0` = $0^\circ$, `1` = $180^\circ$; QPSK: 2 bits/symbol ($4$ phases) | **High noise immunity** and bandwidth efficiency |
| **QAM** (Quadrature Amplitude Modulation) | **Amplitude + Phase** | Combines ASK + PSK (e.g., 16-QAM = 4 bits/symbol, 64-QAM = 6 bits/symbol) | Very high data rate; used in Wi-Fi, LTE/5G, Cable modems |

> **Bit Rate vs. Baud Rate:** $\text{Bit Rate } R = r \times \log_2 L$, where $r$ is **baud rate** (symbols/sec) and $L$ is the number of signal levels/constellation points.

### C. Analog-to-Digital & Analog-to-Analog Modulation (Quick Summary)
- **PCM (Pulse Code Modulation — Analog $\to$ Digital):**
  1. **Sampling:** Sample analog signal at rate $f_s \ge 2 f_{\max}$ (**Nyquist Sampling Theorem** — e.g., $4\text{ kHz}$ voice sampled at $8000\text{ Hz}$).
  2. **Quantization:** Round sample amplitude to discrete levels.
  3. **Encoding:** Convert each quantized level to $n$ bits (e.g., $8\text{ bits} \times 8000\text{ Hz} = 64\text{ kbps}$ standard voice channel).
- **Analog-to-Analog:** **AM** (Amplitude Modulation — susceptible to noise), **FM** (Frequency Modulation — high audio quality, wider bandwidth), **PM** (Phase Modulation).

### D. Multiplexing
**Multiplexing** combines multiple low-rate signals onto **one high-capacity shared physical link** (`MUX` at sender, `DEMUX` at receiver) to maximize link utilization.

```text
FDM (Frequency Division — Analog)       TDM (Time Division — Digital)
Freq ▲                                  Time ──►
  f3 │ [ Ch 3 ]                           ┌────┬────┬────┬────┬────┬────┐
     │ ─── guard band ───                 │ S1 │ S2 │ S3 │ S1 │ S2 │ S3 │
  f2 │ [ Ch 2 ]                           └────┴────┴────┴────┴────┴────┘
     │ ─── guard band ───                 ◄── Frame 1 ──►◄── Frame 2 ──►
  f1 │ [ Ch 1 ]
```

1. **FDM (Frequency Division Multiplexing):** Analog technique dividing channel bandwidth into non-overlapping frequency sub-bands separated by **guard bands** to prevent crosstalk (e.g., FM radio, Cable TV).
2. **WDM (Wavelength Division Multiplexing):** Optical counterpart of FDM on **fiber-optic cables**—combines multiple light beams of different wavelengths ($\lambda_1, \lambda_2, \dots$) using prisms/gratings. **DWDM** packs dozens/hundreds of wavelengths.
3. **TDM (Time Division Multiplexing):** Digital technique dividing time into fixed frames of **time slots**:
   - **Synchronous TDM:** Each source gets a fixed slot in every frame in round-robin order. If a source has no data, its slot goes **empty (wasted bandwidth)**.
   - **Statistical (Asynchronous) TDM:** Slots are dynamically allocated **only to active senders** on demand. Each slot carries a small source/channel address, giving much higher utilization.
4. **CDMA (Code Division Multiple Access):** Spread-spectrum technique where all users transmit simultaneously over the entire frequency band using **mutually orthogonal chipping codes** (Walsh codes).

| Parameter | FDM | WDM | Synchronous TDM | Statistical TDM |
| :--- | :--- | :--- | :--- | :--- |
| **Signal Domain** | Analog | Optical (Light) | Digital | Digital |
| **Resource Split** | Frequency bands | Light wavelengths | Fixed time slots | Dynamic time slots |
| **Idle Sender Waste** | Yes (unused band) | Yes | Yes (empty slots) | No (reassigned to active users) |
| **Guard / Overhead** | Guard bands | Wavelength spacing | Framing/sync bits | Slot address headers + buffers |

---

## 13. Packet and Circuit Switching

**Switching** determines how data moves across intermediate nodes (switches/routers) from source to destination across a large network.

### 1. Circuit Switching
Establishes a **dedicated end-to-end physical/logical circuit** before any data is sent (used in traditional PSTN telephone networks).
- **Three Phases:**
  1. **Connection Setup:** Switches reserve a dedicated path and bandwidth.
  2. **Data Transfer:** Continuous data flows without per-packet addresses at fixed delay.
  3. **Connection Teardown:** Dedicated resources are released after communication ends.
- **Types:** *Space-division switches* (crossbar/multistage) and *Time-division switches* (time-slot interchange).
- **Pros:** Guaranteed constant bandwidth, fixed delay, no packet reordering.
- **Cons:** Wastes bandwidth during silent/idle periods; setup latency before transfer; single link failure breaks the call.

### 2. Packet Switching
Data is split into discrete **packets**, each carrying header metadata (addresses, sequence numbers). **No dedicated physical path** is reserved; bandwidth is shared dynamically via **statistical multiplexing**.

#### Two Approaches to Packet Switching:
- **A. Datagram Packet Switching (Connectionless — e.g., IP / Internet):**
  - Each packet is treated **independently** and routed hop-by-hop using its destination address in the routing table.
  - Different packets of the same message may take **different paths** and arrive **out of order** (reassembled by upper layers).
  - Zero setup delay; resilient to router/link failures.
- **B. Virtual Circuit (VC) Packet Switching (Connection-Oriented — e.g., MPLS, Frame Relay, ATM):**
  - Uses Setup $\to$ Data Transfer $\to$ Teardown phases like circuit switching, **but shares link bandwidth** with other VCs.
  - Switches assign a short local **Virtual Circuit Identifier (VCI)** in forwarding tables; all packets follow the same path **in order**.

### 3. Message Switching (Historical Precursor)
Entire message is sent hop-by-hop using **store-and-forward** at each switch (no size limit/splitting). Very high storage requirements and delay; largely superseded by packet switching.

### Comparison: Circuit Switching vs. Packet Switching

| Feature | Circuit Switching | Datagram Packet Switching | Virtual Circuit Packet Switching |
| :--- | :--- | :--- | :--- |
| **Dedicated Path** | Yes (physical/slot reservation) | No | Logical path only (shared bandwidth) |
| **Setup Phase** | Required | Not required | Required |
| **Addressing** | Only during setup | Full destination address in every packet | Short VCI label per packet |
| **Bandwidth Efficiency** | Low (wasted when idle) | High (statistical multiplexing) | High |
| **Delay Characteristic** | Setup delay + constant propagation | Zero setup + variable queuing delay | Setup delay + queuing delay |
| **Packet Ordering** | Always in order | May arrive **out of order** | Always **in order** |
| **Fault Tolerance** | Poor (circuit drops on link failure) | High (packets rerouted dynamically) | Moderate (VC must be re-established) |
| **Examples** | PSTN Telephone | The Internet (IPv4/IPv6) | ATM, Frame Relay, MPLS |

---

## 14. Transmission Media

Transmission media lie below the Physical Layer (often called Layer 0) and carry electromagnetic or optical signals. Divided into **Guided (Wired)** and **Unguided (Wireless)** media.

### A. Guided (Wired) Media

#### 1. Twisted Pair Cable
Two insulated copper conductors twisted together in helices to **cancel electromagnetic interference (EMI) and crosstalk**.
- **UTP (Unshielded Twisted Pair):** Flexible, inexpensive, standard for Ethernet LANs (`RJ45` connectors).
  - Categories: **Cat5e** (1 Gbps, 100 MHz), **Cat6** (up to 10 Gbps at short distance, 250 MHz), **Cat6a** (10 Gbps up to 100 m, 500 MHz).
- **STP (Shielded Twisted Pair):** Adds metallic foil/braid shield around pairs—better EMI protection, bulkier and costlier.

#### 2. Coaxial Cable
Concentric layered structure: **inner copper core** $\to$ **insulating dielectric** $\to$ **metallic braid/foil shield** $\to$ **outer plastic jacket**.
- Better shielding and higher bandwidth/frequency than UTP (up to hundreds of MHz), less susceptible to noise.
- Examples: `RG-59` (Cable TV), `RG-6` (Satellite/Broadband), `RG-58` (Thin Ethernet 10BASE2 with BNC connector).

#### 3. Optical Fiber Cable
Transmits pulses of light through an ultra-pure glass/plastic **core** surrounded by lower-refractive-index **cladding** using **Total Internal Reflection** ($\theta_{\text{incident}} > \theta_{\text{critical}}$).
- **Modes:**
  - **Multi-Mode Fiber (MMF):** Larger core ($\approx 50–62.5\ \mu\text{m}$), LED light source, multiple light paths. *Step-index* (higher modal dispersion) vs. *Graded-index* (smoother refraction, less dispersion). Used for short-range LANs/data centers.
  - **Single-Mode Fiber (SMF):** Very narrow core ($\approx 8–10\ \mu\text{m}$), laser source, single straight path $\implies$ minimal dispersion, ultra-high bandwidth over tens of kilometers (telecom backbones, submarine cables).
- **Advantages:** Enormous bandwidth (Tbps), very low attenuation (repeaters far apart), **completely immune to EMI/RFI**, lightweight, difficult to tap.
- **Disadvantages:** Higher installation/splicing cost, fragile if bent sharply, unidirectional per strand (needs 2 strands or WDM for bidirectional).

### B. Unguided (Wireless) Media
Signals propagate through air/vacuum via antennas without a physical conductor:

| Band / Type | Frequency Range | Propagation Mode | Key Characteristics & Uses |
| :--- | :--- | :--- | :--- |
| **Radio Waves** | $3\text{ kHz} - 1\text{ GHz}$ | **Omnidirectional** (sky/ground wave) | Penetrates walls well, long range, susceptible to interference. Used in AM/FM radio, cordless phones, IoT. |
| **Microwaves** | $1\text{ GHz} - 300\text{ GHz}$ | **Unidirectional (Line-of-Sight)** | Parabolic dish / horn antennas must align. Used in **terrestrial microwave towers**, **Wi-Fi (2.4/5 GHz)**, **cellular (4G/5G)**, and **satellites** (GEO/MEO/LEO). |
| **Infrared (IR)** | $300\text{ GHz} - 400\text{ THz}$ | **Short-range Line-of-Sight** | Cannot penetrate walls (high security within a room), no licensing needed, disrupted by sunlight. Used in TV remotes, short-range sensors. |

---

## 15. Network Topologies

**Physical topology** describes the geometric arrangement of nodes and transmission links in a network.

```text
   Mesh (n=4, 6 links)          Star (n=4, 4 links)          Ring (n=4, 4 links)
      A ───── B                       A                           A ───► B
      │ \   / │                       │                           ▲      │
      │   X   │                   B ──[Hub]── C                   │      ▼
      │ /   \ │                       │                           D ◄─── C
      C ───── D                       D
                                                          Tree (Hierarchical)
   Bus (Shared Backbone)                                         [Root]
   ───┬─────────┬─────────┬─── (Terminator)                      /    \
      A         B         C                                  [Hub1]  [Hub2]
                                                              /  \     /  \
                                                             A    B   C    D
```

### Topology Summary & Formulas (for $n$ Devices)

| Topology | Links Required | Ports / Node | Fault Tolerance | Key Advantages | Key Disadvantages |
| :--- | :---: | :---: | :--- | :--- | :--- |
| **Mesh** | $\dfrac{n(n-1)}{2}$ (full-duplex) | $n - 1$ | **Very High** | Dedicated links, zero traffic congestion, high privacy/security, single link failure doesn't stop network | Expensive cabling and I/O ports ($O(n^2)$); hard to install/reconfigure |
| **Star** | $n$ | $1$ | **Moderate** (hub is SPOF) | Easy to install/add nodes, fault isolation (1 cable break affects only 1 node), cheaper than Mesh | **Single Point of Failure (SPOF)** at central hub/switch |
| **Bus** | $1$ backbone + $n$ drop lines | $1$ | **Low** | Least cabling cost, simple setup for small networks | Backbone break brings down whole network; signal reflection without terminators; collisions |
| **Ring** | $n$ | $2$ | **Low** (Moderate if dual-ring) | Equal access via token passing, predictable latency under heavy load, easy fault isolation | Unidirectional break halts entire ring (unless FDDI/dual ring); adding nodes disrupts ring |
| **Tree** | $n - 1$ (in pure tree) | $1$–$k$ | **Moderate** | Scalable hierarchical organization (enterprise/campus), isolates branch failures | Root/upper-tier switch failure disconnects entire subtrees |
| **Hybrid** | Varies | Varies | **High** | Combines strengths (e.g., Star-Bus or Star-Ring) tailored to large campuses | Complex design, configuration, and management |

---

## 16. Connectionless and Connection-Oriented Services

Network layers (especially Transport and Network layers) offer two fundamentally different service models to the layer above:

### 1. Connection-Oriented Service
Modeled after the **telephone system**—sender and receiver must establish a logical connection **before** transferring data, and release it afterward.
- **Lifecycle:** `Setup (Handshake)` $\to$ `Data Transfer` $\to$ `Teardown`.
- **Characteristics:**
  - Guarantees **in-order delivery**, **reliability** (ACKs + retransmissions), **flow control**, and **congestion control** (when implemented as in TCP).
  - Higher initial latency and header/state overhead at endpoints.
- **Typical Service Primitives:**
  - `LISTEN` (server waits for incoming connection)
  - `CONNECT` (client initiates connection)
  - `RECEIVE` / `SEND` (exchange byte stream or messages)
  - `DISCONNECT` (close connection)
- **Examples:** **TCP** (Layer 4), Virtual Circuit networks (**MPLS**, **ATM**, **Frame Relay**), **HTTP over TCP**.

### 2. Connectionless Service
Modeled after the **postal system**—each message/packet is routed **independently** with the full destination address and no prior handshake.
- **Lifecycle:** `Send Packet` immediately (zero setup/teardown).
- **Characteristics:**
  - Minimal latency and overhead; ideal for real-time audio/video, quick request-response lookups, and broadcasting/multicasting.
  - **Best-effort** delivery: packets may be lost, duplicated, or arrive **out of order** unless handled by the application.
- **Examples:** **IP (IPv4/IPv6)** (Layer 3), **UDP** (Layer 4 — used by DNS, DHCP, SNMP, VoIP, online gaming).

### Comparison Table

| Parameter | Connection-Oriented Service | Connectionless Service |
| :--- | :--- | :--- |
| **Analogy** | Telephone call | Postal mail |
| **Handshake / Setup** | **Required** before data transfer | **Not required** |
| **Packet Ordering** | **Preserved** (sequence numbers) | **Not guaranteed** |
| **Reliability** | **Reliable** (ACKs, error recovery, retransmission) | **Unreliable / Best-effort** |
| **Transmission Overhead** | Higher (handshake + state + larger headers) | Low (small header, no connection state) |
| **Speed / Latency** | Slower startup; steady overhead | Very fast startup, minimal latency |
| **Broadcasting / Multicasting** | Not supported | Supported (e.g., UDP multicast/broadcast) |
| **Examples** | **TCP**, ATM, MPLS, Frame Relay | **UDP**, **IP**, Ethernet frames |

---

# Part D: Data Link Layer

The **Data Link Layer (Layer 2)** transforms the raw physical transmission facility into a reliable (or well-delimited) **node-to-node (hop-to-hop)** link between directly connected devices on the same network segment.

---

## 17. Data Link Layer Functions and Services

### IEEE 802 Sublayers of the Data Link Layer
```text
┌────────────────────────────────────────────────────────┐
│           Network Layer (Layer 3 — IP Packet)          │
├────────────────────────────────────────────────────────┤
│  2b. LLC (Logical Link Control — IEEE 802.2)           │
│      Network-layer multiplexing, flow & error control  │
├────────────────────────────────────────────────────────┤
│  2a. MAC (Medium Access Control)                       │
│      Framing, MAC addressing, channel access (CSMA)    │
├────────────────────────────────────────────────────────┤
│           Physical Layer (Layer 1 — Raw Bits)          │
└────────────────────────────────────────────────────────┘
```

### Core Functions of the Data Link Layer
1. **Framing:** Groups raw Physical-layer bit streams into discrete, recognizable units called **frames** by adding headers and trailers.
2. **Physical (MAC) Addressing:** Adds the source and destination **MAC addresses** so frames reach the right interface on the local link (and the next-hop router if destined elsewhere).
3. **Flow Control:** Prevents a fast sender from overwhelming a slow receiver's buffer capacity (Stop-and-Wait, Sliding Window).
4. **Error Control:** Detects and/or corrects bit errors introduced by physical noise using trailers (Parity, Checksum, **CRC**) and triggers retransmission of lost/damaged frames via **ARQ (Automatic Repeat Request)**.
5. **Access Control:** When multiple devices share a broadcast link, MAC protocols decide which device transmits at any instant to avoid or resolve collisions.

### Three Services Provided to the Network Layer
1. **Unacknowledged Connectionless Service:**
   - Source sends independent frames without prior connection setup or receiver ACKs.
   - Lost frames are not recovered at Layer 2 (left to upper layers like TCP).
   - **Use case:** Low-error-rate wired LANs (classic **Ethernet IEEE 802.3**) and real-time voice.
2. **Acknowledged Connectionless Service:**
   - Still no logical connection setup, **but each frame is individually acknowledged** (`ACK`); unacknowledged frames are retransmitted after timeout.
   - **Use case:** Unreliable/noisy **wireless LANs (IEEE 802.11 Wi-Fi)**.
3. **Acknowledged Connection-Oriented Service:**
   - Most reliable Layer 2 service: establishes a connection before transfer, numbers every frame, guarantees **in-order, duplicate-free delivery**, and releases the connection afterward.
   - **Use case:** Long-distance unreliable WAN links (e.g., **HDLC** Asynchronous Balanced Mode, legacy X.25/LAPB).

---

## 18. MAC Addressing

A **MAC (Media Access Control) address** (also called a **Physical Address** or **Burned-In Address / BIA**) is a **48-bit (6-byte)** hardware identifier assigned to a Network Interface Card (NIC).

### Format & Bit Structure
Written as 12 hexadecimal digits separated by colons or hyphens, e.g., `00:1A:2B:3C:4D:5E`:

```text
 ◄────────── 24 bits (3 Bytes) ──────────► ◄────────── 24 bits (3 Bytes) ──────────►
┌─────────────────────────────────────────┬─────────────────────────────────────────┐
│    OUI (Organizationally Unique ID)     │     Vendor-Assigned NIC Specific ID     │
│        Assigned to Manufacturer         │         Unique Serial per Card          │
└─────────────────────────────────────────┴─────────────────────────────────────────┘
  Byte 0: [ b7 b6 b5 b4 b3 b2 | U/L | I/G ]
                                 │     └── LSB: 0 = Unicast, 1 = Multicast/Broadcast
                                 └──────── 2nd LSB: 0 = Universally Administered (Burned-in)
                                                    1 = Locally Administered (Software-set)
```

### Types of MAC Addresses
| Type | Identification Rule | Meaning / Scope | Example |
| :--- | :--- | :--- | :--- |
| **Unicast** | LSB of 1st byte = `0` (even hex digit) | Identifies **one specific NIC** on the LAN | `00:1A:2B:3C:4D:5E` (`0x00` ends in `0`) |
| **Multicast** | LSB of 1st byte = `1` (odd hex digit) | Targets a **group of subscribing NICs** | `01:00:5E:00:00:01` (IPv4 multicast) |
| **Broadcast** | All 48 bits = `1` | Targets **every NIC** in the local broadcast domain | `FF:FF:FF:FF:FF:FF` |

### MAC Address vs. IP Address
| Feature | MAC Address (Layer 2) | IP Address (Layer 3) |
| :--- | :--- | :--- |
| **Size** | 48 bits (6 bytes, hex) | 32 bits (IPv4) or 128 bits (IPv6) |
| **Scope** | **Local / Hop-to-hop** (changes at every router) | **End-to-end** across networks |
| **Hierarchy** | Flat (hardware/vendor tied) | Hierarchical (Network ID + Host ID) |
| **Assignment** | Burned into NIC by manufacturer | Assigned dynamically (DHCP) or statically by admin |
| **Resolution** | **ARP** maps IPv4 $\to$ MAC on local subnet | **DNS** maps Domain Name $\to$ IP |

---

## 19. Framing

Framing breaks a continuous stream of bits from the Physical Layer into discrete frames so the receiver knows exactly where each frame **starts and ends**.

### 1. Character Count
- A field in the frame header specifies the total number of bytes/characters in the frame.
- **Drawback:** If a single bit error corrupts the count value, the receiver loses synchronization for **all subsequent frames**—rarely used alone.

### 2. Flag Bytes with Byte (Character) Stuffing
- Each frame begins and ends with a special **`FLAG`** byte.
- **Problem:** What if the `FLAG` byte pattern appears naturally inside binary payload data?
- **Solution (Stuffing):** Sender inserts a special escape byte (**`ESC`**) before any accidental `FLAG` in the payload—and also inserts **`ESC`** before any literal `ESC` in the payload. Receiver strips the inserted `ESC` bytes.

```text
Original Data : [ A ] [ FLAG ] [ ESC ] [ B ]
Stuffed Frame : [FLAG] [ A ] [ESC][FLAG] [ESC][ESC] [ B ] [FLAG]
```

### 3. Flag Pattern with Bit Stuffing (HDLC / PPP)
- Works at the bit level (independent of 8-bit character sizes). Frame delimiter is **`01111110`** (six consecutive `1`s).
- **Sender Rule:** Whenever **five consecutive `1`s (`11111`)** appear in the payload, automatically stuff a **`0`** bit immediately after them.
- **Receiver Rule:** Whenever five consecutive `1`s are seen:
  - Followed by `0` $\implies$ **delete the `0`** (unstuff).
  - Followed by `10` $\implies$ it is the **`01111110` frame boundary flag**.

```text
Original Payload : 0 1 1 1 1 1 1 0 1 1 1 1 1 0 1
Stuffed Bits     : 0 1 1 1 1 1[0]1 0 1 1 1 1 1[0]0 1
```

### 4. Physical Layer Coding Violations
- Uses invalid/unused signal patterns in the physical line code to delimit frames (requires no stuffing).
- Example: In **Manchester encoding**, every valid bit has a mid-bit transition (`High->Low` or `Low->High`). Holding the signal `High-High` or `Low-Low` for a full bit period acts as an unambiguous frame start/end delimiter (used in IEEE 802.5 Token Ring / FDDI).

---

## 20. Sliding Window Protocol

In simple **Stop-and-Wait**, the sender transmits one frame and waits an entire round-trip time ($2 T_p$) for an `ACK`. On high-bandwidth, long-distance links ($a = \frac{T_p}{T_t} \gg 1$), the link stays idle most of the time.

**Sliding Window Protocol** solves this via **pipelining**: the sender can transmit multiple frames back-to-back without waiting for individual ACKs, up to a limit called the **window size**.

### Core Mechanics
- **Sequence Numbers:** With an $m$-bit sequence field, sequence numbers range from $0$ to $2^m - 1$ (wrapping modulo $2^m$).
- **Sender Window ($W_S$):** Tracks frames already sent (unacknowledged) plus frames eligible to send next. Window **slides forward** when an `ACK` arrives for the oldest unacknowledged frame (`send_base`).
- **Receiver Window ($W_R$):** Tracks sequence numbers the receiver is currently willing to accept. Window **slides forward** as contiguous in-order frames are delivered to the Network layer.
- **Piggybacking:** In bidirectional communication, instead of sending a separate tiny `ACK` frame, the receiver delays briefly and **attaches the `ACK` inside the header of its next outgoing data frame**—reducing bandwidth and frame overhead.

```text
Sender Sequence Space (m = 3 bits => seq 0..7):
  ... [ 0  1  2 ] [ 3  4  5  6 ] [ 7  0  1 ... ]
       ACKed       ▲          ▲    Not yet allowed
               send_base   next_seq
               ◄── Window W_s = 4 ──►
```

The three classic ARQ protocols (**Stop-and-Wait**, **Go-Back-N**, and **Selective Repeat**) are specific instances of the Sliding Window framework.

---

## 21. Stop-and-Wait ARQ

Simplest sliding window protocol where **$W_S = 1$** and **$W_R = 1$**. Sender transmits **1 frame**, starts a timer, and waits for its `ACK` before sending the next frame.

### Working & Edge Cases
- Uses **1-bit sequence numbers** (`0` and `1` $\implies 2$ distinct states).
- **Lost Frame:** Timer expires at sender $\implies$ sender retransmits the same frame.
- **Lost / Delayed ACK:** Timer expires $\implies$ sender retransmits frame `0`; receiver sees it already got frame `0` (expects `1`), **discards the duplicate**, and resends `ACK 1`.

```mermaid
sequenceDiagram
    participant S as Sender (Ws=1)
    participant R as Receiver (Wr=1)
    S->>R: Frame 0
    Note over R: Received OK, expect 1
    R-->>S: ACK 1
    S->>R: Frame 1
    Note over R: Frame 1 Lost!
    Note over S: Timeout expires
    S->>R: Frame 1 (Retransmit)
    Note over R: Received OK, expect 0
    R-->>S: ACK 0
```

### Formulas
Let $T_t = \dfrac{\text{Frame Size } (L)}{\text{Bandwidth } (B)}$, $T_p = \dfrac{\text{Distance } (d)}{\text{Propagation Speed } (v)}$, and $a = \dfrac{T_p}{T_t}$:
$$\text{Total Cycle Time} = T_t + 2 T_p + T_{\text{ack}} \approx T_t + 2 T_p$$
$$\text{Efficiency } (\eta) = \frac{T_t}{T_t + 2 T_p} = \frac{1}{1 + 2a}, \qquad \text{Effective Throughput} = \eta \times B$$

- **Pros:** Extremely simple, negligible buffer/state requirement.
- **Cons:** Terrible utilization when $a$ is large (e.g., satellite or high-speed fiber links).

---

## 22. Go-Back-N (GBN) ARQ

Sender can pipeline up to **$N$ unacknowledged frames** ($W_S = N$), while the receiver accepts frames **strictly in order** ($W_R = 1$, zero out-of-order buffering).

### Key Rules
1. **Cumulative Acknowledgments:** `ACK k` confirms that all frames up to $k - 1$ arrived safely and the receiver now expects frame $k$.
2. **Receiver Discards Out-of-Order Frames:** If frame `2` is lost, and frames `3, 4` arrive, the receiver **discards `3` and `4`** and keeps resending `ACK 2` (or remains silent).
3. **Go-Back-N Retransmission:** When the timer for frame `2` expires at the sender, the sender **goes back to frame `2`** and retransmits `2, 3, 4, ...` (all frames in the current window from the lost frame onward).

```text
Sender (Ws = 4)                        Receiver (Wr = 1)
  ── Frame 0 ──────────────────────►  Accept 0, send ACK 1
  ── Frame 1 ──────────────────────►  Accept 1, send ACK 2
  ── Frame 2 ──── X (Lost)
  ── Frame 3 ──────────────────────►  Out of order (expect 2) -> DISCARD!
  ── Frame 4 ──────────────────────►  Out of order (expect 2) -> DISCARD!
  [Timeout for Frame 2]
  ── Frame 2 (Retransmit) ─────────►  Accept 2, send ACK 3
  ── Frame 3 (Retransmit) ─────────►  Accept 3, send ACK 4
  ── Frame 4 (Retransmit) ─────────►  Accept 4, send ACK 5
```

### Window Size Constraint: Why $W_S \le 2^m - 1$?
- With $m$ sequence bits ($2^m$ numbers, e.g., $m=2 \implies \{0,1,2,3\}$), if $W_S = 2^m = 4$:
  - Sender transmits `0, 1, 2, 3`. Receiver gets all 4, slides window to expect `0` next, and sends `ACK 0`.
  - If all ACKs are lost, sender times out and **retransmits `0, 1, 2, 3`**. Receiver cannot tell whether `0` is a **new frame `0`** or a **retransmission of old frame `0`**!
- Therefore, **maximum window size is $N \le 2^m - 1$** (minimum sequence numbers $= N + 1$, bits $= \lceil \log_2(N+1) \rceil$).

### Efficiency
$$\eta_{\text{GBN}} = \min\left(1,\; \frac{N}{1 + 2a}\right)$$
To achieve **100% link utilization**, choose $N \ge 1 + 2a$.

---

## 23. Selective Repeat (SR) ARQ

Improves upon Go-Back-N by eliminating unnecessary retransmissions on noisy links: **only the specific lost or corrupted frame is retransmitted**.

### Key Rules
1. **Equal Sender & Receiver Windows:** **$W_S = W_R = N$**.
2. **Out-of-Order Buffering:** If frame `2` is lost and frames `3, 4` arrive cleanly, the receiver **stores `3` and `4` in its buffer** (instead of discarding them) and sends a **`NACK 2`** (or Selective ACK for `3, 4`).
3. **Selective Retransmission:** Sender retransmits **only frame `2`**. Once `2` arrives, the receiver delivers `2, 3, 4` together in order to the Network layer and slides its window forward.
4. **Per-Frame Timers:** Sender maintains an independent timer for each unacknowledged frame in its window.

```text
Sender (Ws = 4)                        Receiver (Wr = 4)
  ── Frame 0 ──────────────────────►  Deliver 0, send ACK 0
  ── Frame 1 ──────────────────────►  Deliver 1, send ACK 1
  ── Frame 2 ──── X (Lost)
  ── Frame 3 ──────────────────────►  Buffer 3! Send NACK 2 (or SACK 3)
  ── Frame 4 ──────────────────────►  Buffer 4! Send SACK 4
  ── Frame 2 (Only 2 Retransmit!) ─►  Accept 2 -> Deliver 2,3,4 in order!
```

### Window Size Constraint: Why $W_S = W_R \le 2^{m-1}$?
- Both sender and receiver windows must never overlap in sequence space:
  $$W_S + W_R \le 2^m \implies N + N \le 2^m \implies \mathbf{N \le 2^{m-1}}$$
- **Example ($m = 2 \implies \{0,1,2,3\}$):** Max $W_S = W_R = 2^{2-1} = 2$.
  - If $W = 3$ were allowed: sender sends `0, 1, 2`; receiver accepts them and slides its window to `{3, 0, 1}`. If all 3 ACKs are lost, sender retransmits `0` — which falls inside receiver's new window `{3, 0, 1}`, causing silent data corruption!
- Minimum sequence numbers required for window $N$ is **$2N$** (bits $= \lceil \log_2(2N) \rceil$).

### Comparison: Stop-and-Wait vs. Go-Back-N vs. Selective Repeat

| Parameter | Stop-and-Wait ARQ | Go-Back-N ARQ | Selective Repeat ARQ |
| :--- | :---: | :---: | :---: |
| **Sender Window ($W_S$)** | $1$ | $N \le 2^m - 1$ | $N \le 2^{m-1}$ |
| **Receiver Window ($W_R$)** | $1$ | $1$ | $N \le 2^{m-1}$ |
| **Min Sequence Numbers** | $2$ ($1$ bit) | $N + 1$ | $2N$ |
| **Out-of-Order Handling** | Discarded | Discarded | **Buffered** and sorted |
| **ACK Type** | Single frame ACK | **Cumulative ACK** | Individual / Selective ACK + `NACK` |
| **Retransmission** | Single frame | Lost frame + all subsequent frames | **Only** lost/corrupted frame |
| **Ideal Utilization ($\eta$)** | $\dfrac{1}{1 + 2a}$ | $\min\left(1, \dfrac{N}{1 + 2a}\right)$ | $\min\left(1, \dfrac{N}{1 + 2a}\right)$ |
| **Goodput on Noisy Links** | Very low | Drops sharply (re-sends good frames) | **Highest** (minimal re-sends) |
| **Complexity & Memory** | Very Low | Moderate | High (per-frame timers + receiver buffer) |

---

# Part E: High-Yield Exam & Viva Q&A

## 24. High-Yield Exam & Viva Q&A

1. **What are the 5 components of a data communication system, and what are the 3 elements of a protocol?**
   - **Components:** Message, Sender, Receiver, Transmission Medium, and Protocol.
   - **Elements of a Protocol:** **Syntax** (data format/structure), **Semantics** (meaning of bits/control actions), and **Timing** (when and how fast data is sent).

2. **Why is Manchester encoding used in classic Ethernet despite needing double the bandwidth?**
   - Every bit period has a guaranteed mid-bit voltage transition, providing **built-in clock synchronization** (no long flat DC runs) and **zero DC component**, allowing transformer-coupled isolation on twisted-pair/coax lines.

3. **How many links and ports per node are needed in a full Mesh topology of $n = 8$ devices?**
   - Full-duplex links $= \dfrac{n(n-1)}{2} = \dfrac{8 \times 7}{2} = \mathbf{28}$ links; I/O ports per device $= n - 1 = \mathbf{7}$ ports.

4. **Differentiate between Synchronous TDM and Statistical TDM.**
   - Synchronous TDM assigns a fixed time slot to every source in each frame—if a source is idle, its slot is wasted. Statistical TDM dynamically allocates slots only to active sources (with small address tags), increasing bandwidth efficiency.

5. **Why does Datagram Packet Switching handle link failures better than Circuit Switching?**
   - Circuit switching reserves a fixed end-to-end physical path; if an intermediate link fails, the entire circuit breaks and must be re-established. In datagram switching, routers dynamically recompute paths and route subsequent packets around the failed link.

6. **Why is Optical Fiber immune to electromagnetic interference (EMI) unlike Twisted Pair and Coaxial cables?**
   - Copper cables carry electrical currents that pick up external electromagnetic noise (motors, power lines, lightning). Optical fiber transmits **photons (light pulses)** through glass/plastic, which are unaffected by electromagnetic fields.

7. **Compare OSI Layer 3 and TCP/IP Internet Layer with respect to connection services.**
   - The OSI model theoretically supports **both** connection-oriented and connectionless services at the Network layer (Layer 3), whereas the TCP/IP Internet layer (`IP`) provides **only connectionless** best-effort datagram service (leaving connection-oriented reliability to `TCP` at the Transport layer).

8. **When should you prefer Connectionless (`UDP`) over Connection-Oriented (`TCP`)?**
   - Prefer `UDP` when low latency matters more than retransmitting stale packets (VoIP, live video streaming, multiplayer gaming), for single-packet request/reply protocols (`DNS`, `DHCP`), or for broadcast/multicast traffic.

9. **What is the difference between the LLC and MAC sublayers of the Data Link Layer?**
   - **MAC (Lower sublayer)** handles framing, 48-bit physical MAC addressing, and shared-channel access control (CSMA/CD, CSMA/CA, token passing). **LLC (Upper sublayer, IEEE 802.2)** provides a uniform interface to Network-layer protocols, protocol multiplexing, and optional flow/error control.

10. **Why is Bit Stuffing preferred over Character Count framing?**
    - Character Count fails catastrophically if a single bit flip corrupts the count byte (the receiver loses frame alignment permanently). Bit Stuffing (`01111110` flags with `0` inserted after five `1`s) allows the receiver to resynchronize cleanly at the next valid flag and works for arbitrary bit lengths.

11. **Why is the maximum window size in Go-Back-N $2^m - 1$, whereas in Selective Repeat it is $2^{m-1}$?**
    - In **GBN** ($W_R = 1$), $W_S + W_R \le 2^m \implies N + 1 \le 2^m \implies N \le 2^m - 1$ (prevents an entire lost-ACK window from mimicking fresh frames). In **SR** ($W_S = W_R = N$), both windows slide independently, so $W_S + W_R \le 2^m \implies 2N \le 2^m \implies N \le 2^{m-1}$.

12. **A 1 Mbps link has a propagation delay of 20 ms and frame size of 1000 bits. What is Stop-and-Wait efficiency, and what window size gives 100% utilization in GBN/SR?**
    - $T_t = \frac{1000}{10^6} = 1\text{ ms}$, $T_p = 20\text{ ms} \implies a = \frac{T_p}{T_t} = 20$.
    - Stop-and-Wait $\eta = \frac{1}{1 + 2(20)} = \frac{1}{41} \approx \mathbf{2.44\%}$.
    - For 100% utilization in GBN/SR, $N \ge 1 + 2a = \mathbf{41}$ frames (requiring at least $N+1 = 42 \implies 6$-bit sequence numbers in GBN, or $2N = 82 \implies 7$-bit sequence numbers in SR).
