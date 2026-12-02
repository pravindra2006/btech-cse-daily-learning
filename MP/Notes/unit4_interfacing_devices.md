# Unit 4: Interfacing Devices (8255, Keyboard/7-Seg, 8254/8253, 8259A, DMA & 8237) — Detailed Notes

Related notes: [Unit 3: 8086 Instruction Set](./unit3_8086_instruction_set.md) | [8086 Architecture & Pinout](./8086_microprocessor.md) | [8085 Notes](./8085_microprocessor.md)

---

## Syllabus Topics Covered
1. [8255 Programmable Peripheral Interface (PPI)](#1-8255-programmable-peripheral-interface-ppi)
2. [Interfacing Keyboard and Seven-Segment Display](#2-interfacing-keyboard-and-seven-segment-display)
3. [8254 (8253) Programmable Interval Timer (PIT)](#3-8254-8253-programmable-interval-timer-pit)
4. [8259A Programmable Interrupt Controller (PIC)](#4-8259a-programmable-interrupt-controller-pic)
5. [Direct Memory Access (DMA) and 8237 DMA Controller](#5-direct-memory-access-dma-and-8237-dma-controller)

---

## 1. 8255 Programmable Peripheral Interface (PPI)

The **Intel 8255 / 8255A** is a general-purpose programmable parallel I/O device (40-pin DIP, `+5V` supply) designed to interface microprocessors (8085/8086) with external peripherals such as keyboards, 7-segment displays, ADCs, DACs, stepper motors, and printers.

### Key Features
- **24 programmable I/O pins** organized into three 8-bit bidirectional ports: **Port A (`PA0–PA7`)**, **Port B (`PB0–PB7`)**, and **Port C (`PC0–PC7`)**.
- **Port C** can be split into two independent 4-bit nibbles: **Port C Upper (`PC4–PC7`)** and **Port C Lower (`PC0–PC3`)**.
- Internally organized into two control groups:
  - **Group A:** Port A (`8-bit`) + Port C Upper (`4-bit`).
  - **Group B:** Port B (`8-bit`) + Port C Lower (`4-bit`).
- Compatible with TTL logic levels and supports both **Bit Set/Reset (BSR)** and **3 I/O Modes (Mode 0, Mode 1, Mode 2)**.
- On `RESET`, the Control Register is cleared (`00H`), initializing **all 24 port pins as inputs** (safe high-impedance state).

### A. Internal Block Diagram & Architecture

![8255 PPI Internal Block Diagram (GeeksforGeeks)](./images/gfg_8255_block_diagram.png)

1. **Data Bus Buffer:** Bidirectional 8-bit tri-state buffer (`D0–D7`) interfacing 8255 to the CPU data bus; carries data, control words, and status words.
2. **Read/Write Control Logic:** Receives `CS'`, `RD'`, `WR'`, `A1`, `A0`, and `RESET` from the CPU/address decoder and controls internal data routing.
3. **Group A & Group B Control:** Accepts control words from the CPU and configures the direction and operating mode of their respective ports.
4. **Ports A, B, and C:**
   - **Port A:** 8-bit data output latch/buffer and 8-bit input latch (supports Mode 0, 1, and 2).
   - **Port B:** 8-bit data output latch/buffer and 8-bit input buffer (supports Mode 0 and 1).
   - **Port C:** 8-bit output latch/buffer and input buffer; serves as simple I/O (Mode 0), bit-level control (BSR), or **handshake/interrupt status lines** (Modes 1 & 2).

### B. Pin Diagram & Port Addressing

![8255 PPI 40-Pin Diagram (GeeksforGeeks)](./images/gfg_8255_pin_diagram.png)

| `CS'` | `A1` | `A0` | Selected Register / Port | Allowed Operations | Example Port Addr |
| :---: | :---: | :---: | :--- | :--- | :---: |
| `0` | `0` | `0` | **Port A** | Read / Write | `80H` |
| `0` | `0` | `1` | **Port B** | Read / Write | `81H` |
| `0` | `1` | `0` | **Port C** | Read / Write | `82H` |
| `0` | `1` | `1` | **Control Word Register (CWR)** | Write Only (No Read) | `83H` |
| `1` | `X` | `X` | **Chip Deselected** | Data bus tri-stated | — |

### C. Control Word Formats (BSR Mode vs I/O Mode)

#### 1. Bit Set/Reset (BSR) Mode (`D7 = 0`)
Used exclusively to **set (`1`) or reset (`0`) any single bit of Port C (`PC0–PC7`)** without disturbing other Port C bits. Does not affect Port A or Port B modes.

![8255 Control Register in BSR Mode (GeeksforGeeks)](./images/gfg_8255_bsr_control_word.png)

| Bit | `D7` | `D6` | `D5` | `D4` | `D3` | `D2` | `D1` | `D0` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Function** | `0` (BSR) | `X` | `X` | `X` | `B2` | `B1` | `B0` | `S/R` (`1`=Set, `0`=Reset) |

- Example: To **SET `PC5`** (`101`): Control Word = `0000 1011` = `0BH`.

#### 2. Input/Output (I/O) Mode (`D7 = 1`)

![8255 Control Register in I/O Mode (GeeksforGeeks)](./images/gfg_8255_io_control_word.png)

| Bit(s) | Field | Values |
| :--- | :--- | :--- |
| `D7` | Mode Set Flag | `1` = I/O Mode |
| `D6–D5` | **Group A Mode** | `00` = Mode 0, `01` = Mode 1, `1X` = Mode 2 |
| `D4` | **Port A Direction** | `1` = Input, `0` = Output |
| `D3` | **Port C Upper (`PC4–PC7`)** | `1` = Input, `0` = Output |
| `D2` | **Group B Mode** | `0` = Mode 0, `1` = Mode 1 |
| `D1` | **Port B Direction** | `1` = Input, `0` = Output |
| `D0` | **Port C Lower (`PC0–PC3`)** | `1` = Input, `0` = Output |

### D. Operating Modes of 8255

| Mode | Name | Supported Ports | Key Characteristics |
| :--- | :--- | :--- | :--- |
| **Mode 0** | **Basic / Simple I/O** | Port A, Port B, Port C (Upper & Lower) | No handshaking, no interrupts; outputs are **latched**, inputs are **not latched** (buffered only). |
| **Mode 1** | **Strobed / Handshake I/O** | Port A and/or Port B (Port C supplies 3 handshake lines per port) | Both inputs and outputs are **latched**; supports interrupt-driven I/O (`INTR`); remaining 2 Port C pins can be simple I/O. |
| **Mode 2** | **Bidirectional Bus I/O** | **Port A only** (`PA0–PA7` bidirectional) | Uses **5 bits of Port C (`PC3–PC7`)** for bidirectional handshaking + interrupts; Port B can run in Mode 0 or Mode 1 simultaneously. |

![8255 Mode 1 Handshake Concept with Printer (GeeksforGeeks)](./images/gfg_8255_mode1_handshake.png)

**Mode 1 Handshake Signals Summary:**
- **Mode 1 Input:** `STB'` (Strobe from peripheral latches data into port), `IBF` (Input Buffer Full output to peripheral), `INTR` (Interrupt Request to CPU if `INTE` enabled).
  - *Port A uses:* `PC4` (`STB_A'`), `PC5` (`IBF_A`), `PC3` (`INTR_A`).
  - *Port B uses:* `PC2` (`STB_B'`), `PC1` (`IBF_B`), `PC0` (`INTR_B`).
- **Mode 1 Output:** `OBF'` (Output Buffer Full tells peripheral data is ready), `ACK'` (Acknowledge from peripheral clears `OBF'`), `INTR` (Interrupt Request to CPU when ready for next byte).
  - *Port A uses:* `PC7` (`OBF_A'`), `PC6` (`ACK_A'`), `PC3` (`INTR_A`).
  - *Port B uses:* `PC1` (`OBF_B'`), `PC2` (`ACK_B'`), `PC0` (`INTR_B`).

**Mode 2 (Port A Bidirectional) Handshake Signals:**
- `PC7` (`OBF'`), `PC6` (`ACK'`), `PC4` (`STB'`), `PC5` (`IBF`), `PC3` (`INTR`), while `PC0–PC2` remain available for Port B Mode 1 or simple I/O.

---

## 2. Interfacing Keyboard and Seven-Segment Display

![8255 Interfacing 4x4 Matrix Keyboard and 7-Segment Display](./images/diag_8255_keyboard_7seg.svg)

### A. 4×4 Matrix Keyboard Interfacing with 8255
Connecting 16 keys directly would waste 16 I/O pins. A **4×4 matrix** arranges 16 switches across **4 Rows (`R0–R3`)** and **4 Columns (`C0–C3`)**, requiring only **8 pins** (e.g., `PA0–PA3` as output rows, `PB0–PB3` as input columns pulled HIGH via `10 kΩ` resistors).

#### Step-by-Step Key Detection & Debouncing Algorithm
1. **Configure 8255:** Set Port A as **Output** (rows) and Port B as **Input** (columns) in Mode 0 (Control Word = `10000010B` = `82H`).
2. **Wait for Key Release:** Ground all rows (`00H` on Port A) and read Port B until lower nibble = `0FH` (all keys released).
3. **Wait for Key Press:** Ground all rows (`00H` on Port A) and poll Port B until `(PB & 0FH) ≠ 0FH` (some column pulled LOW).
4. **Software Debouncing:** Wait **10–20 ms** (mechanical switch contacts bounce for ~5–15 ms) and re-read Port B to confirm a genuine press.
5. **Identify Row & Column (Scanning):**
   - Ground **one row at a time**: `1110B` (`0EH`) for Row 0, `1101B` (`0DH`) for Row 1, `1011B` (`0BH`) for Row 2, `0111B` (`07H`) for Row 3.
   - Read Port B; the column bit that reads `0` identifies `(Row, Col)`.
   - Compute key index `Key = Row × 4 + Col` (`00H–0FH`), or look up ASCII/7-segment code from a table.

#### 8086 Assembly Program: 4×4 Matrix Key Scan (Ports: `PA=80H, PB=81H, CWR=83H`)
```assembly
MOV AL, 82H         ; Port A = Output (rows), Port B = Input (cols), Mode 0
OUT 83H, AL

WAIT_PRESS:
    MOV AL, 00H
    OUT 80H, AL     ; Ground all 4 rows
    IN  AL, 81H
    AND AL, 0FH
    CMP AL, 0FH     ; Any key pressed?
    JE  WAIT_PRESS

    CALL DELAY_20MS ; Debounce delay
    IN  AL, 81H
    AND AL, 0FH
    CMP AL, 0FH
    JE  WAIT_PRESS  ; False bounce -> retry

; Scan row by row
    MOV BL, 00H     ; Row index = 0..3
    MOV CL, 0FEH    ; Mask 1111 1110B (PA0 = 0)
NEXT_ROW:
    MOV AL, CL
    OUT 80H, AL     ; Activate one row
    IN  AL, 81H
    AND AL, 0FH
    CMP AL, 0FH
    JNE FOUND_KEY   ; Key is in this row!
    ROL CL, 1       ; Shift 0 bit to next row
    ADD BL, 04H     ; Next row adds 4 to key code
    CMP BL, 10H
    JB  NEXT_ROW
    JMP WAIT_PRESS

FOUND_KEY:
    ; AL has column pattern (one 0 bit in bits 0..3)
    MOV DL, 00H
FIND_COL:
    ROR AL, 1
    JNC COL_DONE    ; CF = 0 -> found column
    INC DL
    JMP FIND_COL
COL_DONE:
    ADD BL, DL      ; BL = Final Key Code (00H..0FH)
```

### B. Seven-Segment Display Interfacing with 8255
A seven-segment display contains 7 LEDs (`a, b, c, d, e, f, g`) plus an optional decimal point (`dp`).

| Type | Common Pin Connection | Segment ON Logic | Typical 8255 Wiring |
| :--- | :--- | :---: | :--- |
| **Common Cathode (CC)** | All cathodes tied to **GND** | `1` (HIGH) | `PA0–PA7` → `a..g, dp` via `330 Ω` resistors |
| **Common Anode (CA)** | All anodes tied to **`+5V`** | `0` (LOW) | Same wiring; CA code = bitwise complement (`~CC`) |

#### 7-Segment Hex Lookup Table (`dp g f e d c b a`, where `PA0 = a` .. `PA6 = g`, `PA7 = dp = 0`)

| Digit | Segments Lit | Common Cathode (Hex) | Common Anode (Hex) |
| :---: | :--- | :---: | :---: |
| **`0`** | `a, b, c, d, e, f` | `3FH` | `C0H` |
| **`1`** | `b, c` | `06H` | `F9H` |
| **`2`** | `a, b, d, e, g` | `5BH` | `A4H` |
| **`3`** | `a, b, c, d, g` | `4FH` | `B0H` |
| **`4`** | `b, c, f, g` | `66H` | `99H` |
| **`5`** | `a, c, d, f, g` | `6DH` | `92H` |
| **`6`** | `a, c, d, e, f, g` | `7DH` | `82H` |
| **`7`** | `a, b, c` | `07H` | `F8H` |
| **`8`** | `a, b, c, d, e, f, g` | `7FH` | `80H` |
| **`9`** | `a, b, c, d, f, g` | `6FH` | `90H` |
| **`A`** | `a, b, c, e, f, g` | `77H` | `88H` |
| **`b`** | `c, d, e, f, g` | `7CH` | `83H` |
| **`C`** | `a, d, e, f` | `39H` | `C6H` |
| **`d`** | `b, c, d, e, g` | `5EH` | `A1H` |
| **`E`** | `a, d, e, f, g` | `79H` | `86H` |
| **`F`** | `a, e, f, g` | `71H` | `8EH` |

**Multiplexed Multi-Digit Display:** Connect all digit segments (`a–g`) in parallel to **Port A** (through current-limiting resistors), and use **Port B (`PB0–PB3`)** via NPN driver transistors to enable one digit's common cathode at a time, refreshing every 1–5 ms (persistence of vision).

#### 8086 Program: Display `0` to `9` Repeatedly on Common-Cathode 7-Segment (`PA=80H, CWR=83H`)
```assembly
DATA SEGMENT
    SEG_TBL DB 3FH, 06H, 5BH, 4FH, 66H, 6DH, 7DH, 07H, 7FH, 6FH
DATA ENDS

CODE SEGMENT
ASSUME CS:CODE, DS:DATA
START:
    MOV AX, DATA
    MOV DS, AX
    MOV AL, 80H         ; All 8255 ports as Output in Mode 0
    OUT 83H, AL
    LEA BX, SEG_TBL
AGAIN:
    MOV CX, 000AH       ; 10 digits (0..9)
    MOV DL, 00H
DISP_LOOP:
    MOV AL, DL
    XLAT                ; AL = SEG_TBL[AL]
    OUT 80H, AL         ; Send 7-segment pattern to Port A
    CALL DELAY_1SEC
    INC DL
    LOOP DISP_LOOP
    JMP AGAIN
CODE ENDS
END START
```

---

## 3. 8254 (8253) Programmable Interval Timer (PIT)

The **Intel 8253** and **8254** are 24-pin DIP (`+5V`) Programmable Interval Timer/Counters containing **three independent 16-bit down-counters (`Counter 0, Counter 1, Counter 2`)**, used to generate accurate time delays, baud-rate clocks, square waves, event counts, and real-time clock ticks.

### A. Comparison: Intel 8253 vs Intel 8254

| Feature | Intel 8253 | Intel 8254 |
| :--- | :--- | :--- |
| **Fabrication Technology** | NMOS | **HMOS** (lower power, higher speed) |
| **Max Clock Frequency** | `DC to 2.6 MHz` | **`DC to 8 MHz / 10 MHz (8254-2)`** |
| **Read-Back Command** | **Not supported** | **Supported** (can latch count + status of multiple counters) |
| **Status Read** | Not available | Available via Read-Back Command |
| **Read/Write Interleaving** | Reads & writes to same counter cannot be interleaved | Can interleave reads and writes of same counter |
| **Pin Compatibility** | 24-pin DIP | Pin-for-pin compatible with 8253 |

### B. Internal Architecture & Pin Diagram

![8254 Block Diagram (GeeksforGeeks)](./images/gfg_8254_block_diagram.png)

![8253 Block Diagram (GeeksforGeeks)](./images/gfg_8253_block_diagram.png)

![8254 24-Pin Diagram (GeeksforGeeks)](./images/gfg_8254_pin_diagram.jpg)

#### Pin & Addressing Summary
- **`D0–D7` (Pins 8–1):** 8-bit bidirectional tri-state data bus.
- **`CLK0, CLK1, CLK2`:** Clock inputs for each 16-bit down-counter (decrement occurs on **falling edge** of `CLK`).
- **`GATE0, GATE1, GATE2`:** Enable/trigger inputs controlling counting depending on mode.
- **`OUT0, OUT1, OUT2`:** Output waveforms/strobes generated by each counter.
- **`CS'`, `RD'`, `WR'`, `A1`, `A0`:** Read/Write & register selection:

| `CS'` | `A1` | `A0` | Register Selected |
| :---: | :---: | :---: | :--- |
| `0` | `0` | `0` | **Counter 0** (Read/Write count) |
| `0` | `0` | `1` | **Counter 1** (Read/Write count) |
| `0` | `1` | `0` | **Counter 2** (Read/Write count) |
| `0` | `1` | `1` | **Control Word Register** (Write Only) |
| `1` | `X` | `X` | Deselected |

### C. Control Word Register Format (`A1=1, A0=1`)

![8254 Control Word Format (GeeksforGeeks)](./images/gfg_8254_control_word.png)

*(Note: Bit `D4` in the standard 8254 datasheet is **`RW0`**, paired with `D5 = RW1`.)*

| Bits | Name | Values & Meaning |
| :--- | :--- | :--- |
| `D7–D6` | `SC1, SC0` (Select Counter) | `00` = Counter 0, `01` = Counter 1, `10` = Counter 2, `11` = **Read-Back Command** (8254 only) |
| `D5–D4` | `RW1, RW0` (Read/Write) | `00` = Counter Latch Command, `01` = R/W LSB only, `10` = R/W MSB only, `11` = **R/W LSB first, then MSB** |
| `D3–D1` | `M2, M1, M0` (Mode) | `000`=Mode 0, `001`=Mode 1, `X10`=Mode 2, `X11`=Mode 3, `100`=Mode 4, `101`=Mode 5 |
| `D0` | `BCD` | `0` = **16-bit Binary** (`0000H–FFFFH`, count `0` = $65536$), `1` = **4-digit BCD** (`0000–9999`, count `0` = $10000$) |

**Special 8254 Commands:**
- **Counter Latch Command (`RW1=0, RW0=0`):** Freezes the current count of the selected counter in an internal output latch so CPU can read a stable 16-bit value without stopping counting.
- **Read-Back Command (`SC1=1, SC0=1`, 8254 only):** Format `11 | COUNT' | STATUS' | CNT2 | CNT1 | CNT0 | 0`. Lets CPU latch the count and/or status byte (`OUT` state, Null Count flag, mode, BCD) of one or more counters simultaneously.

### D. Operating Modes (Modes 0 to 5)

![Intel 8254/8253 Operating Modes Timing Waveforms](./images/diag_8254_modes_waveforms.svg)

| Mode | Name | Trigger Source | `OUT` Behavior | Typical Application |
| :---: | :--- | :--- | :--- | :--- |
| **0** | **Interrupt on Terminal Count** | Software (loading count) | Goes **LOW** when control word written; goes **HIGH** when count reaches `0` (stays high). `GATE=1` enables, `GATE=0` pauses. | Event counter, hardware delay interrupt |
| **1** | **Hardware Retriggerable One-Shot** | Rising edge on **`GATE`** | Initially HIGH; goes **LOW** for $N$ clock periods on `GATE ↑`, then returns HIGH. Retriggerable during pulse. | Programmable monostable pulse generator |
| **2** | **Rate Generator ($\div N$)** | Software (auto-reloads $N$) | Stays **HIGH** for $N-1$ clocks and pulses **LOW for 1 `CLK`** periodically (period = $N \cdot T_{clk}$). | Real-time clock tick, periodic interrupt |
| **3** | **Square Wave Generator** | Software (auto-reloads $N$) | Generates continuous square wave: **Even $N$**: $\frac{N}{2}$ HIGH, $\frac{N}{2}$ LOW. **Odd $N$**: $\frac{N+1}{2}$ HIGH, $\frac{N-1}{2}$ LOW. | Baud rate generator, audio tone, clock divider |
| **4** | **Software Triggered Strobe** | Software (loading count) | Stays **HIGH** for $N$ clocks, then outputs a **single 1-CLK LOW pulse** (not periodic). | Watchdog / one-time strobe |
| **5** | **Hardware Triggered Strobe** | Rising edge on **`GATE`** | Initially HIGH; starts counting on `GATE ↑`, outputs a **single 1-CLK LOW pulse** after $N$ clocks (retriggerable). | Hardware-synchronized delayed strobe |

### E. Worked Example: Generate 1 kHz Square Wave from 2 MHz Clock (GFG Example)
- **Given:** $f_{\text{CLK}} = 2\text{ MHz}$, desired square wave $f_{\text{OUT}} = 1\text{ kHz}$ on **Counter 1** (Binary). Ports: `C0=80H, C1=81H, C2=82H, CR=83H`.
- **Count Value:** $N = \frac{f_{\text{CLK}}}{f_{\text{OUT}}} = \frac{2 \times 10^6}{10^3} = 2000 = 07\text{D0H}$.
- **Control Word:** `SC1 SC0 = 01` (Counter 1), `RW1 RW0 = 11` (LSB then MSB), `M2 M1 M0 = 011` (Mode 3 Square Wave), `BCD = 0` (Binary) $\implies \mathbf{0111\,0110_2 = 76\text{H}}$.

![8254 Control Word 76H Breakdown (GeeksforGeeks)](./images/gfg_8254_interfacing.png)

```assembly
; 8086 Program to configure 8254 Counter 1 for 1 kHz Square Wave
MOV AL, 76H         ; Control word: Counter 1, R/W LSB+MSB, Mode 3, Binary
OUT 83H, AL         ; Write to Control Word Register
MOV AL, 0D0H        ; Load Low Byte of 07D0H
OUT 81H, AL         ; Write to Counter 1
MOV AL, 07H         ; Load High Byte of 07D0H
OUT 81H, AL         ; Write to Counter 1 -> 1 kHz square wave starts on OUT1
HLT
```

---

## 4. 8259A Programmable Interrupt Controller (PIC)

The **8086** has only two hardware interrupt pins: **`NMI`** (non-maskable) and **`INTR`** (maskable). To handle multiple peripheral devices with priority, masking, and automatic interrupt vectors, Intel designed the **8259A Programmable Interrupt Controller (PIC)** (28-pin DIP, `+5V`).

### Key Features
- Handles **8 vectored priority interrupts (`IR0–IR7`)** on a single chip.
- **Cascading:** One Master + up to 8 Slaves (9 chips total) expands capacity to **64 interrupt levels**.
- Compatible with both **8085** (`CALL` 3-byte opcode) and **8086/8088** (1-byte interrupt vector type `00H–FFH`).
- Programmable for **edge-triggered** or **level-triggered** inputs, individual bit masking, and multiple priority schemes.
- Requires **no external clock**.

### A. Pin Diagram & Key Signals (28-Pin DIP)

![8259A PIC 28-Pin Diagram (GeeksforGeeks)](./images/gfg_8259_pin_diagram.png)

| Pin(s) | Signal | Direction | Function |
| :--- | :--- | :---: | :--- |
| `D0–D7` | Data Bus | Bi-dir | Transfers ICWs, OCWs, status, and interrupt vector type to CPU |
| `CS'`, `RD'`, `WR'`, `A0` | Bus Control | Input | `CS'=0` enables chip; `A0` selects command/register type |
| `INT` | Interrupt Out | Output | Connects to CPU's **`INTR`** pin |
| `INTA'` | Interrupt Ack | Input | Connects to CPU/8288 **`INTA'`** pin (receives 2 pulses in 8086) |
| `IR0–IR7` | Interrupt Requests | Input | 8 asynchronous hardware interrupt inputs (`IR0` = highest default priority) |
| `CAS0–CAS2` | Cascade Lines | Bi-dir | Outputs from Master to Slaves to broadcast active Slave ID (`0–7`) |
| `SP'/EN'` | Slave Program / Enable | I/O | Non-buffered: `1` = Master, `0` = Slave. Buffered: acts as transceiver `EN'` output |

### B. Internal Architecture / Block Diagram

![8259A Internal Block Diagram (GeeksforGeeks)](./images/gfg_8259_block_diagram.png)

1. **Interrupt Request Register (IRR, 8-bit):** Latches all pending incoming requests on `IR0–IR7`.
2. **Interrupt Mask Register (IMR, 8-bit):** Masks/disables individual `IR` lines (`1` = masked/disabled, `0` = enabled).
3. **In-Service Register (ISR, 8-bit):** Records which interrupt level(s) are **currently being serviced** by the CPU.
4. **Priority Resolver (PR):** Evaluates `IRR`, `IMR`, and `ISR`, selects the highest-priority unmasked pending request, and activates `INT` if it outranks `ISR`.
5. **Control Logic:** Coordinates `INT` output and `INTA'` handshake pulses with the 8086.
6. **Data Bus Buffer & R/W Logic:** Interfaces `D0–D7` with CPU.
7. **Cascade Buffer / Comparator:** Compares/drives `CAS0–CAS2` lines in multi-PIC systems.

![8259A Cascade Buffer Configuration (GeeksforGeeks)](./images/gfg_8259_cascade_buffer.png)

### C. 8086 Interrupt Acknowledge Sequence with 8259A
1. Peripheral pulls `IRi` HIGH $\rightarrow$ bit `i` set in `IRR`.
2. If unmasked (`IMR[i]=0`) and higher priority than active `ISR`, 8259A asserts **`INT` (`INTR = 1`)**.
3. If `IF = 1` in 8086 Flags, CPU finishes current instruction and sends **1st `INTA'` pulse**:
   - 8259A sets `ISR[i] = 1`, clears `IRR[i] = 0`, and freezes priority resolution. (If Slave, Master outputs Slave ID on `CAS0–CAS2`).
4. CPU sends **2nd `INTA'` pulse**:
   - 8259A places the **8-bit Interrupt Vector Type (`T7..T0`)** onto `D0–D7`.
   - In **AEOI** mode, `ISR[i]` is cleared at the end of this 2nd `INTA'`; otherwise cleared by an **EOI** command at the end of the ISR.
5. 8086 multiplies Type by `4` to fetch `CS:IP` from the **Interrupt Vector Table (`00000H–003FFH`)** and runs the ISR.

### D. Command Words: ICWs and OCWs

#### 1. Initialization Command Words (`ICW1–ICW4`) — Issued at Startup in Fixed Order
- **`ICW1` ($A_0 = 0, D_4 = 1$)** & **`ICW2` ($A_0 = 1$)** are **mandatory**.
- **`ICW3` ($A_0 = 1$)** is sent **only if `SNGL = 0`** (cascade mode).
- **`ICW4` ($A_0 = 1$)** is sent **only if `IC4 = 1`** (always `1` for 8086!).

![8259A Initialization Flowchart ICW1 to ICW4 (GeeksforGeeks)](./images/gfg_8259_icw1.png)

*(Note: In the GFG flowchart above, the lower decision "Yes" branch corresponds to **`IC4 = 1`**.)*

![8259A ICW1 and ICW2 Format (GeeksforGeeks)](./images/gfg_8259_icw2.png)

- **`ICW1` (`A0=0, D4=1`):** Sets `LTIM` (`1`=Level, `0`=Edge triggered), `SNGL` (`1`=Single, `0`=Cascade), `IC4` (`1`=ICW4 needed).
- **`ICW2` (`A0=1`):** Sets upper 5 bits (`T7–T3`) of the 8086 Interrupt Type (`D2–D0` auto-filled with `000`..`111` for `IR0`..`IR7`). Example: `ICW2 = 20H` maps `IR0..IR7` to Types `20H..27H` (`INT 20H`–`INT 27H`).

![8259A ICW3 Format (GeeksforGeeks)](./images/gfg_8259_icw3.png)

- **`ICW3` (`A0=1`):** In **Master**, bit `Si = 1` indicates `IRi` has a Slave 8259A attached. In **Slave**, lower 3 bits (`ID2–ID0`) specify which Master `IR` line (`0..7`) it is connected to.

![8259A ICW4 Format (GeeksforGeeks)](./images/gfg_8259_icw4.png)

- **`ICW4` (`A0=1`):** `µPM = 1` selects **8086/8088 mode** (`0` = 8085), `AEOI = 1` enables Automatic EOI, `BUF` + `M/S` select buffered master/slave mode, `SFNM = 1` enables Special Fully Nested Mode.

#### 2. Operation Command Words (`OCW1–OCW3`) — Issued Dynamically at Runtime (Any Order)

![8259A OCW1 Format (GeeksforGeeks)](./images/gfg_8259_ocw1.png)

- **`OCW1` (`A0=1`):** Directly reads/writes the **IMR** (`M7–M0`: `1` = mask/disable `IRi`, `0` = enable `IRi`).

![8259A OCW2 Format (GeeksforGeeks)](./images/gfg_8259_ocw2.jpg)

- **`OCW2` (`A0=0, D4=0, D3=0`):** Controls **EOI** and **Priority Rotation** via `R, SL, EOI` bits (`20H` = Non-Specific EOI, `60H + L` = Specific EOI for `IRL`, `A0H` = Rotate on Non-Specific EOI, `C0H + L` = Set Priority).

![8259A OCW3 Format (GeeksforGeeks)](./images/gfg_8259_ocw3.png)

- **`OCW3` (`A0=0, D4=0, D3=1`):** Controls **Special Mask Mode** (`ESMM, SMM`), **Poll Command** (`P=1`), and **Register Read** (`RR=1, RIS=0` reads `IRR`; `RR=1, RIS=1` reads `ISR`).

### E. Operating Modes of 8259A
1. **Fully Nested Mode (Default):** Fixed priority (`IR0` highest → `IR7` lowest). While an ISR bit is set, equal and lower priorities are blocked; higher-priority interrupts can preempt if `IF=1`.
2. **Special Fully Nested Mode (SFNM):** Used in Master PIC during cascading so a higher-priority interrupt from the *same* Slave PIC can still interrupt a lower-priority interrupt from that Slave.
3. **Rotating Priority Modes:**
   - *Automatic Rotation:* After servicing `IRi`, `IRi` automatically drops to lowest priority (equal-priority round-robin).
   - *Specific Rotation:* Programmer explicitly sets which `IR` level has the lowest priority via `OCW2`.
4. **Special Mask Mode (SMM):** Masks only the currently executing `ISR` level while allowing *all* other unmasked levels (even lower-priority ones) to interrupt.
5. **Poll Mode:** `INT` pin is unused; CPU polls 8259A using `OCW3` (`P=1`) and reads the status byte (bit 7 = interrupt pending, bits 2–0 = highest priority `IR` number).
6. **EOI Modes:** *Non-Specific EOI* clears highest `ISR` bit; *Specific EOI* clears specified `ISR` bit; *Automatic EOI (AEOI)* clears `ISR` automatically at trailing edge of 2nd `INTA'`.

---

## 5. Direct Memory Access (DMA) and 8237 DMA Controller

### A. Concept & Need for DMA
In **Programmed I/O** or **Interrupt-Driven I/O**, every byte transferred between a fast peripheral (disk, network card, ADC) and memory must pass through the CPU (`I/O → CPU Register → Memory`), wasting hundreds of clock cycles per byte. **Direct Memory Access (DMA)** bypasses the CPU so an external **DMA Controller (DMAC)** takes temporary ownership of the system address, data, and control buses and transfers blocks directly between **I/O and Memory** (or **Memory-to-Memory**).

![DMA Controller Concept Diagram (GeeksforGeeks)](./images/gfg_dma_concept.png)

### B. Standard DMA Handshake Sequence (`HOLD / HLDA`, `DREQ / DACK`)

![8257/8237 DMA Controller System Bus Interface (GeeksforGeeks)](./images/gfg_dma_8257_8237_arch.png)

1. **Request (`DREQ`):** Peripheral asserts `DREQ` (DMA Request) to the DMAC when ready to transfer data.
2. **Bus Hold (`HOLD` / `HRQ`):** DMAC asserts `HOLD` (8086 Min mode `HOLD` pin) to request control of the system buses from the CPU.
3. **Bus Grant (`HLDA`):** CPU finishes its current bus cycle, places its address/data/control lines in **high-impedance (tri-state)**, and returns `HLDA = 1`.
4. **Acknowledge (`DACK`):** DMAC asserts `DACK` to the peripheral to select it (replacing chip-select for the DMA cycle).
5. **Direct Transfer:** DMAC puts the target memory address on the address bus and simultaneously asserts `IOR'` + `MEMW'` (for Peripheral-to-Memory) or `MEMR'` + `IOW'` (for Memory-to-Peripheral).
6. **Completion (`EOP'` / Terminal Count):** Once the Word Count reaches zero (or `-1` in 8237), DMAC drops `HOLD`, CPU drops `HLDA` and resumes normal execution.

### C. DMA Transfer Modes & CPU Blocking Formula

| Transfer Mode | How It Works | Throughput vs CPU Impact | CPU Blocked % |
| :--- | :--- | :--- | :---: |
| **Burst (Block) Mode** | DMAC holds bus continuously until the **entire block** ($N$ bytes) is transferred. | Highest DMA speed; CPU completely paused during block | **$100\%$** (during burst) |
| **Single (Cycle Stealing) Mode** | DMAC transfers **1 byte/word per `HOLD/HLDA`** cycle, then returns bus to CPU between bytes. | Moderate speed; interleaves with CPU instructions | **$\frac{T_y}{T_x} \times 100\%$** |
| **Demand Mode (8237)** | DMAC transfers continuously as long as `DREQ` stays active; pauses when peripheral isn't ready. | Matches bursty peripheral speed without wasting cycles | Variable |
| **Transparent (Hidden/Interleaving)** | DMAC transfers only during idle CPU bus cycles (when CPU uses internal registers/cache). | Slowest DMA; **zero CPU slowdown** | **$0\%$** |
| **Cascade Mode** | Connects multiple DMACs (Slave DMAC `HRQ/HLDA` wired to Master `DREQ/DACK`). | Expands number of DMA channels | Depends on active channel |

*(Formula check: If an I/O device takes $T_x = 8\,\mu\text{s}$ to prepare a word and DMA takes $T_y = 2\,\mu\text{s}$ to transfer it in Cycle Stealing mode, CPU blocked time $= \frac{2}{8}\times 100\% = 25\%$.)*

![DMA Single Mode vs Cascade Mode (GeeksforGeeks)](./images/gfg_dma_single_mode.png)

![DMA Cascade Mode Architecture (GeeksforGeeks)](./images/gfg_dma_cascade_mode.png)

---

### D. Intel 8237 (8237A) High-Performance DMA Controller

The **Intel 8237A** is a 40-pin DIP (`+5V`) 4-channel programmable DMA controller widely used in IBM PC/XT/AT (`8086/8088`) architectures (an enhanced successor to the 8257).

#### 8257 vs 8237A Quick Comparison
| Feature | Intel 8257 | Intel 8237A |
| :--- | :--- | :--- |
| **Memory-to-Memory Transfer** | Not supported | **Supported** (Channel 0 → Channel 1 via Temporary Reg) |
| **Auto-Initialization** | Only Channel 2 | **All 4 channels** support auto-init |
| **Address Capability** | 14-bit count (16 KB/ch) | **16-bit count (`64 KB` per channel)** |
| **Cascade Mode** | Not built-in | **Built-in Cascade Mode** |
| **Max Clock** | `3 MHz` | **`5 MHz` (8237A-5)** |

#### 8237A Internal Architecture

![Intel 8237A Functional Block Diagram](./images/diag_8237_block_diagram.svg)

![Generic DMA Controller Register & Control Block Diagram (GeeksforGeeks)](./images/gfg_dma_working.png)

#### Key Signals of 8237A (40-Pin DIP)
- **`DREQ0–DREQ3` & `DACK0–DACK3`:** Peripheral DMA request inputs & active-low/high programmable acknowledge outputs.
- **`HRQ` & `HLDA`:** Hold Request to 8086 `HOLD` & Hold Acknowledge from 8086 `HLDA`.
- **`A0–A3` & `A4–A7`:** Lower 4 address lines (bidirectional: input when CPU programs 8237 registers, output during DMA); `A4–A7` are output-only during DMA.
- **`DB0–DB7` & `ADSTB`:** During DMA state `S1`, 8237 outputs upper address byte **`A8–A15`** onto `DB0–DB7` and pulses **`ADSTB`** (Address Strobe) to latch `A8–A15` into an external `74LS373` latch (`A16–A19` provided by an external DMA Page Register in 8086 systems).
- **`AEN` (Address Enable):** Disables CPU address buffers and enables the `74LS373` DMA address latch during DMA cycles.
- **`IOR'`, `IOW'`, `MEMR'`, `MEMW'`:** Bidirectional control lines (inputs from CPU during programming; outputs driven by 8237 during DMA transfer).
- **`EOP'` (End of Process):** Bidirectional active-low signal pulsed out at Terminal Count (`TC`), or pulled low externally to abort a transfer early.

#### Internal Registers of 8237A

| Register | Per-Channel / Global | Width | Function |
| :--- | :---: | :---: | :--- |
| **Current Address Register (CAR)** | 4 (one/ch) | 16-bit | Holds current memory address; auto-increments or decrements after each byte |
| **Current Word Count Register (CWCR)** | 4 (one/ch) | 16-bit | Holds `(bytes remaining - 1)`; rolls over from `0000H` to `FFFFH` at Terminal Count |
| **Base Address & Base Word Count** | 4 each | 16-bit | Reloaded automatically into CAR/CWCR when **Auto-Initialization** is enabled |
| **Command Register** | 1 (global) | 8-bit | Enables controller, memory-to-memory mode, fixed vs rotating priority, compressed timing, `DREQ/DACK` polarity |
| **Mode Register** | 4 (one/ch) | 6-bit | Selects channel (`0–3`), transfer type (**Verify / Write / Read**), Auto-Init, Addr Inc/Dec, and Mode (**Demand / Single / Block / Cascade**) |
| **Request Register** | 1 (global) | 4-bit | Allows **software-initiated** DMA requests (essential for Mem-to-Mem) |
| **Mask Register** | 1 (global) | 4-bit | Masks/unmasks individual channels (`0–3`); automatically sets mask on Terminal Count if Auto-Init is off |
| **Status Register** | 1 (global) | 8-bit | Lower 4 bits = `TC0–TC3` (Terminal Count reached); Upper 4 bits = active `DREQ0–DREQ3` |
| **Temporary Address / Word / Data Reg** | Internal | 16/8-bit | Holds byte during **Memory-to-Memory** transfer (Ch0 reads into Temp Reg → Ch1 writes to dest) |

#### Steps to Program the 8237A from 8086
1. Write to **Master Clear** port (`0DH`) or **Command Register** (`08H`) to disable/configure 8237A.
2. Clear the internal **Byte Pointer Flip-Flop** (`0CH`) so subsequent 16-bit writes load LSB then MSB cleanly.
3. Write 16-bit **Starting Memory Address** (`LSB` then `MSB`) to the channel's Address port.
4. Write 16-bit **`(Count - 1)`** (`LSB` then `MSB`) to the channel's Word Count port.
5. Write the **Mode Register** (`0BH`) for the channel (e.g., Single Mode, Write to memory, Auto-increment).
6. Clear the channel's mask bit in the **Mask Register** (`0AH`) and enable the controller—8237A is now armed and ready for `DREQ`!
