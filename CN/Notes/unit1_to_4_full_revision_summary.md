# Computer Networks: Unit 1–4 Full Syllabus Revision Summary

Master pre-exam reference uniting **Unit 1 (Models, Physical & Data Link Layers)**, **Unit 2 (MAC, IPv4/IPv6 & Devices)**, **Unit 3 (Routing, Transport & Application)**, and **Unit 4 (Congestion, QoS, LAN/MAN/WAN & Security)**.

- Worked Numericals (Unit 1–4): [unit1_to_4_solved_numericals.md](../Concepts/unit1_to_4_solved_numericals.md)
- Automated Full-Syllabus Verifier: [unit1_to_4_revision_verifier.py](../Practical/unit1_to_4_revision_verifier.py)
- Detailed Unit Sheets: [Unit 1–2 Sheet](unit1_unit2_revision_sheet.md) · [Unit 3–4 Sheet](unit3_unit4_revision_sheet.md)

---

## 1. End-to-End Packet Journey & Header Overhead Cheat Sheet

```text
App Data ──► [TCP/UDP Header | Data] ──► [IP Header | Segment] ──► [L2 Header | Packet | FCS] ──► Line-Coded Bits
  (L5-7)       (L4: Segment/Datagram)       (L3: Packet)                (L2: Frame)               (L1: Signals)
```

| Layer | Key Addressing / Identifier | Key Header Size & Critical Fields | Core Mechanisms |
| :--- | :--- | :--- | :--- |
| **L7–L5 (App)** | URL, FQDN, MIME type | HTTP, DNS, SMTP, FTP, DHCP, SNMP | Client-Server, P2P, persistent/pipelined HTTP |
| **L4 (Transport)** | **16-bit Port** (`0–65535`) | **UDP:** 8 B fixed; **TCP:** 20–60 B (`Seq`, `Ack`, `rwnd`, flags) | Multiplexing, 3-way open / 4-way close, Slow Start/AIMD/Reno |
| **L3 (Network)** | **32-bit IPv4 / 128-bit IPv6** | **IPv4:** 20–60 B (`TTL`, `Flags`, 13b `Offset` in 8B units); **IPv6:** 40 B fixed | CIDR/VLSM, LPM, NAT/PAT, ARP, ICMP, Dijkstra (OSPF), Bellman-Ford (RIP) |
| **L2 (Data Link)** | **48-bit MAC** (`OUI + NIC`) | Ethernet II: 14 B hdr + 4 B FCS (min 64 B, MTU 1500 B); ATM: `5B + 48B` | Framing (byte/bit stuffing), CRC, ARQ (S&W/GBN/SR), CSMA/CD & CA |
| **L1 (Physical)** | Signal levels / Frequencies | Baud vs Bit rate ($R = r \log_2 L$) | NRZ/Manchester/AMI, ASK/FSK/PSK/QAM, FDM/TDM/WDM/CDMA, Switching |

---

## 2. Master Formula Sheet (Units 1–4)

| Topic | Formula | Exam Trap / Condition |
| :--- | :--- | :--- |
| **Nyquist (Noiseless)** | $C = 2B \log_2 L$ bps | Maximum symbol (baud) rate is $2B$ |
| **Shannon (Noisy)** | $C = B \log_2(1 + \text{SNR})$ bps | Convert dB first: $\text{SNR} = 10^{\text{SNR}_{\text{dB}} / 10}$ |
| **ARQ Link Utilization** | $a = \dfrac{T_{\text{prop}}}{T_{\text{tx}}}$, $\quad \eta_{\text{SAW}} = \dfrac{1}{1+2a}$, $\quad \eta_{\text{win}} = \min\!\left(1, \dfrac{W}{1+2a}\right)$ | GBN: $W_S \le 2^m - 1$, $W_R = 1$; SR: $W_S = W_R \le 2^{m-1}$ |
| **ALOHA Throughput** | Pure: $S = G e^{-2G}$ (max $18.4\%$); Slotted: $S = G e^{-G}$ (max $36.8\%$) | Vulnerable period: $2T_{\text{fr}}$ (Pure) vs $T_{\text{fr}}$ (Slotted) |
| **CSMA/CD Min Frame** | $L_{\min} \ge 2 T_{\text{prop}} \times BW = \dfrac{2d}{v} \times BW$ | Classic 802.3 standard: **64 B (512 bits)** |
| **CIDR / VLSM** | Total IPs $= 2^{32-p}$, Usable $= 2^{32-p} - 2$ | Always allocate **largest host requirement first** |
| **IPv4 Fragmentation** | $\text{MaxPayload} = 8 \lfloor (\text{MTU} - IHL)/8 \rfloor$, $\text{Offset} = \text{ByteStart}/8$ | Non-final payload MUST be a multiple of **8 bytes** |
| **Kamoun–Kleinrock** | Optimal hierarchy levels $k = \ln N$, table entries $\approx e \ln N$ | Trades slightly longer paths for $O(\ln N)$ routing tables |
| **Token Bucket Burst** | $S = \dfrac{B}{M - r}$ seconds ($M > r$) | $B$ = bucket capacity, $r$ = token fill rate, $M$ = peak output rate |
| **TCP Congestion** | Timeout: `ssthresh = cwnd/2`, `cwnd = 1`; 3-Dup ACK: `ssthresh = cwnd/2`, `cwnd = ssthresh` | Effective window $= \min(\text{cwnd}, \text{rwnd})$ |
| **SONET / ATM** | STS-1 $= 8000 \times (9 \times 90 \times 8) = 51.84\text{ Mbps}$; ATM $= \frac{48}{53} \approx 90.57\%$ | STS-$n$ rate $= n \times 51.84\text{ Mbps}$ |
| **RSA Crypto** | $n = pq,\ \phi(n) = (p-1)(q-1),\ ed \equiv 1 \pmod{\phi(n)}$ | Encrypt $C = M^e \bmod n$; Decrypt $M = C^d \bmod n$ |

---

## 3. Well-Known Ports & Protocol Transport Quick Lookup

| Port | Protocol | L4 | Purpose | Port | Protocol | L4 | Purpose |
| :---: | :--- | :---: | :--- | :---: | :--- | :---: | :--- |
| `20/21` | FTP Data / Control | TCP | File transfer (active data / control) | `80 / 443` | HTTP / HTTPS | TCP | Web (plaintext / TLS encrypted) |
| `22` | SSH | TCP | Encrypted remote shell | `110 / 143` | POP3 / IMAP4 | TCP | Mail retrieval (pull) |
| `23` | Telnet | TCP | Unencrypted remote terminal | `161 / 162` | SNMP / Traps | UDP | Network device monitoring |
| `25 / 587` | SMTP | TCP | Mail transfer (push) | `67 / 68` | DHCP | UDP | Dynamic IP (`DORA` broadcast) |
| `53` | DNS | UDP/TCP | Name resolution (`>512B` / AXFR $\to$ TCP) | `123` | NTP | UDP | Clock synchronization |

---

## 4. High-Yield Architecture & Security Contrasts

1. **Circuit vs. Datagram vs. Virtual Circuit:** Circuit reserves dedicated physical path/slots (constant delay, wastes silence). Datagram routes each packet independently (resilient, out-of-order possible). VC sets up a label-switched path (VCI/MPLS) so packets stay in order without dedicating idle bandwidth.
2. **Switch vs. Router:** Switch forwards by L2 **MAC** table (1 collision domain per port, **1 shared broadcast domain** unless VLANs). Router forwards by L3 **IP** Longest Prefix Match (isolates **both** collision and broadcast domains, strips/rebuilds L2 headers and decrements `TTL`).
3. **DVR (RIP) vs. LSR (OSPF):** DVR exchanges full routing vectors with **neighbors** via Bellman-Ford (slow convergence, Count-to-Infinity mitigated by Split Horizon + Poison Reverse). LSR floods link-state advertisements to **all** routers and runs Dijkstra locally on a complete LSDB.
4. **TCP 3-Way Handshake & `TIME_WAIT`:** 3-way prevents delayed duplicate `SYN`s from creating half-open sessions. `TIME_WAIT = 2 * MSL` ensures lost final `ACK`s are covered and stale segments drain from the network.
5. **IntServ vs. DiffServ:** IntServ (`RSVP`) reserves per-flow state on every router (hard guarantees, poor core scalability). DiffServ marks **6-bit DSCP** in IP headers for per-class **PHB** forwarding (high scalability).
6. **Symmetric vs. Asymmetric Crypto:** Symmetric (`AES`) is fast for bulk confidentiality (`O(n^2)` pairwise keys, no non-repudiation). Asymmetric (`RSA`, `ECC`) solves key distribution and provides digital signatures / non-repudiation (`O(n)` keys, slower modular arithmetic).
