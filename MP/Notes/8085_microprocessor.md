# Intel 8085 Microprocessor — Detailed Notes

Related code: [8085 Assembly Programs](../Programs/8085_assembly_examples.asm) | [MP Toolkit & 8085 Simulator](../Practical/README.md) | [8086 Notes](./8086_microprocessor.md)

---

## 1. Introduction & Key Specifications

The **Intel 8085** ("8085A") is an **8-bit NMOS microprocessor** introduced in 1976. It is an enhanced, single-supply version of the 8080 microprocessor ("5" denotes +5V single power supply).

| Parameter | Specification |
| :--- | :--- |
| **Word Size / Architecture** | 8-bit data width (Accumulator-based) |
| **Address Bus** | 16-bit unidirectional (`A0–A15`) |
| **Memory Capacity** | $2^{16} = 65,536\text{ bytes} = 64\text{ KB}$ (`0000H` to `FFFFH`) |
| **Data Bus** | 8-bit bidirectional (`D0–D7`, multiplexed with `AD0–AD7`) |
| **Package** | 40-pin Dual In-line Package (DIP) |
| **Power Supply** | Single `+5V` DC (`VCC`), `GND` (`VSS`) |
| **Clock Frequency** | ~3 MHz operating frequency (6 MHz crystal; internal clock = crystal / 2) |
| **Instruction Set** | 74 basic instructions, 246 opcodes (1-, 2-, and 3-byte instructions) |
| **Interrupts** | 5 hardware interrupts (`TRAP`, `RST 7.5`, `RST 6.5`, `RST 5.5`, `INTR`) + 8 software (`RST 0–7`) |
| **Serial I/O** | Built-in 1-bit serial lines (`SID` and `SOD`) |

---

## 2. Internal Architecture of 8085

The 8085 internal architecture is built around an **8-bit internal data bus** connecting all functional blocks:

```mermaid
flowchart TB
    INT["Interrupt Control: TRAP, RST 7.5, 6.5, 5.5, INTR, INTA"]
    SER["Serial I/O Control: SID, SOD"]
    BUS["8-Bit Internal Data Bus"]

    INT <--> BUS
    SER <--> BUS

    subgraph ALU_BLK["Arithmetic & Logic Unit"]
        ACC["Accumulator (A) - 8 bit"]
        TEMP["Temp Register - 8 bit"]
        ALU["ALU - 8 bit"]
        FLAG["Flag Register (S, Z, AC, P, CY)"]
        ACC --> ALU
        TEMP --> ALU
        ALU --> ACC
        ALU --> FLAG
    end

    subgraph DEC_BLK["Instruction & Timing"]
        IR["Instruction Register (8 bit)"]
        DEC["Instruction Decoder & Machine Cycle Encoding"]
        TC["Timing & Control Unit (CLK, RD, WR, ALE, IO/M, S0, S1, READY, HOLD, HLDA, RESET)"]
        IR --> DEC --> TC
    end

    subgraph REG_BLK["Register Array"]
        WZ["W (8 bit) | Z (8 bit) Temp"]
        BC["B (8 bit) | C (8 bit)"]
        DE["D (8 bit) | E (8 bit)"]
        HL["H (8 bit) | L (8 bit)"]
        SP["Stack Pointer SP (16 bit)"]
        PC["Program Counter PC (16 bit)"]
        INCDEC["Inc / Dec Address Latch"]
    end

    BUS <--> ACC
    BUS <--> TEMP
    BUS <--> FLAG
    BUS --> IR
    BUS <--> REG_BLK

    REG_BLK --> ABUF["Address Buffer (A8-A15)"]
    REG_BLK <--> ADBUF["Address/Data Buffer (AD0-AD7)"]
```

### Functional Units Explained

1. **Accumulator (`A`):**
   - 8-bit register directly connected to the ALU.
   - Holds one of the operands for most arithmetic/logical operations and stores the final result.
   - Also used for I/O transfers (`IN`, `OUT`).

2. **Temporary Register (`TEMP`):**
   - 8-bit internal register (not accessible to the programmer).
   - Holds the second operand temporarily during ALU operations.

3. **Arithmetic and Logic Unit (ALU):**
   - Performs 8-bit arithmetic (`+`, `-`, increment, decrement, BCD adjust) and logical (`AND`, `OR`, `XOR`, complement, compare, rotate) operations.
   - Sets or resets flip-flops in the Flag Register based on the result.

4. **General Purpose & Temporary Registers:**
   - **Six 8-bit user registers:** `B`, `C`, `D`, `E`, `H`, `L`.
   - **Three 16-bit register pairs:** `BC`, `DE`, `HL` (where `B/D/H` hold the high byte and `C/E/L` hold the low byte).
   - `HL` acts as the default **memory pointer (`M`)** for indirect memory access (e.g., `MOV A, M`).
   - **`W` and `Z` registers:** Two 8-bit internal temporary registers used by the CPU during `CALL`, `JMP`, `XCHG`, etc. (not user-accessible).

5. **Special-Purpose 16-bit Registers:**
   - **Program Counter (`PC`):** Holds the 16-bit memory address of the **next instruction byte** to be fetched. Automatically increments after each byte fetch.
   - **Stack Pointer (`SP`):** Holds the 16-bit address of the top of the stack in RAM.
     - Stack grows **downward** (towards lower addresses): `PUSH` decrements `SP` by 2; `POP` increments `SP` by 2.

6. **Instruction Register (`IR`) & Decoder:**
   - The fetched 8-bit opcode enters `IR`, is decoded by the **Instruction Decoder**, and drives the Timing & Control unit.

7. **Timing and Control Unit:**
   - Generates internal and external synchronization signals (`CLK OUT`, `RD'`, `WR'`, `ALE`, `S0`, `S1`, `IO/M'`) and handles wait/DMA/reset lines (`READY`, `HOLD`, `HLDA`, `RESET IN`, `RESET OUT`).

8. **Interrupt Control & Serial I/O Control:**
   - Interrupt Control manages hardware interrupts and branches the CPU to the corresponding Interrupt Service Routine (ISR).
   - Serial I/O Control handles 1-bit serial input (`SID`) and output (`SOD`) via `RIM` and `SIM`.

---

## 3. Flag Register (8-Bit Status Register)

The 8085 has an 8-bit Flag Register with **5 active flags** and 3 undefined/unused bits (`X`):

```text
Bit Position :   D7     D6     D5     D4     D3     D2     D1     D0
               +-----+------+------+------+------+------+------+------+
Flag Name    : |  S  |  Z   |  X   |  AC  |  X   |  P   |  X   |  CY  |
               +-----+------+------+------+------+------+------+------+
```

*Note: Accumulator (`A`) + Flag Register (`F`) together form the 16-bit **PSW (Program Status Word)** used by `PUSH PSW` / `POP PSW`.*

| Flag | Bit | Name | Condition to Set (`1`) | Condition to Reset (`0`) |
| :--- | :---: | :--- | :--- | :--- |
| **`S`** | `D7` | **Sign** | MSB (`D7`) of result is `1` (negative in 2's complement) | MSB (`D7`) of result is `0` |
| **`Z`** | `D6` | **Zero** | Result is `00H` | Result is non-zero |
| **`AC`** | `D4` | **Auxiliary Carry** | Carry generated from bit `D3` to bit `D4` (used by `DAA` for BCD) | No carry from `D3` to `D4` |
| **`P`** | `D2` | **Parity** | Result has an **even** number of `1`s | Result has an **odd** number of `1`s |
| **`CY`** | `D0` | **Carry** | Carry/borrow out of MSB (`D7`) | No carry/borrow out of `D7` |

### Worked Flag Example
Compute `9BH + 75H`:
```text
  9BH = 1001 1011
+ 75H = 0111 0101
-----------------
1 10H = 0001 0000  (with carry out = 1)
```
- Result in `A` = `10H` (`0001 0000`)
- `CY = 1` (carry out of bit 7)
- `AC = 1` (carry from bit 3 to bit 4: `1011 + 0101 = 1 0000`)
- `Z = 0` (result is `10H != 00H`)
- `S = 0` (bit 7 of `10H` is `0`)
- `P = 0` (`0001 0000` has only one `1` -> odd parity)

---

## 4. Bus Organization & Address/Data Demultiplexing

The 8085 uses three system buses:
1. **Address Bus (`A0–A15`):** 16-bit unidirectional; carries memory or I/O addresses from the CPU.
   - Upper byte `A8–A15` has dedicated pins (21–28).
   - Lower byte `A0–A7` is **time-multiplexed** with data `D0–D7` on pins `AD0–AD7` (12–19) to fit in a 40-pin package.
2. **Data Bus (`D0–D7`):** 8-bit bidirectional; carries opcodes and data bytes.
3. **Control Bus:** Carries `ALE`, `RD'`, `WR'`, `IO/M'`, `S0`, `S1`.

### Why & How `AD0–AD7` is Demultiplexed
During the first clock period (`T1`) of any machine cycle, `AD0–AD7` carries the lower address `A0–A7` and **`ALE` (Address Latch Enable)** goes **HIGH**. An external 8-bit latch (such as **74LS373**) captures `A0–A7` when `ALE` falls LOW, keeping `A0–A7` stable while `AD0–AD7` switches to carry `D0–D7` in `T2–T3`.

```text
8085                   74LS373 Latch
AD0–AD7 ──┬──────────► D0–D7   Q0–Q7 ──► A0–A7 (Lower Address Bus)
          │               ▲
ALE ──────┼───────────────┘ (G / Latch Enable)
          │
          └────────────────────────────► D0–D7 (Bidirectional Data Bus)
```

---

## 5. Complete 40-Pin DIP Diagram & Pin Descriptions

```text
                    +-------\_/-------+
            X1   1  |                 | 40  VCC (+5V)
            X2   2  |                 | 39  HOLD
     RESET OUT   3  |                 | 38  HLDA
           SOD   4  |                 | 37  CLK (OUT)
           SID   5  |                 | 36  RESET IN'
          TRAP   6  |                 | 35  READY
       RST 7.5   7  |                 | 34  IO/M'
       RST 6.5   8  |                 | 33  S1
       RST 5.5   9  |      8085       | 32  RD'
          INTR  10  |    (40-Pin)     | 31  WR'
         INTA'  11  |                 | 30  ALE
           AD0  12  |                 | 29  S0
           AD1  13  |                 | 28  A15
           AD2  14  |                 | 27  A14
           AD3  15  |                 | 26  A13
           AD4  16  |                 | 25  A12
           AD5  17  |                 | 24  A11
           AD6  18  |                 | 23  A10
           AD7  19  |                 | 22  A9
     VSS (GND)  20  |                 | 21  A8
                    +-----------------+
```
*(Note: `'` denotes active-low signal, e.g., `RD'`, `WR'`, `INTA'`, `RESET IN'`, `IO/M'` where M is active-low.)*

### Pin Groups Summary

| Group | Pins | Direction | Function |
| :--- | :--- | :--- | :--- |
| **Power & Clock** | `VCC` (40), `VSS` (20), `X1, X2` (1, 2), `CLK OUT` (37) | Power / In / Out | +5V supply, GND, crystal oscillator inputs (`f_clk = f_xtal / 2`), system clock out |
| **Upper Address Bus** | `A8–A15` (21–28) | Output | Carries upper 8 bits of 16-bit address |
| **Multiplexed Addr/Data** | `AD0–AD7` (12–19) | Bidirectional | `A0–A7` in `T1`, `D0–D7` in `T2–T3` |
| **Control & Status** | `ALE` (30), `RD'` (32), `WR'` (31), `IO/M'` (34), `S1` (33), `S0` (29) | Output | Demultiplexing, read/write strobes, Memory vs I/O, machine cycle status |
| **Interrupts** | `TRAP` (6), `RST 7.5` (7), `RST 6.5` (8), `RST 5.5` (9), `INTR` (10), `INTA'` (11) | In / Out (`INTA'`) | Hardware interrupt requests and acknowledge |
| **DMA & Wait** | `HOLD` (39), `HLDA` (38), `READY` (35) | In / Out / In | Bus handover for DMA (`HOLD/HLDA`); wait states for slow memory (`READY=0`) |
| **Reset** | `RESET IN'` (36), `RESET OUT` (3) | In / Out | Active-low CPU reset (sets `PC = 0000H`, clears IE/HLDA) and peripheral reset |
| **Serial I/O** | `SID` (5), `SOD` (4) | In / Out | 1-bit serial data input (`RIM`) and output (`SIM`) |

---

## 6. Addressing Modes in 8085

Addressing mode specifies how an instruction identifies its operand(s):

1. **Immediate Addressing Mode:**
   - The 8-bit or 16-bit operand is part of the instruction itself.
   - *Examples:* `MVI A, 45H` (2 bytes), `ADI 05H` (2 bytes), `LXI H, 2050H` (3 bytes).
2. **Register Addressing Mode:**
   - Operands reside in general-purpose registers (`A, B, C, D, E, H, L`).
   - *Examples:* `MOV A, B`, `ADD C`, `SUB D` (1 byte each).
3. **Direct Addressing Mode:**
   - The 16-bit memory address (or 8-bit I/O port) of the operand is explicitly given in the instruction.
   - *Examples:* `LDA 2500H` (3 bytes), `STA 3000H` (3 bytes), `IN 01H` (2 bytes).
4. **Register Indirect Addressing Mode:**
   - A register pair (`HL`, `BC`, or `DE`) holds the 16-bit memory address of the operand.
   - *Examples:* `MOV A, M` (uses `HL`), `ADD M`, `LDAX B` (uses `BC`), `STAX D` (uses `DE`).
5. **Implied (Implicit) Addressing Mode:**
   - The operand is fixed/implied by the opcode itself (usually Accumulator `A`).
   - *Examples:* `CMA`, `RAL`, `RAR`, `RLC`, `RRC`, `STC`, `CMC`, `DAA`, `HLT`, `NOP`.

---

## 7. Instruction Set Classification

### A. By Byte Length
- **1-Byte Instructions:** Opcode + operand encoded in 1 byte (`MOV A, B`, `ADD M`, `INR C`, `CMA`, `RET`, `HLT`).
- **2-Byte Instructions:** Byte 1 = Opcode, Byte 2 = 8-bit data or port (`MVI B, 20H`, `ADI 10H`, `CPI 05H`, `OUT 80H`).
- **3-Byte Instructions:** Byte 1 = Opcode, Byte 2 = Low address/data byte, Byte 3 = High address/data byte (little-endian: e.g., `LXI H, 2050H` -> opcode, `50H`, `20H`; `LDA 3000H`, `JMP 2080H`, `CALL 4000H`).

### B. By Functional Category

| Category | Purpose | Key Instructions |
| :--- | :--- | :--- |
| **Data Transfer** | Copy data without changing source (no flags affected) | `MOV`, `MVI`, `LDA`, `STA`, `LXI`, `LDAX`, `STAX`, `LHLD`, `SHLD`, `XCHG`, `IN`, `OUT` |
| **Arithmetic** | 8-bit/16-bit math (updates flags; `INX/DCX` do not) | `ADD`, `ADC`, `ADI`, `ACI`, `SUB`, `SBB`, `SUI`, `INR`, `DCR`, `INX`, `DCX`, `DAD`, `DAA` |
| **Logical** | Bitwise logic, compare, rotate | `ANA`, `ANI`, `ORA`, `ORI`, `XRA`, `XRI`, `CMP`, `CPI`, `CMA`, `CMC`, `STC`, `RLC`, `RRC`, `RAL`, `RAR` |
| **Branching** | Change sequential `PC` flow | `JMP`, `JZ/JNZ`, `JC/JNC`, `JP/JM`, `JPE/JPO`, `CALL`, `CC/CNC/CZ/CNZ`, `RET`, `RC/RNC/RZ/RNZ`, `PCHL`, `RST 0–7` |
| **Stack & Machine Control** | Stack access, interrupts, halt | `PUSH`, `POP`, `XTHL`, `SPHL`, `EI`, `DI`, `SIM`, `RIM`, `NOP`, `HLT` |

---

## 8. Interrupt Structure

When an interrupt occurs, the 8085 finishes the current instruction, pushes `PC` onto the stack (except `INTR` if external `RST` is used, which also pushes `PC`), clears the Interrupt Enable flip-flop (`IE = 0`), and branches to the vector address.

### Hardware Interrupts (Vectored & Non-Vectored)

| Interrupt | Pin | Priority | Maskable? | Trigger Type | Vector Address |
| :--- | :---: | :---: | :---: | :--- | :--- |
| **`TRAP`** | 6 | 1 (Highest) | **No** (Non-maskable) | Rising edge + High level | `0024H` |
| **`RST 7.5`** | 7 | 2 | Yes (`SIM` + `EI`) | Rising edge (latched internally) | `003CH` |
| **`RST 6.5`** | 8 | 3 | Yes (`SIM` + `EI`) | High level | `0034H` |
| **`RST 5.5`** | 9 | 4 | Yes (`SIM` + `EI`) | High level | `002CH` |
| **`INTR`** | 10 | 5 (Lowest) | Yes (`EI`) | High level (non-vectored) | External (`RST n` / `CALL` via `INTA'`) |

- **Software Interrupts:** `RST 0` to `RST 7` (1-byte `CALL` instructions). Vector address $= n \times 8$:
  `RST 0` -> `0000H`, `RST 1` -> `0008H`, ..., `RST 7` -> `0038H`.

### `SIM` and `RIM` Bit Formats (Accumulator `A`)

```text
SIM (Set Interrupt Mask) — Accumulator Bits:
  D7    D6    D5    D4      D3     D2     D1     D0
+-----+-----+-----+-------+------+------+------+------+
| SOD | SDE |  X  | R7.5  | MSE  | M7.5 | M6.5 | M5.5 |
+-----+-----+-----+-------+------+------+------+------+
  SDE=1 enables SOD output          MSE=1 enables mask bits (1=masked, 0=unmasked)
  R7.5=1 resets RST 7.5 flip-flop

RIM (Read Interrupt Mask) — Accumulator Bits:
  D7    D6    D5    D4      D3     D2     D1     D0
+-----+-----+-----+-------+------+------+------+------+
| SID | I7.5| I6.5| I5.5  |  IE  | M7.5 | M6.5 | M5.5 |
+-----+-----+-----+-------+------+------+------+------+
  I7.5/6.5/5.5 = pending interrupts  IE = Interrupt Enable status
```

---

## 9. Machine Cycles, T-States & Timing Diagrams

- **T-State:** One period of the internal clock (from falling edge of one clock pulse to the falling edge of the next).
- **Machine Cycle:** Time required to complete one memory or I/O access (e.g., Opcode Fetch, Memory Read).
- **Instruction Cycle:** Total time to fetch, decode, and execute one complete instruction (1 to 5 machine cycles).

### Machine Cycle Status Encoding

| `IO/M'` | `S1` | `S0` | Machine Cycle | Typical T-States |
| :---: | :---: | :---: | :--- | :---: |
| `0` | `1` | `1` | **Opcode Fetch (OF)** | `4T` (or `6T` for `CALL`, `PUSH`, `INX`, etc.) |
| `0` | `1` | `0` | **Memory Read (MR)** | `3T` |
| `0` | `0` | `1` | **Memory Write (MW)** | `3T` |
| `1` | `1` | `0` | **I/O Read (IOR)** | `3T` |
| `1` | `0` | `1` | **I/O Write (IOW)** | `3T` |
| `1` | `1` | `1` | **Interrupt Acknowledge (INTA)** | `6T` / `3T` |
| `Z` | `0` | `0` | **Halt** | — |

### Timing Diagram 1: Opcode Fetch (`4T`) — e.g., `MOV B, C` (1-Byte, 1 Machine Cycle)

```text
          |<---- T1 ---->|<---- T2 ---->|<---- T3 ---->|<---- T4 ---->|
CLK    ___/¯¯¯\___/¯¯¯\___/¯¯¯\___/¯¯¯\___/¯¯¯\___/¯¯¯\___/¯¯¯\___/¯¯¯\_

A8-A15 ===<  Upper Addr (PC_H) held valid T1-T3         >< Unspecified >

AD0-AD7 ==< Lower PC_L  >==< Opcode (Memory -> CPU) >====< Unspecified >

ALE    ___/¯¯¯¯¯¯¯\____________________________________________________

IO/M'  ________________________________________________________________ (0 = Memory)
S1=1,S0=1 ¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯

RD'    ¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯\___________________________/¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯
                          |<-- Memory places opcode->|  (T4 = Internal Decode)
```

### Timing Diagram 2: `MVI A, 32H` (2-Byte Instruction = `OF (4T) + MR (3T) = 7T`)

Suppose `MVI A, 32H` (`3EH`, `32H`) is stored at `2000H–2001H`:
1. **Machine Cycle 1 — Opcode Fetch (`4T`):**
   - `T1`: `PC = 2000H` placed on `A8–A15` (`20H`) and `AD0–AD7` (`00H`); `ALE = 1` latches `00H`; `IO/M'=0, S1=1, S0=1`.
   - `T2–T3`: `RD' = 0`; memory outputs `3EH` onto `AD0–AD7` into `IR`. `PC` increments to `2001H`.
   - `T4`: CPU decodes `3EH` and knows a 2nd byte is needed.
2. **Machine Cycle 2 — Memory Read (`3T`):**
   - `T1`: `PC = 2001H` placed on `A8–A15` (`20H`) and `AD0–AD7` (`01H`); `ALE = 1`; `IO/M'=0, S1=1, S0=0`.
   - `T2–T3`: `RD' = 0`; memory outputs `32H` onto `AD0–AD7`, which is stored into `A`. `PC` increments to `2002H`.

```text
          |<--- M1: Opcode Fetch (4T) --->|<-- M2: Memory Read (3T) -->|
          |  T1  |  T2  |  T3  |    T4    |  T1  |    T2    |    T3    |
A8-A15    [  20H (T1-T3)       ][  Unsp.  ][  20H (T1-T3)             ]
AD0-AD7   [ 00H ][   3EH (Op)  ][  Unsp.  ][ 01H ][   32H (Data)      ]
ALE       __/¯¯\___________________________/¯¯\________________________
IO/M'     _____________________________________________________________ (0)
S1, S0    S1=1, S0=1                       S1=1, S0=0
RD'       ¯¯¯¯¯¯\_____________/¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯¯\________________/¯¯¯¯
```

- **Memory Write (`3T`):** Same as Memory Read (`IO/M'=0, S1=0, S0=1`), except `WR'` goes LOW in `T2–T3` while CPU drives data onto `AD0–AD7`.
- **I/O Read / Write (`3T`):** Identical to Memory Read / Write, except `IO/M' = 1` and the 8-bit port address is duplicated on both `A8–A15` and `A0–A7`.
