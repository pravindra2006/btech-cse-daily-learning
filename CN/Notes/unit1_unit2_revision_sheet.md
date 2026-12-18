# Computer Networks: Unit 1 & Unit 2 — Revision Sheet & Exam Q&A

Quick-revision guide consolidating the highest-yield models, formulas, protocol rules, subnetting math, comparison tables, and viva/exam questions from **Unit 1** and **Unit 2**.

- Full Unit 1 Notes: [unit1_introduction_models_physical_layer.md](unit1_introduction_models_physical_layer.md) (Intro, OSI/TCP-IP & Physical Layer) · [unit1_osi_physical_datalink.md](unit1_osi_physical_datalink.md) (OSI, Physical & Data Link)
- Full Unit 2 Notes: [unit2_mac_network_devices.md](unit2_mac_network_devices.md)
- Unit 1–2 Simulator: [PyNetStack README](../Practical/pynetstack/README.md)
- Integrated Unit 1–2 Practice & Verification Script: [unit1_unit2_revision_practice.py](../Practical/unit1_unit2_revision_practice.py)

---

## Part A: Unit 1 Revision (Reference Models, Physical & Data Link Layers)

### 1. Data Communication & Reference Models (OSI & TCP/IP)
- **Transmission Modes:** **Simplex** (unidirectional: keyboard, broadcast TV), **Half-Duplex** (bidirectional, one at a time: walkie-talkie), **Full-Duplex** (simultaneous bidirectional: telephone, switched Ethernet).
- **Encapsulation Order:** Data $\to$ Segment/Datagram (L4) $\to$ Packet (L3) $\to$ Frame (L2, header + trailer/FCS) $\to$ Bits (L1).

| OSI Layer | TCP/IP Layer | PDU | Core Responsibilities & Examples |
| :--- | :--- | :--- | :--- |
| 7. Application | Application | Data | User protocols: HTTP, DNS, SMTP, FTP, DHCP |
| 6. Presentation | Application | Data | Translation, encryption (TLS), compression |
| 5. Session | Application | Data | Dialog control, checkpoints, session sync |
| 4. Transport | Transport | Segment / Datagram | Process-to-process delivery, ports, TCP/UDP |
| 3. Network | Internet | Packet | Logical addressing (IP), routing, fragmentation |
| 2. Data Link | Network Access | Frame | MAC addressing, framing, CRC, ARQ (LLC + MAC) |
| 1. Physical | Network Access | Bits | Signals, line coding, bit rate, cables, hubs |

### 2. Physical Layer: Signals, Capacity, Multiplexing & Switching
- **Line Coding Key Facts:**
  - **Unipolar NRZ:** High DC component, no self-clocking.
  - **Polar NRZ-L / NRZ-I:** NRZ-I inverts on `1` (better for long `1`s, still fails on long `0`s).
  - **Manchester / Differential Manchester:** Mid-bit transition on every bit $\implies$ **built-in clock sync & zero DC component**, at the cost of **2× baud rate** ($N$ bps needs $2N$ baud).
  - **Bipolar AMI:** `0` = zero voltage, `1` = alternating $+V/-V$ $\implies$ zero DC, single-bit error detection via bipolar violation.
- **Bit Rate vs. Baud Rate & Channel Capacity:**
  - Bit rate $R = r \cdot \log_2 L$ (where $r$ = baud/symbol rate, $L$ = signal levels).
  - **Nyquist (Noiseless):** $C = 2B \log_2 L$ bps.
  - **Shannon (Noisy):** $C = B \log_2(1 + \text{SNR})$ bps, where $\text{SNR}_{\text{dB}} = 10 \log_{10}(\text{SNR})$.
- **Multiplexing:** **FDM** (analog frequency bands + guard bands), **WDM** (optical wavelengths on fiber), **Synchronous TDM** (fixed slots; wastes empty slots), **Statistical TDM** (dynamic slots with address header).
- **Switching:**
  - **Circuit Switching:** Dedicated path via Setup $\to$ Transfer $\to$ Teardown; fixed delay, wastes idle bandwidth (PSTN).
  - **Datagram Packet Switching:** Independent routing per packet, out-of-order possible, no setup (IP).
  - **Virtual Circuit (VC):** Label/VCI switched along pre-established path, in-order delivery (MPLS, Frame Relay, ATM).

### 3. Data Link Layer: Framing, CRC & ARQ Protocols
- **Framing & Transparency:**
  - **Byte/Character Stuffing:** Frame delimited by `FLAG`; any data `FLAG` or `ESC` is prefixed by `ESC`.
  - **Bit Stuffing (HDLC):** Flag is `01111110`; sender inserts a `0` after every **five consecutive `1`s** (`11111` $\to$ `111110`); receiver strips that `0`.
- **CRC (Cyclic Redundancy Check):**
  - Generator $G(x)$ of degree $r$ $\implies$ append $r$ zero bits to data $D(x)$, divide modulo-2 (XOR), append remainder $R(x)$ to form codeword $T(x)$.
  - **Error Detection Guarantees for $G(x)$:** Detects all single-bit errors if $\ge 2$ terms ($x^0$ and $x^k$ nonzero); detects all odd-weight errors if $(x+1) \mid G(x)$; detects all burst errors of length $\le r$.
- **ARQ Flow & Error Control:** Let $a = \dfrac{T_{\text{prop}}}{T_{\text{tx}}}$, where $T_{\text{tx}} = \dfrac{L}{B}$ and $T_{\text{prop}} = \dfrac{d}{v}$.

| ARQ Protocol | Sender Window ($W_S$) | Receiver Window ($W_R$) | Min Seq Bits ($m$ for $W$) | Ideal Link Utilization ($\eta$) |
| :--- | :---: | :---: | :---: | :---: |
| **Stop-and-Wait** | $1$ | $1$ | $1$ ($2$ seq nos.) | $\dfrac{1}{1 + 2a}$ |
| **Go-Back-$N$ (GBN)** | $W \le 2^m - 1$ | $1$ | $2^m \ge W + 1$ | $\min\left(1,\ \dfrac{W}{1 + 2a}\right)$ |
| **Selective Repeat (SR)** | $W \le 2^{m-1}$ | $W \le 2^{m-1}$ | $2^m \ge 2W$ | $\min\left(1,\ \dfrac{W}{1 + 2a}\right)$ |

---

## Part B: Unit 2 Revision (MAC Sublayer, IPv4/IPv6 & Network Devices)

### 1. Medium Access Control (MAC) Sublayer
- **Random Access Throughput ($G$ = offered load in frames per frame-time):**
  - **Pure ALOHA:** Vulnerable period = $2 T_{\text{fr}}$; $S = G e^{-2G}$; **$S_{\max} = \frac{1}{2e} \approx 18.4\%$** at $G = 0.5$.
  - **Slotted ALOHA:** Vulnerable period = $1 T_{\text{fr}}$; $S = G e^{-G}$; **$S_{\max} = \frac{1}{e} \approx 36.8\%$** at $G = 1$.
- **CSMA Variants:** **1-Persistent** (transmit immediately when idle; high collision at load), **Non-Persistent** (wait random time if busy; lower collisions, higher delay), **$p$-Persistent** (slotted; transmit with prob $p$, defer with $1-p$).
- **CSMA/CD (IEEE 802.3 Wired Ethernet):**
  - Collision detection requires **$T_{\text{tx}} \ge 2 T_{\text{prop}}$** $\implies$ Min Frame Size $= 2 T_{\text{prop}} \times \text{Bandwidth}$ (**64 Bytes = 512 bits** for classic 10 Mbps Ethernet over 2500 m).
  - After $k$ collisions (max $16$, cap backoff at $c = \min(k, 10)$), pick $R \in \{0, \dots, 2^c - 1\}$ slot times (Binary Exponential Backoff).
- **CSMA/CA (IEEE 802.11 Wi-Fi):** Wireless nodes cannot hear collisions while transmitting; uses **DIFS/SIFS**, **RTS/CTS** virtual carrier sensing (**NAV**) to mitigate the **Hidden Terminal Problem** (and reduces Exposed Terminal interference).
- **CDMA:** Each station gets an orthogonal Walsh chip code $c_i \in \{+1, -1\}^m$ ($c_i \cdot c_j = 0$ for $i \ne j$, $c_i \cdot c_i = m$). Combined signal $S = \sum d_i c_i$; recover data via $\frac{S \cdot c_i}{m}$.

### 2. IPv4 Addressing, Subnetting & NAT
- **Classful Ranges:**
  - **Class A (`0...`):** `1–126` (`/8`, $2^{24}-2$ hosts); `127.0.0.0/8` = loopback.
  - **Class B (`10...`):** `128–191` (`/16`, $2^{16}-2$ hosts).
  - **Class C (`110...`):** `192–223` (`/24`, $254$ hosts).
  - **Class D (`1110...`):** `224–239` (Multicast); **Class E (`1111...`):** `240–255` (Experimental).
- **Private IPv4 (RFC 1918):** `10.0.0.0/8`, `172.16.0.0/12` (`172.16`–`172.31`), `192.168.0.0/16`. APIPA link-local: `169.254.0.0/16`.
- **CIDR & Subnetting Formulas (`/p` prefix, host bits $h = 32 - p$):**
  - Block size in active octet $= 256 - \text{MaskOctet}$; Total addresses $= 2^h$; Usable hosts $= 2^h - 2$ (exception: `/31` point-to-point RFC 3021 has 2 usable, `/32` = single host).
  - **VLSM Rule:** Always allocate subnets in **descending order of required host count** so larger aligned power-of-2 blocks never overlap smaller ones.
- **NAT vs. PAT (NAPT):** Static/Dynamic NAT maps IP $\leftrightarrow$ IP; **PAT** maps many private `(IP, Port)` pairs to one public IP using distinct source ports.

### 3. IPv4 Header & Supporting Protocols (ARP, DHCP, ICMP)
- **IPv4 Header (`20–60 B`):** `Version (4b)`, `IHL (4b, 5–15 words)`, `Total Length (16b)`, `Identification (16b)`, `Flags (3b: 0 | DF | MF)`, `Fragment Offset (13b, in 8-byte units!)`, `TTL (8b)`, `Protocol (8b: 1=ICMP, 6=TCP, 17=UDP)`, `Header Checksum (16b — recomputed at every hop as TTL decrements)`.
- **Fragmentation Rule:** Every non-final fragment's payload must be a **multiple of 8 bytes**. $\text{Offset} = \dfrac{\text{Byte Start}}{8}$, and `MF = 1` for all fragments except the last (`MF = 0`).
- **ARP (Address Resolution Protocol):** Maps **IPv4 $\to$ MAC** on the local broadcast domain via **Broadcast ARP Request** + **Unicast ARP Reply** (Gratuitous ARP detects IP conflicts).
- **DHCP (`DORA`):** **D**iscover (Broadcast `0.0.0.0 -> 255.255.255.255`) $\to$ **O**ffer $\to$ **R**equest $\to$ **A**CK (UDP ports `67/68`).
- **ICMPv4:** Error reporting (`Destination Unreachable` Type 3, `Time Exceeded` Type 11 for `traceroute`) and query (`Echo Request/Reply` Type 8/0 for `ping`).

### 4. IPv6 & Network Devices
- **IPv6 Rules:** 128-bit address in eight 16-bit hex groups; drop leading zeros in each group; replace longest run of all-zero groups with `::` (**at most once**).
  - Key prefixes: `::/128` (unspecified), `::1/128` (loopback), `2000::/3` (Global Unicast), `FE80::/10` (Link-Local), `FF00::/8` (Multicast).
  - **Fixed 40-Byte Base Header:** No header checksum, no router fragmentation (path MTU discovery + Extension Header), `Next Header` chains extension headers/L4, `Hop Limit` replaces `TTL`.

| Device | OSI Layer | Forwarding Key | Collision Domains | Broadcast Domains |
| :--- | :---: | :--- | :---: | :---: |
| **Repeater / Hub** | L1 (Physical) | Blind electrical/bit broadcast | **1 shared** | **1 shared** |
| **Bridge / Switch** | L2 (Data Link) | MAC address table (CAM) | **1 per port** | **1 shared** (unless VLANs) |
| **Router** | L3 (Network) | IP routing table (LPM) | **1 per port** | **1 per port / subnet** |
| **Gateway** | L4–L7 | Protocol / app translation | Per interface | Per interface |

---

## Part C: High-Yield Exam & Viva Q&A

1. **Why does Selective Repeat limit window size to $2^{m-1}$ instead of $2^m - 1$?**
   - If $W > 2^{m-1}$ (e.g., $m=2$, seq `0..3`, $W=3$), and all 3 ACKs are lost, the sender retransmits `0,1,2` while the receiver has already slid its window to `{3,0,1}` — mistaking retransmitted old frame `0` for new frame `0`. Limiting $W_S + W_R \le 2^m$ ($W \le 2^{m-1}$) prevents window overlap.
2. **Why is Ethernet minimum frame size 64 bytes (512 bits)?**
   - The sender must still be transmitting when the worst-case collision signal returns from the far end ($2 T_{\text{prop}}$). At $10\text{ Mbps}$ with max round-trip delay $\approx 51.2\ \mu\text{s}$, $10^7 \times 51.2 \times 10^{-6} = 512\text{ bits} = 64\text{ bytes}$.
3. **Why is IPv4 `Fragment Offset` measured in 8-byte units?**
   - `Fragment Offset` is 13 bits ($2^{13} = 8192$), whereas `Total Length` is 16 bits (up to $65535\text{ B}$). Dividing byte offsets by $8$ ($2^3$) scales $8192 \times 8 = 65536$, matching the max IPv4 datagram size.
4. **Why did IPv6 drop the Header Checksum and Router Fragmentation?**
   - Link-layer CRC and Transport-layer (TCP/UDP) checksums already verify integrity (and UDP checksum is mandatory in IPv6), so skipping per-hop header checksum recomputation speeds up router forwarding. Dropping router fragmentation avoids CPU overhead at core routers.
5. **How does a Switch differ from a Hub and a Router?**
   - Hub repeats signals to all ports (1 collision domain, 1 broadcast domain). Switch learns MACs and isolates collision domains per port (still forwards L2 broadcasts). Router separates both collision and broadcast domains and forwards across IP subnets.
6. **What is the difference between Baud Rate and Bit Rate?**
   - Baud rate is signal changes (symbols) per second; Bit rate is bits per second ($R = r \log_2 L$). In Manchester coding, each bit needs 2 signal transitions, so Baud rate = $2 \times$ Bit rate; in 16-QAM, each symbol carries 4 bits, so Bit rate = $4 \times$ Baud rate.
7. **Why does Slotted ALOHA double the efficiency of Pure ALOHA?**
   - Restricting transmissions to slot boundaries cuts the vulnerable collision window from $2 T_{\text{fr}}$ to $1 T_{\text{fr}}$, raising $S_{\max}$ from $\frac{1}{2e}$ ($18.4\%$) to $\frac{1}{e}$ ($36.8\%$).
8. **Why must VLSM allocate the largest subnet first?**
   - Subnets must start at multiples of their block size ($2^h$). Allocating smaller blocks first can fragment aligned boundaries and block placement of a larger contiguous power-of-2 subnet later.
