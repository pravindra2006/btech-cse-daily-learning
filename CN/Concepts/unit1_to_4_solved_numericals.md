# Computer Networks: Unit 1–4 Solved Revision Numericals & Traces

Fresh worked problems across all four units covering channel capacity, HDLC framing, CRC, ARQ, VLSM, IPv4 fragmentation, CSMA/CD, Slotted ALOHA, TCP sequence tracking, Token Bucket, TCP Reno congestion control, and RSA — verified end-to-end by [unit1_to_4_revision_verifier.py](../Practical/unit1_to_4_revision_verifier.py).

- Master Reference: [unit1_to_4_full_revision_summary.md](../Notes/unit1_to_4_full_revision_summary.md)

---

## Problem 1 (Unit 1): Channel Capacity (Nyquist & Shannon)

**Question:** A channel has bandwidth $B = 3\text{ kHz}$ and $\text{SNR}_{\text{dB}} = 20\text{ dB}$.
1. Compute the Shannon noisy channel capacity.
2. Compute the Nyquist noiseless limit if $L = 16$ signal levels are used.
3. If the sender transmits at $4000\text{ baud}$ with 16-QAM, what is the bit rate?

**Solution:**
1. Convert $\text{SNR}_{\text{dB}}$ to linear ratio: $\text{SNR} = 10^{20/10} = 100$.
   $$C_{\text{Shannon}} = B \log_2(1 + \text{SNR}) = 3000 \log_2(101) \approx 19{,}974.6\text{ bps}$$
2. Nyquist noiseless capacity ($L = 16 \implies 4\text{ bits/symbol}$):
   $$C_{\text{Nyquist}} = 2 B \log_2 L = 2(3000)(4) = 24{,}000\text{ bps}$$
3. Bit rate at $r = 4000\text{ baud}$ (below Nyquist max $2B = 6000\text{ baud}$):
   $$R = r \cdot \log_2(16) = 4000 \times 4 = 16{,}000\text{ bps}$$

---

## Problem 2 (Unit 1): Bit Stuffing, CRC-4 & ARQ Window Utilization

1. **HDLC Bit Stuffing:** Encode payload `011111110111110`.
   - Insert `0` immediately after every run of five consecutive `1`s:
   - `0` | `11111`**`0`** | `110` | `11111`**`0`** | `0` $\implies$ **`01111101101111100`** (unstuffing strips the `0` after every five `1`s).
2. **CRC-4 Computation:** Data $D = \texttt{101101}$, Generator $G = \texttt{1101}$ ($x^3 + x^2 + 1$, degree $r = 3$).
   - Append $3$ zeros: `101101000`.
   - Modulo-2 (XOR) division by `1101`:
     - `1011` $\oplus$ `1101` = `0110`, bring down `0` $\to$ `1100`
     - `1100` $\oplus$ `1101` = `0001`, bring down `100` $\to$ `1100`
     - `1100` $\oplus$ `1101` = `0001`, bring down `0` $\to$ remainder $R = \texttt{010}$.
   - Transmitted codeword: **`101101010`** (receiver XOR-division yields `000`).
3. **ARQ Efficiency:** Frame $L = 12{,}000\text{ bits}$, $BW = 2\text{ Mbps}$, distance $d = 600\text{ km}$, speed $v = 2 \times 10^8\text{ m/s}$.
   - $T_{\text{tx}} = \dfrac{12{,}000}{2 \times 10^6} = 6\text{ ms}$, $\quad T_{\text{prop}} = \dfrac{600{,}000}{2 \times 10^8} = 3\text{ ms} \implies a = \dfrac{3}{6} = 0.5$.
   - Stop-and-Wait utilization: $\eta = \dfrac{1}{1 + 2(0.5)} = 0.50\ (50\%)$.
   - Minimum window for $100\%$ utilization: $W \ge 1 + 2a = 2$.
   - Sequence-number bits ($W = 2$): GBN needs $2^m \ge 2 + 1 = 3 \implies m = 2\text{ bits}$; SR needs $2^m \ge 2(2) = 4 \implies m = 2\text{ bits}$. (For $W = 4$, both require $m = 3\text{ bits}$.)

---

## Problem 3 (Unit 2): VLSM Subnetting & IPv4 Packet Fragmentation

**Part A (VLSM):** Subnet `172.16.4.0/22` (`1024` addresses: `172.16.4.0`–`172.16.7.255`) for Engineering (`240` hosts), Operations (`110` hosts), Support (`45` hosts), and one WAN link (`2` hosts).
Allocate in **descending order**:
1. **Engineering (`240` hosts $\to$ block `256`, `/24`):** `172.16.4.0/24` (usable `.4.1`–`.4.254`, broadcast `.4.255`)
2. **Operations (`110` hosts $\to$ block `128`, `/25`):** `172.16.5.0/25` (usable `.5.1`–`.5.126`, broadcast `.5.127`)
3. **Support (`45` hosts $\to$ block `64`, `/26`):** `172.16.5.128/26` (usable `.5.129`–`.5.190`, broadcast `.5.191`)
4. **WAN Link (`2` hosts $\to$ block `4`, `/30`):** `172.16.5.192/30` (usable `.5.193`–`.5.194`, broadcast `.5.195`)

**Part B (IPv4 Fragmentation):** A `3000 B` IPv4 packet (`20 B` header + `2980 B` payload) passes over a link with `MTU = 1000 B`.
- Max aligned payload per fragment: $\left\lfloor \dfrac{1000 - 20}{8} \right\rfloor \times 8 = 122 \times 8 = \mathbf{976\text{ B}}$.

| Fragment | Total Length | Payload | `MF` Flag | `Fragment Offset` (Byte Start $/ 8$) |
| :---: | :---: | :---: | :---: | :---: |
| **F1** | `996 B` | `976 B` | `1` | `0 / 8 = 0` |
| **F2** | `996 B` | `976 B` | `1` | `976 / 8 = 122` |
| **F3** | `996 B` | `976 B` | `1` | `1952 / 8 = 244` |
| **F4** | `72 B` | `52 B` | `0` | `2928 / 8 = 366` |

---

## Problem 4 (Unit 2): Slotted ALOHA & CSMA/CD Minimum Frame Size

1. **Slotted ALOHA:** 40 stations each transmit with average load $0.02$ frames/slot.
   $$G = 40 \times 0.02 = 0.8 \implies S = G e^{-G} = 0.8 e^{-0.8} \approx 0.3595\ (35.95\%)$$
2. **CSMA/CD:** A $100\text{ Mbps}$ link spans $d = 250\text{ m}$ with signal speed $v = 2 \times 10^8\text{ m/s}$.
   - $T_{\text{prop}} = \dfrac{250}{2 \times 10^8} = 1.25\ \mu\text{s} \implies 2 T_{\text{prop}} = 2.5\ \mu\text{s}$.
   - Minimum frame $= 100 \times 10^6 \times 2.5 \times 10^{-6} = 250\text{ bits} \implies \lceil 250 / 8 \rceil = \mathbf{32\text{ bytes}}$ (IEEE 802.3 fixes `64 bytes` to allow repeater delays).

---

## Problem 5 (Unit 3): TCP Handshake, Data Transfer & Termination Trace

Client initial sequence number (`ISN_C = 1000`), Server `ISN_S = 5000`. Client sends a `400 B` request; Server replies with `1200 B`; Client initiates active close.

| Step | Direction | Flags | `Seq` | `Ack` | Data Len | State Note |
| :---: | :---: | :--- | :---: | :---: | :---: | :--- |
| 1 | `C -> S` | `SYN` | `1000` | `—` | `0` | Client `SYN_SENT` |
| 2 | `S -> C` | `SYN, ACK` | `5000` | `1001` | `0` | Server `SYN_RCVD` |
| 3 | `C -> S` | `ACK` | `1001` | `5001` | `0` | Both `ESTABLISHED` |
| 4 | `C -> S` | `PSH, ACK` | `1001` | `5001` | `400` | Next expected from C: `1401` |
| 5 | `S -> C` | `PSH, ACK` | `5001` | `1401` | `1200` | Piggybacked ACK for `400 B` |
| 6 | `C -> S` | `ACK` | `1401` | `6201` | `0` | C ACKs server's `1200 B` |
| 7 | `C -> S` | `FIN, ACK` | `1401` | `6201` | `0` | Client `FIN_WAIT_1` (`FIN` consumes 1 seq) |
| 8 | `S -> C` | `ACK` | `6201` | `1402` | `0` | Client `FIN_WAIT_2`, Server `CLOSE_WAIT` |
| 9 | `S -> C` | `FIN, ACK` | `6201` | `1402` | `0` | Server `LAST_ACK` |
| 10 | `C -> S` | `ACK` | `1402` | `6202` | `0` | Client `TIME_WAIT` ($2\text{ MSL}$), Server `CLOSED` |

---

## Problem 6 (Unit 4): Token Bucket, TCP Reno `cwnd` & RSA

1. **Token Bucket Burst:** Bucket capacity $B = 500\text{ KB}$, token rate $r = 1\text{ MB/s}$, peak rate $M = 5\text{ MB/s}$.
   $$S = \dfrac{B}{M - r} = \dfrac{0.5\text{ MB}}{5 - 1\text{ MB/s}} = \mathbf{0.125\text{ s}}, \qquad \text{Bytes sent during burst} = M \cdot S = \mathbf{625\text{ KB}}$$
2. **TCP Reno `cwnd` Trace (`init ssthresh = 8` MSS):**
   - Start: `cwnd = 1`, `ssthresh = 8`
   - RTT 1..3 (Slow Start): `1 -> 2 -> 4 -> 8`
   - RTT 4 (Congestion Avoidance): `8 -> 9`
   - Event: **3 Duplicate ACKs** $\implies$ `ssthresh = floor(9/2) = 4`, `cwnd = 4` (Fast Recovery, skips Slow Start)
   - RTT 6 (Congestion Avoidance): `4 -> 5`
   - Event: **Timeout** $\implies$ `ssthresh = floor(5/2) = 2`, `cwnd = 1`
3. **RSA Encryption & Decryption:** Pick $p = 7,\ q = 17$, $e = 5$, plaintext $M = 19$.
   - $n = 7 \times 17 = 119$, $\quad \phi(n) = 6 \times 16 = 96$.
   - Check $\gcd(5, 96) = 1$; inverse $d = 5^{-1} \bmod 96 = \mathbf{77}$ (since $5 \times 77 = 385 = 4 \times 96 + 1$).
   - **Encrypt:** $C = 19^5 \bmod 119 = \mathbf{66}$.
   - **Decrypt:** $M = 66^{77} \bmod 119 = \mathbf{19}$.
