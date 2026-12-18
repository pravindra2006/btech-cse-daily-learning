# Computer Networks: Unit 1 — Reference Models, Physical Layer & Data Link Layer

Related code: [Unit 1 Full Syllabus Notes (Intro, Models & Physical Layer)](./unit1_introduction_models_physical_layer.md) | [PyNetStack Simulator](../Practical/pynetstack/README.md) | [Unit 2 Notes](./unit2_mac_network_devices.md)

---

## 1. Data Communication Fundamentals

**Data communication** is the exchange of digital or analog data between two or more devices over a transmission medium (wired or wireless).

### 5 Components of Data Communication
1. **Message:** The information/data to be communicated (text, numbers, audio, video).
2. **Sender:** The device that generates and sends the message (workstation, phone, server).
3. **Receiver:** The device that receives the message.
4. **Transmission Medium:** The physical path through which the message travels (twisted pair, fiber optic, air/radio waves).
5. **Protocol:** A set of rules governing communication—defines **Syntax** (format/structure), **Semantics** (meaning of bits), and **Timing** (when and how fast to send).

### Characteristics of Effective Communication
- **Delivery:** Data must reach the correct destination.
- **Accuracy:** Data must arrive unaltered without undetected corruption.
- **Timeliness:** Data must arrive within an acceptable time window (critical for real-time audio/video).
- **Jitter:** Variation in packet arrival time; uneven delay degrades streaming quality.

### Data Flow (Transmission Modes)

```text
1. Simplex (Unidirectional — e.g., Keyboard -> CPU, TV Broadcast)
   [ Sender ] ──────────────────────────────► [ Receiver ]

2. Half-Duplex (Both ways, one at a time — e.g., Walkie-Talkie, Ethernet Hub)
   [ Device A ] ◄─────(one at a time)──────► [ Device B ]

3. Full-Duplex (Simultaneous both ways — e.g., Switched Ethernet, Telephone)
   [ Device A ] ════════════════════════════► [ Device B ]
                ◄════════════════════════════
```

### Evolution & Distributed Processing
- **ARPANET (1969):** Pioneered packet switching and fault-tolerant networking; later adopted **TCP/IP** (1983) to interconnect diverse networks into the modern **Internet** (DNS, HTTP/WWW, broadband, IPv6).
- **Distributed Processing:** Dividing a computational task across multiple independent networked computers instead of a single monolithic machine, improving reliability, scalability, and resource sharing.

---

## 2. Network Reference Models (OSI & TCP/IP)

### Layer Mapping & Protocol Data Units (PDUs)

```mermaid
flowchart LR
    subgraph OSI["OSI Model (7 Layers)"]
        L7["7. Application (Data)"]
        L6["6. Presentation (Data)"]
        L5["5. Session (Data)"]
        L4["4. Transport (Segment)"]
        L3["3. Network (Packet)"]
        L2["2. Data Link (Frame)"]
        L1["1. Physical (Bits)"]
    end

    subgraph TCPIP["TCP/IP Model (4 Layers)"]
        T4["4. Application (HTTP, DNS, SMTP, DHCP)"]
        T3["3. Transport (TCP, UDP)"]
        T2["2. Internet (IP, ICMP, ARP)"]
        T1["1. Network Access (Ethernet, Wi-Fi)"]
    end

    L7 --> T4
    L6 --> T4
    L5 --> T4
    L4 --> T3
    L3 --> T2
    L2 --> T1
    L1 --> T1
```

### Data Encapsulation & Decapsulation Flow

As data moves down the sender's protocol stack, each layer adds its own header (and trailer at Layer 2). The receiver strips them in reverse order:

```text
Sender Stack                                    Receiver Stack
[ Application Data ]                            [ Application Data ]
         │                                               ▲
         ▼  + Transport Header                           │  Strip TH
[ TH |   Data   ]             (Segment)         [ TH |   Data   ]
         │                                               ▲
         ▼  + Network Header                             │  Strip NH
[ NH | TH | Data ]            (Packet)          [ NH | TH | Data ]
         │                                               ▲
         ▼  + Frame Header & FCS Trailer                 │  Verify & Strip FH/FCS
[ FH | NH | TH | Data | FCS ] (Frame)           [ FH | NH | TH | Data | FCS ]
         │                                               ▲
         ▼  Encode to Bits / Signals                     │  Decode Signals to Bits
010110010111010100101... ──── Physical Medium ────► 010110010111010100101...
```

### OSI 7 Layers Summary

| Layer | Name | PDU | Core Responsibilities | Protocols / Examples |
| :---: | :--- | :--- | :--- | :--- |
| **7** | **Application** | Data | User interface, network services for apps | HTTP, HTTPS, FTP, SMTP, DNS, DHCP |
| **6** | **Presentation** | Data | Syntax/semantics, encryption, compression, encoding | TLS/SSL, JPEG, ASCII/UTF-8, MIME |
| **5** | **Session** | Data | Dialog control, session setup, checkpointing/sync | NetBIOS, RPC, PPTP |
| **4** | **Transport** | Segment / Datagram | Process-to-process delivery (ports), flow & error control | TCP, UDP |
| **3** | **Network** | Packet | Logical addressing (IP), routing, forwarding | IPv4, IPv6, ICMP, OSPF, BGP |
| **2** | **Data Link** | Frame | Node-to-node delivery, framing, MAC addressing, CRC, ARQ | Ethernet (802.3), Wi-Fi (802.11), PPP |
| **1** | **Physical** | Bit | Raw bit transmission, voltage levels, clock sync, cables | RJ45, Optical Fiber, NRZ, Manchester |

### OSI vs TCP/IP Comparison

| Aspect | OSI Model | TCP/IP Model |
| :--- | :--- | :--- |
| **Layers** | 7 layers | 4 layers (5 layers in updated hybrid view) |
| **Nature** | Conceptual / theoretical reference model | Practical implementation model used by the Internet |
| **Design Order** | Model defined first, protocols came later | Protocols built first, model derived afterward |
| **Protocol Dependency** | Protocol-independent | Built specifically around TCP/IP protocol suite |
| **Transport Guarantees** | Connection-oriented and connectionless at Layer 4; connection-oriented at Layer 3 | Connectionless at Internet layer (`IP`); both modes at Transport (`TCP` / `UDP`) |

### Connection-Oriented vs Connectionless Service
- **Connection-Oriented (e.g., TCP):** Handshake establishes connection first (`SYN -> SYN-ACK -> ACK`), maintains packet order, guarantees reliable delivery with ACKs/retransmission, and tears down cleanly.
- **Connectionless (e.g., UDP, IP):** Each packet/datagram is routed independently without prior setup; low latency and low overhead, but no built-in delivery or ordering guarantee.

---

## 3. Physical Layer

The Physical Layer converts raw bits into electrical, optical, or radio signals over physical media.

### A. Line Coding (Digital-to-Digital Conversion)
Line coding maps binary `0` and `1` into voltage waveforms. Key considerations: **clock synchronization** (avoiding long flat runs), **DC component**, and **bandwidth**.

Example bit stream: `0  1  0  0  1  1  1  0`

```text
Bits:           0     1     0     0     1     1     1     0
             +-----+-----+-----+-----+-----+-----+-----+-----+
NRZ-L        |  +V |  -V |  +V |  +V |  -V |  -V |  -V |  +V |
(0=+V, 1=-V) |     |     |     |     |     |     |     |     |
             +-----+-----+-----+-----+-----+-----+-----+-----+
             :     :     :     :     :     :     :     :     :
NRZ-I        |  +V |  -V |  -V |  -V |  +V |  -V |  +V |  +V |
(1=Invert)   |     |     |     |     |     |     |     |     |
             +-----+-----+-----+-----+-----+-----+-----+-----+
             :     :     :     :     :     :     :     :     :
Manchester   | H─L | L─H | H─L | H─L | L─H | L─H | L─H | H─L |
(IEEE 802.3: | ┐_  | _┌  | ┐_  | ┐_  | _┌  | _┌  | _┌  | ┐_  |
 0=H->L,1=L->H)
             :     :     :     :     :     :     :     :     :
Diff. Manch. | T   | NoT | T   | T   | NoT | NoT | NoT | T   |
(0=StartTrans|     |     |     |     |     |     |     |     |
 1=NoStartTr)|     |     |     |     |     |     |     |     |
```

- **NRZ-L / NRZ-I:** Simple and uses minimal bandwidth, but suffers from **baseline wandering** and loss of synchronization on long runs of `0`s (or `1`s in NRZ-L).
- **Manchester (IEEE 802.3 Ethernet):** Always transitions at mid-bit (**self-synchronizing**, zero DC component), but requires **double the bandwidth** (baud rate $= 2 \times$ bit rate).
- **Differential Manchester (IEEE 802.5 Token Ring):** Mid-bit transition always occurs for clocking; presence (`0`) or absence (`1`) of transition at bit start encodes the data—immune to polarity inversion.

### B. Digital-to-Analog Modulation
Used when transmitting digital bits over analog channels (modems, wireless):

| Technique | Parameter Varied | Description | Noise Immunity |
| :--- | :--- | :--- | :--- |
| **ASK** (Amplitude Shift Keying) | Amplitude | Binary `1` = high amplitude carrier, `0` = low/zero | Low (susceptible to attenuation/noise) |
| **FSK** (Frequency Shift Keying) | Frequency | Binary `1` = frequency $f_1$, `0` = frequency $f_2$ | Moderate (wider bandwidth needed) |
| **PSK** (Phase Shift Keying) | Phase | Binary `1` / `0` shift carrier phase (e.g., $0^\circ$ vs $180^\circ$ in BPSK) | High (most widely used, e.g., QPSK, QAM) |

### C. Multiplexing
Sharing one high-capacity physical link among multiple signals:

```text
FDM (Analog — Split Frequency)          TDM (Digital — Split Time)
Freq ▲                                  Time ──►
  f3 │ [ Ch 3 ]                           ┌────┬────┬────┬────┬────┬────┐
     │ ──────── guard band                │ S1 │ S2 │ S3 │ S1 │ S2 │ S3 │
  f2 │ [ Ch 2 ]                           └────┴────┴────┴────┴────┴────┘
     │ ──────── guard band                 Frame 1        Frame 2
  f1 │ [ Ch 1 ]
```

- **FDM (Frequency Division Multiplexing):** Analog signals occupy separate frequency bands separated by **guard bands** (Radio, Cable TV).
- **TDM (Time Division Multiplexing):**
  - *Synchronous TDM:* Fixed time slots pre-allocated per source; empty slots are wasted if a sender is idle.
  - *Statistical / Asynchronous TDM:* Slots dynamically allocated only to active senders (requires slot addressing overhead, higher link utilization).
- **WDM (Wavelength Division Multiplexing):** Optical equivalent of FDM over fiber using different light wavelengths.
- **CDMA (Code Division Multiple Access):** All stations transmit simultaneously over the entire bandwidth using mutually **orthogonal chipping codes** (Walsh codes).

### D. Switching Techniques

| Feature | Circuit Switching | Message Switching | Packet Switching |
| :--- | :--- | :--- | :--- |
| **Path Setup** | Dedicated physical path reserved beforehand | No dedicated path (store-and-forward whole message) | No dedicated physical path; split into packets |
| **Transmission** | Continuous stream, fixed bandwidth | Entire message buffered at each hop | Datagram (independent) or Virtual Circuit (logical path) |
| **Delay** | Setup delay + propagation delay only | Very high (large message storage/forwarding) | Variable queuing delay, zero setup in datagram |
| **Bandwidth Efficiency** | Low if idle | Moderate | High (statistical multiplexing) |
| **Example** | PSTN telephone network | Early telegraph / email relays | The Internet (IP) |

### E. Transmission Media & Physical Topologies
- **Guided Media:** Twisted Pair (`UTP` / `STP`, Cat5e/Cat6), Coaxial Cable (shielded copper core), Optical Fiber (`Single-mode` for long haul, `Multi-mode` for LANs — total internal reflection, EMI-immune).
- **Unguided Media:** Radio waves (omnidirectional), Microwaves (line-of-sight), Infrared (short-range line-of-sight).
- **Topologies** (for $n$ nodes):
  - **Mesh:** Every node connects to every other node -> $\frac{n(n-1)}{2}$ links, highest fault tolerance, highest cabling cost.
  - **Star:** Central hub/switch -> $n$ links, easy fault isolation, central node is single point of failure.
  - **Bus:** Single shared backbone cable with terminators -> low cost, backbone failure breaks network.
  - **Ring:** Unidirectional closed loop -> $n$ links, token passing, single break affects ring unless dual-ring.

---

## 4. Data Link Layer

Responsible for reliable **node-to-node** frame delivery across a single physical link. Splits into **LLC (Logical Link Control)** and **MAC (Medium Access Control)**.

### A. Framing & Stuffing
Framing encapsulates network packets into frames with start/end delimiters (`FLAG`). Stuffing prevents data bytes/bits from mimicking the `FLAG`:

1. **Byte / Character Stuffing:**
   - If the `FLAG` byte appears in payload, insert an **`ESC`** byte before it.
   - If `ESC` itself appears in payload, insert another **`ESC`** before it (`ESC ESC`).
   ```text
   Original Data : [ A ] [ FLAG ] [ ESC ] [ B ]
   Stuffed Frame : [FLAG] [ A ] [ESC][FLAG] [ESC][ESC] [ B ] [FLAG]
   ```

2. **Bit Stuffing (HDLC/PPP):**
   - Frame delimiter is `01111110` (six consecutive `1`s).
   - **Sender rule:** Whenever five consecutive `1`s (`11111`) occur in payload, automatically insert a `0` bit.
   - **Receiver rule:** After seeing five `1`s followed by `0`, strip the `0`.
   ```text
   Original Bits : 0 1 1 1 1 1 1 0 1 1 1 1 1 0 1
   Stuffed Bits  : 0 1 1 1 1 1[0]1 0 1 1 1 1 1[0]0 1
   ```

### B. Error Detection — Cyclic Redundancy Check (CRC)
CRC treats data as a binary polynomial and uses **modulo-2 division (XOR without borrow/carry)**:
1. Let generator polynomial $G(x)$ have degree $r$ ($r+1$ bits).
2. Append **$r$ zeros** to the $k$-bit dataword -> $(k+r)$-bit dividend.
3. Divide by $G(x)$ using XOR to obtain an $r$-bit remainder (**FCS / CRC**).
4. Replace the $r$ appended zeros with the FCS and transmit the $(k+r)$-bit codeword.
5. Receiver divides the received codeword by the same $G(x)$: **remainder $= 0 \implies$ no error detected**; non-zero $\implies$ discard frame.

#### Worked CRC Example
- **Dataword:** `1101011011`, **Generator $G$:** `10011` ($r = 4$ bits -> append `0000`)

```text
Pos: 0 1 2 3 4 5 6 7 8 9 10 11 12 13
     1 1 0 1 0 1 1 0 1 1  0  0  0  0
XOR  1 0 0 1 1
     ---------
     0 1 0 0 1 1          (pos 1..5 = 10011)
       1 0 0 1 1
       ---------
       0 0 0 0 0 1 0 1 1 0 (shift to pos 6: 10110)
                 1 0 0 1 1
                 ---------
                 0 0 1 0 1 0 0 (pos 8..12 = 10100)
                     1 0 0 1 1
                     ---------
                     0 0 1 1 1 0 (pos 10..13 = 1110)
```
- **CRC Remainder:** `1110` (4 bits) -> **Transmitted Codeword:** `1101011011` + `1110` = `11010110111110`.
- Dividing `11010110111110` by `10011` at the receiver yields remainder `0000`.

### C. Flow Control & Error Control (ARQ Protocols)

Let $T_t = \frac{\text{Frame Size}}{\text{Bandwidth}}$ (transmission delay), $T_p = \frac{\text{Distance}}{\text{Propagation Speed}}$ (propagation delay), and $a = \frac{T_p}{T_t}$.

#### 1. Stop-and-Wait ARQ
Sender sends **1 frame** and waits for `ACK` before sending the next. Retransmits on timeout.

```mermaid
sequenceDiagram
    participant S as Sender (Ws=1)
    participant R as Receiver (Wr=1)
    S->>R: Frame 0
    Note over R: Frame 0 OK
    R-->>S: ACK 1
    S->>R: Frame 1
    Note over R: Frame 1 Lost!
    Note over S: Timeout expires
    S->>R: Frame 1 (Retransmit)
    R-->>S: ACK 0
```
- **Efficiency:** $\eta = \frac{T_t}{T_t + 2T_p} = \frac{1}{1 + 2a}$ (very low when $a \gg 1$).
- **Minimum Sequence Numbers:** **$2$** (`0` and `1` -> 1 bit).

#### 2. Go-Back-N (GBN) ARQ
Sender can transmit up to **$N$ unacknowledged frames** in a pipeline (`W_s = N`), while receiver only accepts frames strictly **in order** (`W_r = 1`).
- Uses **cumulative ACKs** (`ACK k` confirms all frames up to $k-1$).
- If frame `k` is lost, receiver discards all subsequent frames `k+1, k+2, ...`, and sender **goes back and retransmits all frames from `k` onward**.
- **Efficiency:** $\eta = \min\left(1,\; \frac{N}{1 + 2a}\right)$.
- **Minimum Sequence Numbers:** **$N + 1$** (bits $= \lceil \log_2(N+1) \rceil$). If sequence space were only $N$, an entire window's ACKs being lost could look like $N$ fresh frames!

#### 3. Selective Repeat (SR) ARQ
Both sender and receiver maintain equal sliding windows (`W_s = W_r = N`).
- Receiver **buffers out-of-order frames** and sends `NACK` / selective ACK for missing frames.
- Sender retransmits **only the specific lost/corrupted frame**, saving bandwidth on noisy links.
- **Efficiency:** $\eta = \min\left(1,\; \frac{N}{1 + 2a}\right)$ (and higher effective goodput under errors than GBN).
- **Minimum Sequence Numbers:** **$2N$** (bits $= \lceil \log_2(2N) \rceil$), because $W_s + W_r \le \text{SeqSpace} \implies N + N \le 2N$.

### ARQ Protocol Comparison

| Parameter | Stop-and-Wait ARQ | Go-Back-N ARQ | Selective Repeat ARQ |
| :--- | :---: | :---: | :---: |
| **Sender Window (`W_s`)** | `1` | `N` | `N` |
| **Receiver Window (`W_r`)** | `1` | `1` | `N` |
| **Min Sequence Numbers** | `2` | `N + 1` | `2N` |
| **Out-of-Order Buffering** | No | No (discards) | Yes (buffers) |
| **Retransmission** | Single frame | Lost frame + all subsequent frames | Only lost/damaged frame |
| **Link Utilization ($\eta$)** | $\frac{1}{1 + 2a}$ | $\min(1, \frac{N}{1 + 2a})$ | $\min(1, \frac{N}{1 + 2a})$ |
| **Complexity** | Low | Moderate | High (per-frame timers & sorting) |
