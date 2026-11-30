# Intel 8086 Microprocessor — Detailed Notes

Related code: [MP Toolkit & 8086 Utilities](../Practical/README.md) | [8085 Notes](./8085_microprocessor.md)

---

## 1. Introduction & Key Specifications

The **Intel 8086** (introduced in 1978) is a **16-bit HMOS microprocessor** and the foundation of the x86 architecture. Unlike the 8085, it uses **instruction pipelining** (via two independent units) and **segmented memory** to access 1 MB of physical memory using 16-bit registers.

| Parameter | Specification |
| :--- | :--- |
| **Word Size / ALU** | 16-bit (supports 8-bit and 16-bit operations) |
| **Data Bus** | 16-bit bidirectional (`D0–D15`, multiplexed with `AD0–AD15`) |
| **Address Bus** | 20-bit unidirectional (`A0–A19`, multiplexed) |
| **Memory Capacity** | $2^{20} = 1,048,576\text{ bytes} = 1\text{ MB}$ (`00000H` to `FFFFFH`) |
| **I/O Port Space** | $64\text{ KB}$ (`0000H` to `FFFFH`, 65,536 8-bit ports or 32,768 16-bit words) |
| **Package** | 40-pin DIP (`+5V` DC supply) |
| **Clock Speed** | 5 MHz (8086), 8 MHz (8086-2), 10 MHz (8086-1), 33% duty cycle |
| **Pipelining** | 2-stage Fetch/Execute overlap with a **6-byte FIFO instruction queue** |
| **Operating Modes** | Minimum Mode (single CPU) and Maximum Mode (multiprocessor / 8087 coprocessor) |

---

## 2. Internal Pipelined Architecture (BIU & EU)

The 8086 CPU is split into two asynchronous units that work in parallel:
1. **Bus Interface Unit (BIU):** Talks to memory and I/O, computes 20-bit physical addresses, and prefetches instructions.
2. **Execution Unit (EU):** Fetches opcodes from the BIU queue, decodes them, and executes them.

```mermaid
flowchart LR
    subgraph BIU["Bus Interface Unit (BIU)"]
        SEG["Segment Registers: CS, DS, SS, ES (16-bit)"]
        IP["Instruction Pointer: IP (16-bit)"]
        ADDER["20-bit Address Adder: (Seg << 4) + Offset"]
        BUSCTRL["Bus Control Logic (A0-A19, D0-D15)"]
        QUEUE["6-Byte Instruction Prefetch Queue (FIFO)"]

        SEG --> ADDER
        IP --> ADDER
        ADDER --> BUSCTRL
        BUSCTRL -- "Prefetch opcodes" --> QUEUE
    end

    subgraph EU["Execution Unit (EU)"]
        CTRL["Control Unit & Instruction Decoder"]
        ALU["16-bit ALU"]
        FLAGS["16-bit Flag Register (9 Active Flags)"]
        GPR["General Registers: AX, BX, CX, DX"]
        PTR["Pointers & Index: SP, BP, SI, DI"]

        QUEUE -- "Opcode bytes" --> CTRL
        CTRL --> ALU
        ALU <--> GPR
        ALU <--> PTR
        ALU --> FLAGS
    end
```

### Detailed Roles of BIU and EU

- **Bus Interface Unit (BIU):**
  - Generates the **20-bit physical address** using `CS, DS, SS, ES` and a 16-bit offset.
  - Fetches instruction bytes ahead of time and places them in the **6-byte instruction queue** whenever the external bus is idle.
  - Performs all memory and I/O read/write bus cycles on behalf of the EU.
  - *Branch Penalty:* When a `JMP`, `CALL`, or `RET` occurs, the BIU **flushes (clears)** the 6-byte queue and refills it from the new target address.

- **Execution Unit (EU):**
  - Reads the next opcode byte from the front of the BIU queue (zero external bus wait if queued).
  - Decodes instructions and executes arithmetic, logic, and data movement using the 16-bit ALU and internal registers.
  - Sends effective offsets to the BIU when a memory operand needs to be read or written.

---

## 3. Register Organization (14 Registers, All 16-Bit)

```text
+---------------------------------------------------------------+
|                GENERAL PURPOSE REGISTERS (EU)                 |
|  AX  [   AH (8)   |   AL (8)   ]   Accumulator                |
|  BX  [   BH (8)   |   BL (8)   ]   Base                       |
|  CX  [   CH (8)   |   CL (8)   ]   Count                      |
|  DX  [   DH (8)   |   DL (8)   ]   Data                       |
+---------------------------------------------------------------+
|                POINTER & INDEX REGISTERS (EU)                 |
|  SP  [         16-bit          ]   Stack Pointer              |
|  BP  [         16-bit          ]   Base Pointer               |
|  SI  [         16-bit          ]   Source Index               |
|  DI  [         16-bit          ]   Destination Index          |
+---------------------------------------------------------------+
|                  SEGMENT REGISTERS (BIU)                      |
|  CS  [         16-bit          ]   Code Segment               |
|  DS  [         16-bit          ]   Data Segment               |
|  SS  [         16-bit          ]   Stack Segment              |
|  ES  [         16-bit          ]   Extra Segment              |
+---------------------------------------------------------------+
|  IP  [         16-bit          ]   Instruction Pointer (BIU)  |
|  FL  [         16-bit          ]   Flag / Status Register(EU) |
+---------------------------------------------------------------+
```

### Register Breakdown

1. **General-Purpose Registers (`AX, BX, CX, DX`):** Each can be used as one 16-bit register or two independent 8-bit halves (`H` high, `L` low):
   - **`AX` (Accumulator):** Word/byte arithmetic, `MUL`, `DIV`, I/O (`IN`/`OUT`), string operations.
   - **`BX` (Base):** Holds base memory offset for indirect/based addressing (`[BX]`); lookup table `XLAT`.
   - **`CX` (Count):** Automatic counter for `LOOP`, `REP`, and variable shift/rotate counts (`CL`).
   - **`DX` (Data):** Holds upper 16 bits in 16-bit `MUL`/`DIV` (`DX:AX`) and 16-bit I/O port address (`IN AL, DX`).

2. **Pointer and Index Registers (`SP, BP, SI, DI`):**
   - **`SP` (Stack Pointer):** Offset of top of stack inside `SS`.
   - **`BP` (Base Pointer):** Offset for accessing parameters/local variables inside `SS` (`[BP + disp]`).
   - **`SI` (Source Index):** Offset for data arrays and default source pointer (`DS:SI`) in string instructions.
   - **`DI` (Destination Index):** Offset for data arrays and default destination pointer (`ES:DI`) in string instructions.

3. **Segment Registers (`CS, DS, SS, ES`):**
   - Hold the upper 16 bits of the starting (base) address of the 4 active 64 KB segments.

4. **Instruction Pointer (`IP`):**
   - Holds the 16-bit offset of the next instruction inside `CS` (`CS:IP`).

---

## 4. 8086 Flag Register (16-Bit, 9 Active Flags)

```text
Bit:  15  14  13  12   11   10   9    8    7    6   5    4   3    2   1    0
    +---+---+---+---+----+----+----+----+----+----+---+----+---+----+---+----+
    | X | X | X | X | OF | DF | IF | TF | SF | ZF | X | AF | X | PF | X | CF |
    +---+---+---+---+----+----+----+----+----+----+---+----+---+----+---+----+
                      \______  ________/  \____________  ___________________/
                             \/                        \/
                      3 Control Flags            6 Status Flags
```

### A. Status (Conditional) Flags — 6 Flags
1. **`CF` (Carry Flag, Bit 0):** Set if unsigned carry/borrow occurs out of the MSB (`D7` for 8-bit, `D15` for 16-bit).
2. **`PF` (Parity Flag, Bit 2):** Set if the **lower 8 bits** of the result have an even number of `1`s.
3. **`AF` (Auxiliary Carry Flag, Bit 4):** Set on carry/borrow between bit `D3` and `D4` (BCD operations: `DAA`, `DAS`, `AAA`).
4. **`ZF` (Zero Flag, Bit 6):** Set if the result equals `0`.
5. **`SF` (Sign Flag, Bit 7):** Equals the MSB of the result (`1` = negative in signed representation).
6. **`OF` (Overflow Flag, Bit 11):** Set when a **signed** arithmetic result is out of range (`-128..+127` for 8-bit, `-32768..+32767` for 16-bit), i.e., `Carry_into_MSB XOR Carry_out_of_MSB == 1`.

### B. Control Flags — 3 Flags
7. **`TF` (Trap Flag, Bit 8):** When `1`, CPU enters **single-step debugging** mode (generates Type-1 internal interrupt after each instruction).
8. **`IF` (Interrupt Flag, Bit 9):** Enables (`1`, via `STI`) or disables (`0`, via `CLI`) external maskable interrupts on `INTR`.
9. **`DF` (Direction Flag, Bit 10):** Controls string pointer movement: `0` (`CLD`) = auto-increment `SI/DI` (low-to-high); `1` (`STD`) = auto-decrement `SI/DI` (high-to-low).

---

## 5. Memory Segmentation & Physical Address Calculation

The 8086 has a **20-bit address bus** (`1 MB`), but all internal registers are **16-bit** (`64 KB`). To address the entire `1 MB` space, memory is logically divided into **segments**.

### Physical Address Formula
The BIU left-shifts the 16-bit segment base by 4 bits (equivalently multiplying by `10H` = `16`) and adds the 16-bit offset:

$$\text{Physical Address (20-bit)} = (\text{Segment Register} \times 10\text{H}) + \text{Offset}$$

```text
Segment Register (16-bit) :  [  2  |  0  |  0  |  0  ]  H
Shift Left 4 bits (× 10H) :  [  2  |  0  |  0  |  0  |  0  ]  H  = 20000H
+ Offset Register (16-bit):        [  1  |  2  |  3  |  4  ]  H  =  1234H
                             -----------------------------------
Physical Address (20-bit) :  [  2  |  1  |  2  |  3  |  4  ]  H  = 21234H
```

### Segment Rules & Memory Map
- **Minimum segment size:** `16 bytes` (1 paragraph), because segment base increments by `10H = 16`.
- **Maximum segment size:** `64 KB` ($2^{16}$ bytes, offset `0000H` to `FFFFH`).
- **Base address constraint:** Every segment starts at an address divisible by `16` (last hex digit is always `0H`).
- **Overlapping vs Non-Overlapping Segments:**
  - *Non-overlapping:* A segment starts at or after the previous segment's 64 KB boundary.
  - *Overlapping:* A segment starts within another segment's 64 KB range (saves RAM when a segment uses less than 64 KB).

```text
1 MB Physical Memory (00000H – FFFFFH)
+-----------------------+ 00000H
|  IVT & System Area    |
+-----------------------+ 20000H <--- CS = 2000H (Code Segment: 20000H–2FFFFH)
|   Code Segment (64KB) |
|   CS:IP -> 21234H     |
+-----------------------+ 30000H
+-----------------------+ 40000H <--- DS = 4000H (Data Segment: 40000H–4FFFFH)
|   Data Segment (64KB) |
+-----------------------+ 50000H
+-----------------------+ 55000H <--- SS = 5500H (Stack Segment: 55000H–64FFFH)
|  Stack Segment (64KB) |
+-----------------------+ 65000H
+-----------------------+ 70000H <--- ES = 7000H (Extra Segment: 70000H–7FFFFH)
|  Extra Segment (64KB) |
+-----------------------+ FFFFFH
```

### Default Segment : Offset Pairs

| Memory Reference Type | Default Segment | Alternate (Override) | Default Offset |
| :--- | :---: | :---: | :--- |
| Instruction Fetch | `CS` | None | `IP` |
| Stack Operation (`PUSH`, `POP`, `CALL`, `RET`) | `SS` | None | `SP` |
| General Data (`[BX]`, `[SI]`, `[DI]`, `[disp]`) | `DS` | `CS`, `ES`, `SS` | Effective Address (`EA`) |
| `BP` as Base (`[BP]`, `[BP+SI]`, `[BP+disp]`) | `SS` | `CS`, `DS`, `ES` | Effective Address (`EA`) |
| String Source (`MOVS`, `CMPS`, `LODS`) | `DS` | `CS`, `ES`, `SS` | `SI` |
| String Destination (`MOVS`, `CMPS`, `SCAS`, `STOS`) | `ES` | None | `DI` |

### Advantages of Segmentation
1. **1 MB addressing with 16-bit registers.**
2. **Modular separation:** Code (`CS`), data (`DS`), stack (`SS`), and extra data (`ES`) remain cleanly isolated.
3. **Program Relocation:** Since all internal instruction/data offsets are relative to segment bases, a program can be moved anywhere in 1 MB memory simply by updating `CS/DS/SS/ES` without modifying the machine code.

---

## 6. Addressing Modes in 8086

### A. Data Addressing Modes

| Mode | How Operand / EA is Specified | Example (`DS=2000H, BX=0100H, SI=0020H`) | Resulting PA / Location |
| :--- | :--- | :--- | :--- |
| **Immediate** | Constant inside instruction | `MOV AX, 1234H` | `AX <- 1234H` |
| **Register** | Inside CPU register | `MOV AX, BX` | `AX <- BX` |
| **Direct** | 16-bit offset in instruction | `MOV AX, [0500H]` | `EA = 0500H`, `PA = 20500H` |
| **Register Indirect** | Offset in `BX`, `BP`, `SI`, or `DI` | `MOV AX, [BX]` | `EA = 0100H`, `PA = 20100H` |
| **Based** | Base (`BX` or `BP`) + 8/16-bit disp | `MOV AX, [BX + 08H]` | `EA = 0108H`, `PA = 20108H` |
| **Indexed** | Index (`SI` or `DI`) + 8/16-bit disp | `MOV AX, [SI + 10H]` | `EA = 0030H`, `PA = 20030H` |
| **Based-Indexed** | Base (`BX`/`BP`) + Index (`SI`/`DI`) | `MOV AX, [BX + SI]` | `EA = 0120H`, `PA = 20120H` |
| **Based-Indexed + Disp** | Base + Index + 8/16-bit disp | `MOV AX, [BX + SI + 04H]` | `EA = 0124H`, `PA = 20124H` |

### B. Branch / Program Memory Addressing Modes
1. **Intrasegment Direct (Near):** Target is within the same `CS`, given as a signed 8-bit (`SHORT`) or 16-bit (`NEAR`) relative displacement added to `IP`. (`JMP LABEL`)
2. **Intrasegment Indirect:** New 16-bit `IP` within the same `CS` is taken from a register or memory word. (`JMP BX`, `JMP [BX]`)
3. **Intersegment Direct (Far):** Both new 16-bit `CS` and 16-bit `IP` are encoded in the instruction (5 bytes). (`JMP FAR PTR TARGET`)
4. **Intersegment Indirect:** New `IP` (first word) and `CS` (second word) are fetched from a 4-byte memory pointer. (`JMP DWORD PTR [BX]`)

### C. Implied & I/O Modes
- **String Mode:** Implicitly uses `DS:SI` and `ES:DI` (`MOVSB`, `CMPSW`).
- **I/O Direct / Indirect:** Fixed 8-bit port (`IN AL, 60H`) or variable 16-bit port in `DX` (`OUT DX, AX`).

---

## 7. General Instruction Format (1 to 6 Bytes)

8086 instructions range from **1 to 6 bytes**:

```text
+--------------------+------------------------+------------------+------------------+
|  Byte 1 (Mandatory)|  Byte 2 (Addressing)   | Bytes 3-4 (Opt.) | Bytes 5-6 (Opt.) |
| Opcode (6) | D | W | MOD (2)| REG (3)| R/M(3)| Disp Low / High  | Data Low / High  |
+--------------------+------------------------+------------------+------------------+
```

- **`D` (Direction, 1 bit):** `1` -> `REG` is destination; `0` -> `REG` is source.
- **`W` (Word/Byte, 1 bit):** `1` -> 16-bit word operation; `0` -> 8-bit byte operation.
- **`MOD` (2 bits):**
  - `00`: Memory mode, no displacement (except `R/M = 110` -> 16-bit direct displacement).
  - `01`: Memory mode, 8-bit sign-extended displacement.
  - `10`: Memory mode, 16-bit displacement.
  - `11`: Register-to-register mode (`R/M` specifies a register).
- **`REG` (3 bits) / `R/M` when `MOD=11`:**
  `000=AX/AL`, `001=CX/CL`, `010=DX/DL`, `011=BX/BL`, `100=SP/AH`, `101=BP/CH`, `110=SI/DH`, `111=DI/BH`.

### Encoding Example: `MOV AX, BX`
- Opcode for register/memory `MOV` = `100010`
- `D = 1` (`AX` in `REG` is destination), `W = 1` (16-bit) -> Byte 1 = `10001011` = **`8BH`**
- `MOD = 11` (register mode), `REG = 000` (`AX`), `R/M = 011` (`BX`) -> Byte 2 = `11000011` = **`C3H`**
- Machine Code: **`8B C3`**

---

## 8. Instruction Set Overview

1. **Data Transfer:** `MOV`, `PUSH`, `POP`, `XCHG`, `LEA` (Load Effective Address), `LDS`, `LES`, `IN`, `OUT`, `XLAT`.
2. **Arithmetic:** `ADD`, `ADC`, `INC`, `SUB`, `SBB`, `DEC`, `CMP`, `NEG`, **`MUL`, `IMUL`, `DIV`, `IDIV`**, `CBW`, `CWD`, `DAA`, `DAS`, `AAA`, `AAS`, `AAM`, `AAD`.
3. **Bit Manipulation (Logical, Shift, Rotate):** `NOT`, `AND`, `OR`, `XOR`, `TEST`, `SHL/SAL`, `SHR`, `SAR`, `ROL`, `ROR`, `RCL`, `RCR`.
4. **String Instructions:** `MOVS/MOVSB/MOVSW`, `CMPS`, `SCAS`, `LODS`, `STOS` (prefixed with `REP`, `REPE/REPZ`, `REPNE/REPNZ`).
5. **Control Transfer:** `JMP`, `CALL`, `RET`, conditional jumps (`JZ/JE`, `JNZ/JNE`, `JC/JB`, `JNC/JAE`, `JG/JNLE`, `JL/JNGE`, `JO`, `JS`), `LOOP`, `LOOPE`, `LOOPNE`, `INT n`, `INTO`, `IRET`.
6. **Processor Control:** `CLC`, `STC`, `CMC`, `CLD`, `STD`, `CLI`, `STI`, `HLT`, `WAIT`, `LOCK`, `NOP`, `ESC`.

---

## 9. Complete 40-Pin DIP Diagram & Operating Modes (Min vs Max)

Pin 24 (`MN/MX'`) selects the operating mode. Pins **25–32** (commonly noted as **24–31** in Intel's function group, specifically Pins 24–31 change role while Pin 33 is `MN/MX'` and Pin 32 is `RD'`) reconfigure based on `MN/MX'` (Pin 33):

```text
                       +--------- \_/ ---------+
              GND   1  |                       | 40  VCC (+5V)
             AD14   2  |                       | 39  AD15
             AD13   3  |                       | 38  A16 / S3
             AD12   4  |                       | 37  A17 / S4
             AD11   5  |                       | 36  A18 / S5
             AD10   6  |                       | 35  A19 / S6
              AD9   7  |                       | 34  BHE' / S7
              AD8   8  |         8086          | 33  MN / MX'
              AD7   9  |       (40-Pin)        | 32  RD'
              AD6  10  |                       | 31  HOLD   (Min) / RQ'/GT0' (Max)
              AD5  11  |                       | 30  HLDA   (Min) / RQ'/GT1' (Max)
              AD4  12  |                       | 29  WR'    (Min) / LOCK'    (Max)
              AD3  13  |                       | 28  M/IO'  (Min) / S2'      (Max)
              AD2  14  |                       | 27  DT/R'  (Min) / S1'      (Max)
              AD1  15  |                       | 26  DEN'   (Min) / S0'      (Max)
              AD0  16  |                       | 25  ALE    (Min) / QS0      (Max)
              NMI  17  |                       | 24  INTA'  (Min) / QS1      (Max)
             INTR  18  |                       | 23  TEST'
              CLK  19  |                       | 22  READY
              GND  20  |                       | 21  RESET
                       +-----------------------+
```

### Common Signal Highlights
- **`AD0–AD15` (Pins 2–16, 39):** Multiplexed 16-bit Address (`T1`) / Data (`T2–T4`) bus.
- **`A16/S3 – A19/S6` (Pins 38–35):** Upper 4 address bits in `T1`; status in `T2–T4` (`S4, S3` indicate active segment: `00=ES`, `01=SS`, `10=CS/None`, `11=DS`; `S5` = `IF` state; `S6 = 0`).
- **`BHE'/S7` (Pin 34):** Bus High Enable — active-low to enable upper data bus `D8–D15` (odd memory bank).
- **`RESET` (Pin 21):** Active-high; clears flags/DS/SS/ES/IP and sets `CS = FFFFH`, `IP = 0000H` -> restarts execution at **`FFFF0H`**.
- **`TEST'` (Pin 23):** Checked by the `WAIT` instruction (used to synchronize with an 8087 coprocessor).

### Mode 1: Minimum Mode (`MN/MX' = +5V` / Logic 1)
Used in **single-processor** systems. The 8086 directly generates all bus control signals:
- `INTA'` (24): Interrupt Acknowledge
- `ALE` (25): Address Latch Enable (for 8282/74LS373 latches)
- `DEN'` (26) & `DT/R'` (27): Data Enable & Direction for 8286 transceivers
- `M/IO'` (28): Memory (`1`) vs I/O (`0`)
- `WR'` (29): Active-low Write strobe
- `HLDA` (30) & `HOLD` (31): DMA bus request/acknowledge

### Mode 2: Maximum Mode (`MN/MX' = 0V` / GND)
Used in **multiprocessor / coprocessor** systems (e.g., 8086 + 8087 math coprocessor + 8089 I/O processor).

```mermaid
flowchart LR
    CPU["8086 CPU (MN/MX' = 0)"] -- "S2', S1', S0', CLK" --> BC["8288 Bus Controller"]
    CPU <-- "AD0-AD15, A16-A19, BHE'" --> SYS["System Bus (Memory & I/O)"]
    BC -- "ALE, DEN, DT/R', MRDC', MWTC', IORC', IOWC', INTA'" --> SYS
    CPU <-- "RQ'/GT0', RQ'/GT1', TEST', QS0, QS1" --> COPROC["8087 Coprocessor / Local Bus Master"]
```

- **`S2', S1', S0'` (Pins 28, 27, 26):** Status lines decoded by an external **Intel 8288 Bus Controller**:

| `S2'` | `S1'` | `S0'` | Cycle Type | 8288 Control Output |
| :---: | :---: | :---: | :--- | :--- |
| `0` | `0` | `0` | Interrupt Acknowledge | `INTA'` |
| `0` | `0` | `1` | Read I/O Port | `IORC'` |
| `0` | `1` | `0` | Write I/O Port | `IOWC'`, `AIOWC'` |
| `0` | `1` | `1` | Halt | None |
| `1` | `0` | `0` | Instruction Fetch | `MRDC'` |
| `1` | `0` | `1` | Read Memory | `MRDC'` |
| `1` | `1` | `0` | Write Memory | `MWTC'`, `AMWC'` |
| `1` | `1` | `1` | Passive | None |

- **`QS1, QS0` (Pins 24, 25):** Queue status for external coprocessors (`00=No op`, `01=First byte from queue`, `10=Empty queue`, `11=Subsequent byte from queue`).
- **`LOCK'` (Pin 29):** Prevents other bus masters from taking the bus during an instruction prefixed with `LOCK`.
- **`RQ'/GT0'` (Pin 31) & `RQ'/GT1'` (Pin 30):** Bidirectional Request/Grant lines for bus arbitration (`RQ'/GT0'` has higher priority).

---

## 10. Memory Banking (Even & Odd Banks)

To transfer 8-bit bytes or 16-bit words in a single bus cycle, the 1 MB memory is organized into two **512 KB banks**:

```text
          Odd Bank (512 KB)                   Even Bank (512 KB)
       Odd Addresses (00001H..)            Even Addresses (00000H..)
      +-----------------------+           +-----------------------+
      |   D15 - D8 (Upper)    |           |    D7 - D0 (Lower)    |
      +-----------------------+           +-----------------------+
                  ▲                                   ▲
             BHE' = 0                              A0 = 0
```

| `BHE'` | `A0` | Operation | Data Lines Used |
| :---: | :---: | :--- | :--- |
| `0` | `0` | Whole 16-bit word from **even address** (1 bus cycle) | `D0–D15` |
| `0` | `1` | Upper byte from **odd address** | `D8–D15` |
| `1` | `0` | Lower byte from **even address** | `D0–D7` |
| `1` | `1` | None (idle) | — |

*(Note: Accessing a 16-bit word at an **odd address** takes **2 bus cycles**—first `BHE'=0, A0=1`, then `BHE'=1, A0=0`.)*

---

## 11. Summary Comparison: 8085 vs 8086

| Feature | Intel 8085 | Intel 8086 |
| :--- | :--- | :--- |
| **Processor Width** | 8-bit | 16-bit |
| **Data Bus** | 8-bit (`AD0–AD7`) | 16-bit (`AD0–AD15`) |
| **Address Bus** | 16-bit (`A0–A15`) | 20-bit (`A0–A19`) |
| **Addressable Memory** | `64 KB` | `1 MB` |
| **Clock Frequency** | ~3 MHz | 5 MHz – 10 MHz |
| **Pipelining** | Not supported | Supported (BIU + EU, 6-byte queue) |
| **Memory Segmentation** | Not supported | Supported (`CS, DS, SS, ES`) |
| **Flag Register** | 8-bit (5 active flags) | 16-bit (9 active flags: +`OF, TF, IF, DF`) |
| **MUL / DIV Instructions** | Absent | Built-in (`MUL, IMUL, DIV, IDIV`) |
| **Operating Modes** | Single mode | Minimum Mode & Maximum Mode (`MN/MX'`) |
| **Coprocessor / Multiprocessor** | No direct support | Supports 8087/8089 and multiprocessors |
| **Design Style** | Accumulator-based | General-purpose register architecture |
