# Microprocessors: Unit 1 (8085) & Unit 2 (8086)

Related code: [8085 Assembly Programs](../Programs/8085_assembly_examples.asm) | [MP Toolkit & 8085 Simulator](../Practical/README.md)

---

## Unit 1: The 8085 Microprocessor

### 1. Introduction & 8085 Overview
- **Microprocessor:** A programmable VLSI CPU on a single chip (ALU + registers + control unit) that fetches, decodes, and executes instructions from memory.
- **Intel 8085:** 8-bit NMOS processor, 40-pin DIP, 8-bit data bus (`D0-D7` multiplexed with lower address `AD0-AD7`), 16-bit address bus (`A0-A15`, addresses up to `2^16 = 64 KB`), +5V supply, ~3 MHz clock.

### 2. 8085 Architecture
- **ALU:** Performs 8-bit arithmetic and logical operations; updates the 5 flags.
- **Registers:**
  - *Accumulator (`A`):* 8-bit primary register for arithmetic/logic and I/O.
  - *General Purpose (`B, C, D, E, H, L`):* Six 8-bit registers; usable as 16-bit pairs `BC`, `DE`, `HL` (`HL` acts as default memory pointer `M`).
  - *Program Counter (`PC`):* 16-bit pointer to the next instruction byte.
  - *Stack Pointer (`SP`):* 16-bit pointer to top of stack in RAM (grows downward).
  - *Instruction Register & Decoder:* Holds current opcode and drives Timing & Control unit.
- **Flag Register (8-bit, 5 active flags):**
  `[ S | Z | x | AC | x | P | x | CY ]` (Sign, Zero, Auxiliary Carry, Parity, Carry)

### 3. Instruction Set (8085)
- **By size:** 1-byte (`MOV A, B`, `ADD B`, `HLT`), 2-byte (`MVI A, 32H`, `ADI 05H`), 3-byte (`LXI H, 2050H`, `LDA 3000H`, `JMP 2080H`).
- **By function:**
  - *Data Transfer:* `MOV`, `MVI`, `LDA`, `STA`, `LXI`, `LHLD`, `SHLD`, `XCHG`
  - *Arithmetic:* `ADD`, `ADC`, `ADI`, `SUB`, `SBB`, `INR`, `DCR`, `INX`, `DCX`, `DAD`, `DAA`
  - *Logical:* `ANA`, `ANI`, `ORA`, `ORI`, `XRA`, `XRI`, `CMP`, `CPI`, `RLC`, `RRC`, `RAL`, `RAR`, `CMA`
  - *Branching:* `JMP`, `JZ/JNZ`, `JC/JNC`, `JP/JM`, `CALL`, `RET`, `RST n`
  - *Stack, I/O & Control:* `PUSH`, `POP`, `IN`, `OUT`, `EI`, `DI`, `SIM`, `RIM`, `NOP`, `HLT`

### 4. Interrupt Structure (8085)

| Interrupt | Type | Maskable | Trigger | Vector Address | Priority |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `TRAP` | Hardware | No (Non-maskable) | Edge + Level | `0024H` | 1 (Highest) |
| `RST 7.5` | Hardware | Yes | Rising edge | `003CH` | 2 |
| `RST 6.5` | Hardware | Yes | High level | `0034H` | 3 |
| `RST 5.5` | Hardware | Yes | High level | `002CH` | 4 |
| `INTR` | Hardware | Yes | High level | External (`RST`/`CALL` via `INTA`) | 5 (Lowest) |

- **Software Interrupts:** `RST 0` to `RST 7` (`vector = n * 8`, i.e., `0000H` to `0038H`).
- **Control:** `EI` enables maskable interrupts; `DI` disables them; `SIM`/`RIM` read or set `RST 5.5/6.5/7.5` masks and serial `SOD/SID` lines.

---

## Unit 2: The 8086 Microprocessor Architecture

### 1. 8086 Overview & Pipelined Architecture
- **Intel 8086:** 16-bit HMOS processor, 40-pin DIP, 16-bit data bus, 20-bit address bus (`2^20 = 1 MB` memory), divided into two asynchronous units (**BIU** and **EU**) that run in parallel for instruction prefetch pipelining.

```mermaid
flowchart LR
    subgraph BIU["Bus Interface Unit (BIU)"]
        SEG["Segment Registers: CS, DS, SS, ES"]
        IP["Instruction Pointer (IP)"]
        ADDER["20-bit Address Adder (Seg << 4 + Offset)"]
        QUEUE["6-Byte Instruction Prefetch Queue"]
    end
    subgraph EU["Execution Unit (EU)"]
        CTRL["Control Unit & Decoder"]
        ALU["16-bit ALU + Flags"]
        GPR["General Registers: AX, BX, CX, DX"]
        PTR["Pointers & Index: SP, BP, SI, DI"]
    end
    BIU -- "Prefetched opcodes" --> QUEUE
    QUEUE --> CTRL
    CTRL --> ALU
    GPR <--> ALU
    PTR <--> ALU
    SEG --> ADDER
    IP --> ADDER
```

### 2. BIU vs EU Sub-Blocks
- **Bus Interface Unit (BIU):**
  - Handles all external bus reads/writes (memory & I/O).
  - Contains `CS` (Code), `DS` (Data), `SS` (Stack), `ES` (Extra) segment registers and `IP` (Instruction Pointer).
  - Computes 20-bit physical addresses and prefetches up to **6 bytes** of instructions into the FIFO queue while EU executes.
- **Execution Unit (EU):**
  - Fetches opcodes from the BIU queue, decodes, and executes them.
  - Contains 16-bit ALU, `AX, BX, CX, DX` (each split into `H/L` 8-bit halves), `SP, BP, SI, DI`, and 16-bit Flag register (9 active flags: 6 status `CF, PF, AF, ZF, SF, OF` + 3 control `TF, IF, DF`).

### 3. Memory Segmentation, Physical Address & Program Relocation
- 1 MB memory (`00000H`–`FFFFFH`) is divided into logical **64 KB segments** (`16-bit offset: 0000H–FFFFH`).
- **Physical Address Calculation:**
  `Physical Address = (Segment_Base * 10H) + Offset = (Segment << 4) + Offset`
  - Example: `CS = 2000H`, `IP = 1234H` -> `20000H + 1234H = 21234H`.
- **Program Relocation:** Since instructions use 16-bit offsets relative to `CS`/`DS`/`SS`, moving a program to a different region in memory only requires updating the segment register base—the machine code offsets stay unchanged.

### 4. 8086 Addressing Modes
1. **Immediate:** `MOV AX, 1234H` (operand in instruction)
2. **Register:** `MOV AX, BX`
3. **Direct:** `MOV AX, [2000H]` (`PA = DS*10H + 2000H`)
4. **Register Indirect:** `MOV AX, [BX]` (uses `BX`, `SI`, or `DI`; `BP` defaults to `SS`)
5. **Indexed:** `MOV AX, [SI + 10H]`
6. **Based:** `MOV AX, [BX + 08H]`
7. **Based-Indexed:** `MOV AX, [BX + SI]`
8. **Based-Indexed with Displacement:** `MOV AX, [BX + SI + 04H]`
9. **String / Implied / I/O:** `MOVSB`, `CLC`, `IN AL, DX`

### 5. 8086 Instruction Format (1 to 6 Bytes)
`[ Opcode (6-bit) | D | W ] [ MOD (2) | REG (3) | R/M (3) ] [ Disp Low/High ] [ Data Low/High ]`
- `D`: `1` = `REG` is destination, `0` = `REG` is source.
- `W`: `1` = 16-bit word operation, `0` = 8-bit byte operation.
- `MOD`: `00` (memory, no disp except `R/M=110`), `01` (8-bit disp), `10` (16-bit disp), `11` (register-to-register).
- `REG` & `R/M`: Encode register or effective-address base/index combination.

### 6. Pin Diagram & Key Signals (40-Pin DIP)
- **Common signals:**
  - `AD0-AD15` (Pins 2–16, 39): Time-multiplexed 16-bit address/data bus.
  - `A16/S3 - A19/S6` (Pins 35–38): Upper 4 address bits (`T1`) / status (`T2-T4`).
  - `BHE/S7` (Pin 34): Bus High Enable (enables upper byte `D8-D15` for odd/word transfers).
  - `RD` (32), `TEST` (23), `READY` (22), `RESET` (21), `CLK` (19), `NMI` (17), `INTR` (18).
  - `MN/MX` (Pin 33): `1` = Minimum mode (single CPU), `0` = Maximum mode (multiprocessor with 8288 bus controller).
- **Minimum mode (`MN/MX = 1`, Pins 24–31):** `INTA`, `ALE` (latches address on `T1`), `DEN`, `DT/R`, `M/IO`, `WR`, `HLDA`, `HOLD`.
- **Maximum mode (`MN/MX = 0`, Pins 24–31):** `QS1, QS0` (queue status), `S0, S1, S2` (bus cycle status to 8288), `LOCK`, `RQ/GT1`, `RQ/GT0`.
