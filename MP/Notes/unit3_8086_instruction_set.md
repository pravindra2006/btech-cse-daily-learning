# Unit 3: Instruction Set & Assembly Programming of 8086 — Detailed Notes

Related notes: [8086 Architecture & Pinout](./8086_microprocessor.md) | [Unit 4: Interfacing Devices](./unit4_interfacing_devices.md) | [8085 Notes](./8085_microprocessor.md)

---

## Syllabus Topics Covered
1. [Instruction Execution Timing](#1-instruction-execution-timing)
2. [Assembler Instruction Format](#2-assembler-instruction-format)
3. [Data Transfer Instructions](#3-data-transfer-instructions)
4. [Arithmetic Instructions](#4-arithmetic-instructions)
5. [Branch Instructions (Control Transfer)](#5-branch-instructions-control-transfer)
6. [Looping Instructions](#6-looping-instructions)
7. [`NOP` and `HLT` (Processor Control) Instructions](#7-nop-and-hlt-processor-control-instructions)
8. [Flag Manipulation Instructions](#8-flag-manipulation-instructions)
9. [Logical Instructions](#9-logical-instructions)
10. [Shift and Rotate Instructions](#10-shift-and-rotate-instructions)
11. [Assembler Directives and Operators](#11-assembler-directives-and-operators)
12. [8086 Programming Examples](#12-8086-programming-examples)

---

## 1. Instruction Execution Timing

An **instruction cycle** is the total time required by the 8086 to fetch, decode, and execute a single instruction. Because the 8086 splits execution into the **Bus Interface Unit (BIU)** and **Execution Unit (EU)** operating in parallel (pipelined), opcode fetching from the 6-byte prefetch queue overlaps with execution of previous instructions.

![Instruction Cycle Fetch-Decode-Execute (GeeksforGeeks)](./images/gfg_instruction_cycle.png)

### Key Timing Terms
- **Clock Cycle ($T$-state):** One period of the system clock (`CLK`).
  - At $5\text{ MHz}$ (standard 8086): $T = \frac{1}{5\text{ MHz}} = 200\text{ ns}$.
  - At $8\text{ MHz}$ (8086-2): $T = 125\text{ ns}$.
  - At $10\text{ MHz}$ (8086-1): $T = 100\text{ ns}$.
- **Bus Cycle (Machine Cycle):** Consists of a minimum of **4 clock states ($T_1, T_2, T_3, T_4$)** used to transfer a byte or word between the 8086 and memory or I/O ($4 \times 200\text{ ns} = 800\text{ ns}$ at $5\text{ MHz}$).
- **Wait States ($T_W$):** Extra clock periods inserted between $T_3$ and $T_4$ whenever a slow memory or peripheral pulls the `READY` pin **LOW**.

### Read & Write Bus Cycle Timing (Minimum Mode)

![8086 Bus Read Cycle (GeeksforGeeks)](./images/gfg_8086_read_cycle.jpg)

![8086 Minimum Mode Read Timing Diagram (GeeksforGeeks)](./images/gfg_8086_min_read_timing.png)

**Read Cycle State-by-State Breakdown:**
1. **$T_1$:** `ALE` pulses HIGH; BIU puts 20-bit address (`A0–A19`) and `BHE'` on the multiplexed bus; `M/IO'` selects Memory (`1`) or I/O (`0`); `DT/R'` goes LOW (receive mode).
2. **$T_2$:** Address is removed from `AD0–AD15` (bus enters **high-impedance / tri-state** to turn around); `A16–A19` switches to status `S3–S6`; `RD'` and `DEN'` go LOW.
3. **$T_3$ (and optional $T_W$):** Memory/I/O places data on `D0–D15`; CPU samples `READY`—if `READY = 0`, one or more $T_W$ states are inserted.
4. **$T_4$:** CPU latches the incoming data at the end of $T_3$/beginning of $T_4$; `RD'` and `DEN'` return HIGH to end the cycle.

![8086 Bus Write Cycle (GeeksforGeeks)](./images/gfg_8086_write_cycle.jpg)

![8086 Minimum Mode Write Timing Diagram (GeeksforGeeks)](./images/gfg_8086_min_write_timing.png)

**Write Cycle State-by-State Breakdown:**
1. **$T_1$:** `ALE` pulses HIGH; 20-bit address + `BHE'` placed on bus; `DT/R'` stays HIGH (transmit mode).
2. **$T_2$:** CPU immediately places **write data** onto `AD0–AD15` (no tri-state turnaround needed); `WR'` and `DEN'` go LOW.
3. **$T_3$ (and $T_W$):** Data remains stable on `D0–D15` so memory/I/O can capture it; `READY` is checked.
4. **$T_4$:** `WR'` goes HIGH (data latched on rising edge of `WR'`); `DEN'` goes HIGH.

### Typical Instruction Execution Clocks & Effective Address (EA) Overhead

$$\text{Total Clock Cycles} = \text{Base Execution Clocks} + \text{EA Calculation Clocks} + \text{Wait States}$$

| Operation / Instruction | Typical Clocks | Notes |
| :--- | :---: | :--- |
| `MOV reg, reg` | `2` | Fastest (no bus access; opcode in queue) |
| `MOV reg, imm` | `4` | Immediate operand from queue |
| `ADD reg, reg` | `3` | Register ALU operation |
| `ADD reg, mem` | `9 + EA` | Adds memory read bus cycle + EA clocks |
| `MUL reg8` / `MUL reg16` | `70–77` / `118–133` | Microcoded iterative multiply |
| `DIV reg8` / `DIV reg16` | `80–90` / `144–162` | Microcoded iterative divide |
| `JMP` / `CALL` (unconditional) | `15` / `19–28` | **Flushes 6-byte prefetch queue** |
| `NOP` | `3` | Consumes 3 T-states, no flags changed |

**Effective Address (EA) Calculation Clocks:** Direct (`[disp]`) = `6`, Register Indirect (`[BX]`) = `5`, Based/Indexed (`[BX+disp]`) = `9`, Based-Indexed (`[BX+SI]`) = `7–8`, Based-Indexed + Disp (`[BX+SI+disp]`) = `11–12` (plus `+4` clocks if a 16-bit word sits at an **odd** address).

---

## 2. Assembler Instruction Format

### A. Assembly Language Statement Syntax
Every line in an 8086 assembly source file follows a 4-field format:

```text
[Label:]   Mnemonic   [Destination, Source]   [; Comment]
```

- **Label (Optional):** Symbolic name representing a memory address (ends with `:` for jump targets, no colon for data variables).
- **Mnemonic / Opcode (Required):** Operation name (`MOV`, `ADD`, `JMP`) or assembler directive (`DB`, `SEGMENT`).
- **Operands (0, 1, or 2):** Registers, memory references, or constants. In two-operand instructions, **Destination is first, Source is second** (`MOV AX, BX` means `AX ← BX`).
- **Comment (Optional):** Starts with `;` and is ignored by the assembler.

### B. 8086 Machine Instruction Format (1 to 6 Bytes)
Unlike fixed-length RISC CPUs, 8086 machine instructions are variable length (**1 to 6 bytes**).

![8086 Machine Instruction Format (1 to 6 Bytes)](./images/diag_8086_instruction_format.svg)

| Byte | Field(s) | Bit Size | Purpose |
| :--- | :--- | :---: | :--- |
| **Byte 1** | `OPCODE` | 6 bits | Identifies the instruction (e.g., `100010` for `MOV`) |
| | `D` (Direction) | 1 bit | `D = 1`: `REG` is **Destination**; `D = 0`: `REG` is **Source** |
| | `W` (Word/Byte) | 1 bit | `W = 1`: **16-bit** word; `W = 0`: **8-bit** byte |
| **Byte 2** | `MOD` (Mode) | 2 bits | `00` Mem (no disp), `01` Mem + 8-bit disp, `10` Mem + 16-bit disp, `11` Register mode |
| | `REG` (Register) | 3 bits | Selects one register (`000`=`AL/AX`, `001`=`CL/CX`, `010`=`DL/DX`, `011`=`BL/BX`, `100`=`AH/SP`, `101`=`CH/BP`, `110`=`DH/SI`, `111`=`BH/DI`) |
| | `R/M` (Reg/Mem) | 3 bits | Second register (when `MOD=11`) or EA formula (`[BX+SI]`, `[BP+DI]`, `[SI]`, `[DI]`, `[BX]`, etc.) |
| **Bytes 3–4** | `DISP-LOW`, `DISP-HIGH` | 0, 1, or 2 bytes | Optional 8-bit (sign-extended) or 16-bit memory displacement |
| **Bytes 5–6** | `DATA-LOW`, `DATA-HIGH` | 0, 1, or 2 bytes | Optional 8-bit or 16-bit immediate constant |

**Encoding Example — `MOV CL, [BX + 05H]`:**
- `OPCODE` (`MOV` reg/mem) = `100010`, `D = 1` (`CL` is dest), `W = 0` (8-bit) → Byte 1 = `10001010` = `8AH`.
- `MOD = 01` (8-bit disp), `REG = 001` (`CL`), `R/M = 111` (`[BX + disp8]`) → Byte 2 = `01001111` = `4FH`.
- `DISP` = `05H` → Byte 3 = `05H`.
- **Machine Code:** `8A 4F 05` (3 bytes).

---

## 3. Data Transfer Instructions

Data transfer instructions move bytes or words between registers, memory, stack, and I/O ports. **None of the general data transfer instructions affect any flags** (except `SAHF` and `POPF`, which explicitly write to the Flag register).

![Data Transfer Flow (GeeksforGeeks)](./images/gfg_8086_data_transfer.png)

| Instruction | Syntax | Operation | Notes / Restrictions |
| :--- | :--- | :--- | :--- |
| **`MOV`** | `MOV D, S` | `D ← S` | Cannot do Mem-to-Mem directly, `CS` cannot be dest, no immediate directly to segment reg (`MOV DS, 2000H` is invalid—go via `AX`). |
| **`PUSH`** | `PUSH S` | `SP ← SP - 2`; `[SS:SP] ← S` | Always pushes a **16-bit word** (reg, mem, or seg reg). |
| **`POP`** | `POP D` | `D ← [SS:SP]`; `SP ← SP + 2` | Pops 16-bit word (`POP CS` is illegal). |
| **`XCHG`** | `XCHG D, S` | `D ↔ S` | Swaps two 8/16-bit operands (not Mem-to-Mem, not segment regs). |
| **`IN`** | `IN AL/AX, port` | `AL/AX ← Port` | Fixed 8-bit port (`00–FFH`) or variable 16-bit port in `DX` (`IN AL, DX`). |
| **`OUT`** | `OUT port, AL/AX` | `Port ← AL/AX` | Fixed 8-bit port or variable 16-bit port in `DX` (`OUT DX, AX`). |
| **`XLAT`** | `XLAT` | `AL ← DS:[BX + AL]` | Table lookup: translates unsigned byte index in `AL` using base table at `BX`. |
| **`LEA`** | `LEA reg16, mem` | `reg16 ← Offset(mem)` | Loads **effective offset address** (faster/more flexible than `MOV reg, OFFSET` because it supports `[BX+SI+disp]`). |
| **`LDS`** | `LDS reg16, mem32` | `reg16 ← [mem]`; `DS ← [mem+2]` | Loads 32-bit far pointer (offset + `DS`) in one instruction. |
| **`LES`** | `LES reg16, mem32` | `reg16 ← [mem]`; `ES ← [mem+2]` | Loads 32-bit far pointer (offset + `ES`) in one instruction. |
| **`LAHF`** | `LAHF` | `AH ← Low byte of Flags` | Copies `SF, ZF, AF, PF, CF` into `AH`. |
| **`SAHF`** | `SAHF` | `Low byte of Flags ← AH` | Restores `SF, ZF, AF, PF, CF` from `AH`. |
| **`PUSHF`** | `PUSHF` | `SP ← SP - 2`; `[SS:SP] ← Flags` | Saves full 16-bit Flag register on stack. |
| **`POPF`** | `POPF` | `Flags ← [SS:SP]`; `SP ← SP + 2` | Restores full 16-bit Flag register from stack. |

---

## 4. Arithmetic Instructions

Perform 8-bit or 16-bit binary, signed (2's complement), BCD, and ASCII arithmetic. Most arithmetic instructions update all 6 status flags (`CF, PF, AF, ZF, SF, OF`)—notably `INC` and `DEC` do **not** alter `CF`.

### A. Addition, Subtraction & Comparison

| Instruction | Syntax | Operation | Flags Affected |
| :--- | :--- | :--- | :--- |
| **`ADD`** | `ADD D, S` | `D ← D + S` | `CF, PF, AF, ZF, SF, OF` |
| **`ADC`** | `ADC D, S` | `D ← D + S + CF` | `CF, PF, AF, ZF, SF, OF` (multi-word addition) |
| **`INC`** | `INC D` | `D ← D + 1` | `PF, AF, ZF, SF, OF` (**`CF` unchanged**) |
| **`SUB`** | `SUB D, S` | `D ← D - S` | `CF, PF, AF, ZF, SF, OF` |
| **`SBB`** | `SBB D, S` | `D ← D - S - CF` | `CF, PF, AF, ZF, SF, OF` (multi-word subtraction) |
| **`DEC`** | `DEC D` | `D ← D - 1` | `PF, AF, ZF, SF, OF` (**`CF` unchanged**) |
| **`NEG`** | `NEG D` | `D ← 0 - D` (2's complement) | `CF, PF, AF, ZF, SF, OF` (`CF=0` iff `D=0`) |
| **`CMP`** | `CMP D, S` | Computes `D - S`, discards result | `CF, PF, AF, ZF, SF, OF` (sets flags for conditional jumps) |

### B. Multiplication, Division & Sign Extension

| Instruction | Operand | Operation | Result Location |
| :--- | :--- | :--- | :--- |
| **`MUL`** | `src8` (reg/mem) | Unsigned: `AL × src8` | `AX` (16-bit) |
| **`MUL`** | `src16` (reg/mem) | Unsigned: `AX × src16` | `DX:AX` (32-bit; `DX` = high, `AX` = low) |
| **`IMUL`** | `src8` / `src16` | Signed multiply | `AX` or `DX:AX` (`CF=OF=1` if upper half has significant bits) |
| **`DIV`** | `src8` (reg/mem) | Unsigned: `AX ÷ src8` | `AL = Quotient`, `AH = Remainder` |
| **`DIV`** | `src16` (reg/mem) | Unsigned: `DX:AX ÷ src16` | `AX = Quotient`, `DX = Remainder` |
| **`IDIV`** | `src8` / `src16` | Signed divide | Same as `DIV` (Type-0 interrupt if quotient overflows or divisor = 0) |
| **`CBW`** | *(none)* | Sign-extends `AL` → `AX` | `AH = 00H` (if `AL` ≥ 0) or `FFH` (if `AL` < 0) |
| **`CWD`** | *(none)* | Sign-extends `AX` → `DX:AX` | `DX = 0000H` or `FFFFH` (prepares `DX:AX` before `IDIV`) |

### C. BCD & ASCII Adjustment Instructions (Implicitly use `AL` / `AX`)

| Instruction | Meaning | When Used | Action |
| :--- | :--- | :--- | :--- |
| **`DAA`** | Decimal Adjust after Addition | After `ADD`/`ADC` of **packed BCD** in `AL` | If `(AL & 0FH) > 9` or `AF=1`, adds `06H`; if `AL > 99H` or `CF=1`, adds `60H` and sets `CF=1`. |
| **`DAS`** | Decimal Adjust after Subtraction | After `SUB`/`SBB` of **packed BCD** in `AL` | Subtracts `06H` / `60H` if nibble > 9 or borrow occurred. |
| **`AAA`** | ASCII Adjust after Addition | After `ADD` of two **unpacked BCD** digits | If `(AL & 0FH) > 9` or `AF=1`: `AL += 6`, `AH += 1`, `AF=CF=1`; masks `AL &= 0FH`. |
| **`AAS`** | ASCII Adjust after Subtraction | After `SUB` of two **unpacked BCD** digits | If `(AL & 0FH) > 9` or `AF=1`: `AL -= 6`, `AH -= 1`, `AF=CF=1`; masks `AL &= 0FH`. |
| **`AAM`** | ASCII Adjust after Multiply | After `MUL` of two **unpacked BCD** bytes | `AH ← AL / 10`, `AL ← AL mod 10`. |
| **`AAD`** | ASCII Adjust before Division | **Before** `DIV` of two-digit unpacked BCD | `AL ← AH × 10 + AL`, `AH ← 0`. |

---

## 5. Branch Instructions (Control Transfer)

Branch instructions alter sequential execution (`CS:IP`). Whenever a branch is taken, the BIU **flushes the 6-byte prefetch queue** and fetches from the new target address.

### A. Unconditional Control Transfer

| Instruction | Types / Modes | Action |
| :--- | :--- | :--- |
| **`JMP target`** | **Short** (`-128..+127`, 2B), **Near** (`±32KB` intra-segment, 3B), **Far** (inter-segment `CS:IP`, 5B) | Transfers control unconditionally to `target`. |
| **`CALL proc`** | **Near** (pushes `IP` onto stack) / **Far** (pushes `CS`, then `IP`) | Calls subroutine and saves return address on stack. |
| **`RET`** | **Near** (pops `IP`) / **Far** (pops `IP`, then `CS`) / `RET n` (also adds `n` to `SP`) | Returns from procedure to caller. |
| **`INT n`** | Software interrupt (`n = 0..255`, e.g., `INT 21H`) | Pushes `Flags`, `CS`, `IP`; clears `IF, TF`; jumps to IVT vector `4 × n`. |
| **`IRET`** | Interrupt Return | Pops `IP`, `CS`, and `Flags` from stack. |

### B. Conditional Jump Instructions (`Jxx label`)
All conditional jumps in 8086 are **Short Jumps** (signed 8-bit relative offset: `-128` to `+127` bytes from the next instruction).

#### 1. Single-Flag Jumps
| Mnemonic | Condition | Meaning |
| :--- | :--- | :--- |
| `JZ` / `JE` | `ZF = 1` | Jump if Zero / Equal |
| `JNZ` / `JNE` | `ZF = 0` | Jump if Not Zero / Not Equal |
| `JC` | `CF = 1` | Jump if Carry |
| `JNC` | `CF = 0` | Jump if No Carry |
| `JS` | `SF = 1` | Jump if Sign (Negative) |
| `JNS` | `SF = 0` | Jump if Not Sign (Positive) |
| `JO` | `OF = 1` | Jump if Overflow |
| `JNO` | `OF = 0` | Jump if No Overflow |
| `JP` / `JPE` | `PF = 1` | Jump if Parity / Parity Even |
| `JNP` / `JPO` | `PF = 0` | Jump if No Parity / Parity Odd |
| `JCXZ` | `CX = 0` | Jump if `CX` register is Zero (does not test flags) |

#### 2. Unsigned Comparison Jumps (after `CMP A, B`)
| Mnemonic | Flag Condition | Meaning |
| :--- | :--- | :--- |
| `JA` / `JNBE` | `CF = 0 AND ZF = 0` | Jump if Above ($A > B$) |
| `JAE` / `JNB` | `CF = 0` | Jump if Above or Equal ($A \ge B$) |
| `JB` / `JNAE` | `CF = 1` | Jump if Below ($A < B$) |
| `JBE` / `JNA` | `CF = 1 OR ZF = 1` | Jump if Below or Equal ($A \le B$) |

#### 3. Signed Comparison Jumps (after `CMP A, B`)
| Mnemonic | Flag Condition | Meaning |
| :--- | :--- | :--- |
| `JG` / `JNLE` | `ZF = 0 AND SF = OF` | Jump if Greater ($A > B$) |
| `JGE` / `JNL` | `SF = OF` | Jump if Greater or Equal ($A \ge B$) |
| `JL` / `JNGE` | `SF ≠ OF` | Jump if Less ($A < B$) |
| `JLE` / `JNG` | `ZF = 1 OR SF ≠ OF` | Jump if Less or Equal ($A \le B$) |

---

## 6. Looping Instructions

The 8086 uses **`CX`** as the hardware loop counter. All `LOOP` instructions decrement `CX` by 1 (**without modifying any flags**) and perform a short jump (`-128..+127` bytes) if the loop condition holds.

| Instruction | Condition to Continue Loop | Typical Use Case |
| :--- | :--- | :--- |
| **`LOOP label`** | `CX ← CX - 1`; jump if `CX ≠ 0` | Fixed-count iteration (`for i = N downto 1`) |
| **`LOOPE` / `LOOPZ label`** | `CX ← CX - 1`; jump if `CX ≠ 0 AND ZF = 1` | Loop while equal / zero (e.g., scanning matching elements) |
| **`LOOPNE` / `LOOPNZ label`** | `CX ← CX - 1`; jump if `CX ≠ 0 AND ZF = 0` | Loop while not equal / not zero (e.g., searching for a key) |

**String Loop Prefixes (used with `MOVSB/W`, `CMPSB/W`, `SCASB/W`, `LODSB/W`, `STOSB/W`):**
- **`REP`:** Repeat while `CX ≠ 0` (used with `MOVS`, `STOS`).
- **`REPE` / `REPZ`:** Repeat while `CX ≠ 0 AND ZF = 1` (used with `CMPS`, `SCAS`).
- **`REPNE` / `REPNZ`:** Repeat while `CX ≠ 0 AND ZF = 0` (used with `CMPS`, `SCAS`).

*(Note: Setting `CX = 0` before `LOOP` causes `CX` to wrap to `FFFFH`, iterating **65,536 times**! Always guard with `JCXZ` if `CX` may be zero.)*

---

## 7. `NOP` and `HLT` (Processor Control) Instructions

| Instruction | Opcode | Clocks | Function & Behavior |
| :--- | :---: | :---: | :--- |
| **`NOP`** | `90H` | `3` | **No Operation** (actually encoded as `XCHG AX, AX`). Performs no computation and changes **no flags**, only advancing `IP` by 1 and consuming 3 clock cycles. Used for **precise software delays**, **instruction alignment**, and **code patching** (reserving space). |
| **`HLT`** | `F4H` | `2` | **Halt.** Stops instruction fetch/execution and places the CPU in a **Halt State**. Execution resumes only on an enabled external interrupt (`INTR` when `IF=1`), non-maskable interrupt (`NMI`), or hardware `RESET`. |
| **`WAIT`** | `9BH` | `4+` | **Wait for `TEST'` pin.** Suspends CPU in idle loop until external `TEST'` pin goes LOW (`0`); used to synchronize with the 8087 math coprocessor. |
| **`LOCK`** | `F0H` | `2` | **Bus Lock Prefix.** Asserts `LOCK'` pin LOW during the next instruction (`LOCK XCHG`) so no DMA/coprocessor can steal the bus mid-operation (critical for spinlocks/semaphores). |
| **`ESC`** | `D8–DFH` | `—` | **Escape.** Passes opcode and memory operand to an external coprocessor (8087). |

---

## 8. Flag Manipulation Instructions

These instructions directly set, clear, or complement control and status flags in the 16-bit Flag Register.

![8086 Flag Register & Control Flags (GeeksforGeeks)](./images/gfg_8086_control_flags.jpg)

> **Correction Note:** In the GFG diagram above, the `<-- Control Flags -->` bracket is shifted left by one bit. In the 8086 architecture, the **3 Control Flags** are **`DF` (Bit 10)**, **`IF` (Bit 9)**, and **`TF` (Bit 8)**, whereas **`OF` (Bit 11)** is one of the **6 Status Flags** (`OF, SF, ZF, AF, PF, CF`).

| Instruction | Flag Affected | Operation | Purpose |
| :--- | :---: | :--- | :--- |
| **`STC`** | `CF` | `CF ← 1` | Set Carry Flag |
| **`CLC`** | `CF` | `CF ← 0` | Clear Carry Flag |
| **`CMC`** | `CF` | `CF ← NOT CF` | Complement (toggle) Carry Flag |
| **`STD`** | `DF` | `DF ← 1` | Set Direction Flag (`SI/DI` auto-**decrement** in string ops) |
| **`CLD`** | `DF` | `DF ← 0` | Clear Direction Flag (`SI/DI` auto-**increment** in string ops) |
| **`STI`** | `IF` | `IF ← 1` | Set Interrupt Flag (enables maskable `INTR` interrupts) |
| **`CLI`** | `IF` | `IF ← 0` | Clear Interrupt Flag (disables maskable `INTR` interrupts) |

*(Note: There is no dedicated instruction to set/clear `TF` directly—to set `TF=1` for single-stepping, push flags onto stack with `PUSHF`, OR bit 8 with `0100H`, and pop back with `POPF`.)*

---

## 9. Logical Instructions

Logical instructions perform bitwise Boolean operations on 8-bit or 16-bit operands. All four two-operand logical instructions (`AND`, `OR`, `XOR`, `TEST`) **clear `CF = 0` and `OF = 0`**, update **`SF, ZF, PF`**, and leave `AF` undefined. **`NOT`** affects **no flags**.

| Instruction | Syntax | Operation | Primary Applications |
| :--- | :--- | :--- | :--- |
| **`NOT`** | `NOT D` | `D ← ~D` (1's complement) | Bit inversion; `NOT AX` |
| **`AND`** | `AND D, S` | `D ← D & S` | **Bit masking / clearing** bits (`AND AL, 0FH` keeps lower nibble; converts ASCII `'0'–'9'` to binary `0–9`) |
| **`OR`** | `OR D, S` | `D ← D \| S` | **Setting** specific bits (`OR AL, 30H` converts binary `0–9` to ASCII `'0'–'9'`) |
| **`XOR`** | `XOR D, S` | `D ← D ^ S` | **Toggling** bits, clearing register fast (`XOR AX, AX`), simple encryption |
| **`TEST`** | `TEST D, S` | Computes `D & S` (discards result) | **Non-destructive bit test**—checks if specific bits are 0 or 1 before `JZ`/`JNZ` (e.g., `TEST AL, 01H` checks even/odd) |

---

## 10. Shift and Rotate Instructions

Used for bit packing/unpacking, fast multiplication/division by powers of 2, and serial communication.
- **Count (`C`):** Can be **`1`** (immediate) or **`CL`** register (for shifts/rotates > 1 bit on original 8086).
- **`CF`** receives the last bit shifted/rotated out. **`OF`** is defined only for **1-bit** shifts/rotates (set if sign bit changes on `SHL/SAL/ROL/ROR/RCL/RCR`; always `0` for 1-bit `SAR`).

![8086 Shift and Rotate Instructions Bit Flow](./images/diag_8086_shift_rotate.svg)

| Instruction | Syntax | Bit Movement | Effect / Use Case |
| :--- | :--- | :--- | :--- |
| **`SHL` / `SAL`** | `SHL D, 1/CL` | `CF ← MSB ← ... ← LSB ← 0` | Logical/Arithmetic Left Shift. Fast **multiply by $2^n$**. |
| **`SHR`** | `SHR D, 1/CL` | `0 → MSB → ... → LSB → CF` | Logical Right Shift (zero-fills MSB). Fast **unsigned divide by $2^n$**. |
| **`SAR`** | `SAR D, 1/CL` | `MSB → MSB → ... → LSB → CF` | Arithmetic Right Shift (duplicates sign bit). Fast **signed divide by $2^n$**. |
| **`ROL`** | `ROL D, 1/CL` | `MSB → LSB` and `MSB → CF` | Rotate Left (no carry in loop). Useful to swap nibbles (`ROL AL, 4`). |
| **`ROR`** | `ROR D, 1/CL` | `LSB → MSB` and `LSB → CF` | Rotate Right (no carry in loop). |
| **`RCL`** | `RCL D, 1/CL` | `CF ← MSB ← ... ← LSB ← CF` | 9-bit / 17-bit Rotate Left **through Carry**. Multi-word shifts! |
| **`RCR`** | `RCR D, 1/CL` | `CF → MSB → ... → LSB → CF` | 9-bit / 17-bit Rotate Right **through Carry**. |

---

## 11. Assembler Directives and Operators

### A. Assembler Directives (Pseudo-Ops)
Directives are **instructions to the assembler** (MASM/TASM/EMU8086), **not** to the 8086 CPU. They **do not generate machine code bytes**; instead, they reserve memory, define segments, assign constants, and structure procedures/macros.

| Category | Directive | Syntax & Example | Purpose |
| :--- | :--- | :--- | :--- |
| **Data Definition** | `DB` | `MSG DB 'HI', 0` / `N DB 25H` | Define Byte (1 byte per item, or ASCII string) |
| | `DW` | `NUM DW 1234H` | Define Word (2 bytes, stored little-endian: `34H, 12H`) |
| | `DD` | `PTR32 DD 12345678H` | Define Doubleword (4 bytes / far pointer) |
| | `DQ` / `DT` | `BIG DQ ?` / `BCD DT 123456` | Define Quadword (8 bytes) / Tenbytes (10 bytes, packed BCD) |
| | `DUP` | `ARR DB 10 DUP(0)` | Repeats data allocation (`10` zero bytes; `?` = uninitialized) |
| **Segments** | `SEGMENT` / `ENDS` | `DATA SEGMENT ... DATA ENDS` | Defines start and end of a logical 64 KB segment |
| | `ASSUME` | `ASSUME CS:CODE, DS:DATA` | Tells assembler which segment register maps to which logical segment |
| | `GROUP` | `DGROUP GROUP DATA, STACK` | Groups multiple segments into one 64 KB frame |
| **Location & Flow** | `ORG` | `ORG 100H` | Sets assembler Location Counter (origin offset) |
| | `EVEN` / `ALIGN` | `EVEN` | Aligns next item to an **even** address (faster 16-bit word access) |
| | `END` | `END START` | Marks end of source file and specifies program entry point |
| **Symbols** | `EQU` | `PORTA EQU 80H` | Assigns a non-redefinable constant/alias (no memory allocated) |
| | `=` | `COUNT = 10` | Assigns a redefinable numeric constant |
| | `LABEL` | `B_ARR LABEL BYTE` | Gives an alternate name/type to current offset |
| **Procedures** | `PROC` / `ENDP` | `DELAY PROC NEAR ... DELAY ENDP` | Defines start and end of a subroutine (`NEAR` or `FAR`) |
| **Macros** | `MACRO` / `ENDM` | `PRINT MACRO STR ... ENDM` | Defines reusable inline code macro; `LOCAL` declares unique labels inside macro |
| **Modular** | `PUBLIC` / `EXTRN` | `PUBLIC ADD2` / `EXTRN DELAY:NEAR` | Shares symbols across multiple `.ASM` object modules |
| | `INCLUDE` | `INCLUDE IO.MAC` | Inserts contents of another source/macro file |

### B. Assembler Operators
Evaluated at **assembly time** to extract address components, override operand sizes, or compute constant expressions.

| Operator | Syntax / Example | Description |
| :--- | :--- | :--- |
| **`OFFSET`** | `MOV SI, OFFSET ARR` | Returns the **16-bit offset address** of a variable/label within its segment. |
| **`SEG`** | `MOV AX, SEG ARR` | Returns the **16-bit segment base address** of a variable/label. |
| **`PTR`** | `INC BYTE PTR [BX]` | **Type override**—mandatory when operand size is ambiguous (e.g., `BYTE PTR`, `WORD PTR`, `NEAR PTR`, `FAR PTR`). |
| **`TYPE`** | `MOV AX, TYPE ARR` | Returns size in bytes of one element (`1` for `DB`, `2` for `DW`, `4` for `DD`). |
| **`LENGTH`** | `MOV CX, LENGTH ARR` | Returns number of elements allocated by `DUP` (`1` if no `DUP`). |
| **`SIZE`** | `MOV CX, SIZE ARR` | Returns total bytes allocated (`LENGTH × TYPE`). |
| **`SHORT`** | `JMP SHORT DONE` | Forces 2-byte short jump (`-128..+127`) instead of 3-byte near jump. |
| **`HIGH` / `LOW`** | `MOV AL, LOW 1234H` | Extracts upper (`12H`) or lower (`34H`) byte of a 16-bit constant. |
| **Arithmetic / Bitwise** | `+`, `-`, `*`, `/`, `MOD`, `AND`, `OR`, `XOR`, `NOT`, `SHL`, `SHR` | Evaluated at assembly time on constants/offsets (`[BX + 2*4]`). |

---

## 12. 8086 Programming Examples

### Program 1: 16-Bit Addition with Carry (Multi-Word Result)
```assembly
DATA SEGMENT
    NUM1 DW 9542H
    NUM2 DW 8A35H
    SUM  DW ?
    CARRY DB 00H
DATA ENDS

CODE SEGMENT
ASSUME CS:CODE, DS:DATA
START:
    MOV AX, DATA
    MOV DS, AX          ; Initialize Data Segment
    MOV AX, NUM1        ; AX = 9542H
    ADD AX, NUM2        ; AX = 1F77H, CF = 1
    MOV SUM, AX
    JNC SKIP
    INC CARRY           ; CARRY = 01H if CF = 1
SKIP:
    MOV AH, 4CH         ; Terminate program (DOS INT 21H)
    INT 21H
CODE ENDS
END START
```

### Program 2: Divide a 16-Bit Number by an 8-Bit Number (GFG Example)

![16-bit by 8-bit Division Memory Map (GeeksforGeeks)](./images/gfg_8086_div_example.png)

*(Input: Dividend `0020H` at `501H–502H`, Divisor `06H` at `500H` → Quotient `05H` at `600H`, Remainder `02H` at `601H`.)*

```assembly
CODE SEGMENT
ASSUME CS:CODE
START:
    MOV AX, [0501H]     ; Load 16-bit dividend (0020H) into AX
    MOV BL, [0500H]     ; Load 8-bit divisor (06H) into BL
    DIV BL              ; AX / BL -> AL = Quotient (05H), AH = Remainder (02H)
    MOV [0600H], AL     ; Store quotient at 0600H
    MOV [0601H], AH     ; Store remainder at 0601H
    HLT
CODE ENDS
END START
```

### Program 3: Find the Largest Number in an Array of Bytes
```assembly
DATA SEGMENT
    ARR   DB 15H, 42H, 09H, 7EH, 33H
    COUNT EQU 05H
    MAX   DB ?
DATA ENDS

CODE SEGMENT
ASSUME CS:CODE, DS:DATA
START:
    MOV AX, DATA
    MOV DS, AX
    LEA SI, ARR         ; SI points to first element
    MOV CX, COUNT
    MOV AL, [SI]        ; Assume first element is max
    DEC CX
NEXT:
    INC SI
    CMP AL, [SI]        ; Compare AL with ARR[i]
    JAE SKIP            ; If AL >= [SI], keep AL
    MOV AL, [SI]        ; Else update AL
SKIP:
    LOOP NEXT
    MOV MAX, AL         ; Store largest value (7EH)
    HLT
CODE ENDS
END START
```

### Program 4: Sort an Array in Ascending Order (Bubble Sort)
```assembly
DATA SEGMENT
    ARR DB 45H, 12H, 78H, 05H, 23H
    N   EQU 05H
DATA ENDS

CODE SEGMENT
ASSUME CS:CODE, DS:DATA
START:
    MOV AX, DATA
    MOV DS, AX
    MOV DX, N - 1       ; Outer pass counter (N - 1 passes)
OUTER:
    MOV CX, DX          ; Inner comparison count
    LEA SI, ARR
INNER:
    MOV AL, [SI]
    CMP AL, [SI + 1]
    JBE NO_SWAP         ; Unsigned: if AL <= next, no swap
    XCHG AL, [SI + 1]
    MOV [SI], AL
NO_SWAP:
    INC SI
    LOOP INNER
    DEC DX
    JNZ OUTER
    HLT
CODE ENDS
END START
```

### Program 5: Block Memory Transfer Using String Instruction (`REP MOVSB`)
```assembly
DATA SEGMENT
    SRC DB 10H, 20H, 30H, 40H, 50H
DATA ENDS

EXTRA SEGMENT
    DST DB 5 DUP(?)
EXTRA ENDS

CODE SEGMENT
ASSUME CS:CODE, DS:DATA, ES:EXTRA
START:
    MOV AX, DATA
    MOV DS, AX
    MOV AX, EXTRA
    MOV ES, AX
    LEA SI, SRC         ; DS:SI -> Source
    LEA DI, DST         ; ES:DI -> Destination
    MOV CX, 0005H       ; 5 bytes to copy
    CLD                 ; Clear DF -> auto-increment SI & DI
    REP MOVSB           ; Copy CX bytes from DS:SI to ES:DI
    HLT
CODE ENDS
END START
```

### Program 6: Count Even and Odd Numbers in a 16-Bit Array
```assembly
DATA SEGMENT
    LIST DW 1002H, 1005H, 2008H, 3001H, 4000H
    EVEN_CNT DB 00H
    ODD_CNT  DB 00H
DATA ENDS

CODE SEGMENT
ASSUME CS:CODE, DS:DATA
START:
    MOV AX, DATA
    MOV DS, AX
    LEA SI, LIST
    MOV CX, 0005H
CHECK:
    MOV AX, [SI]
    ROR AX, 1           ; LSB moves into Carry Flag (CF)
    JC IS_ODD           ; CF = 1 -> Odd
    INC EVEN_CNT
    JMP NEXT_ITEM
IS_ODD:
    INC ODD_CNT
NEXT_ITEM:
    ADD SI, 2           ; Advance by 2 bytes (1 word)
    LOOP CHECK
    HLT
CODE ENDS
END START
```

### Program 7: Factorial of an 8-Bit Number (e.g., $5! = 120 = 0078\text{H}$)
```assembly
DATA SEGMENT
    NUM  DB 05H
    FACT DW ?
DATA ENDS

CODE SEGMENT
ASSUME CS:CODE, DS:DATA
START:
    MOV AX, DATA
    MOV DS, AX
    MOV CL, NUM
    MOV CH, 00H         ; CX = 0005H
    MOV AX, 0001H       ; Result accumulator = 1
    JCXZ DONE           ; 0! = 1
MUL_LOOP:
    MUL CX              ; DX:AX = AX * CX
    LOOP MUL_LOOP
DONE:
    MOV FACT, AX
    HLT
CODE ENDS
END START
```

### Program 8: Reverse a String and Check Palindrome
```assembly
DATA SEGMENT
    STR1 DB 'MADAM'
    LEN  EQU 05H
    REV  DB 5 DUP(?)
    IS_PAL DB 00H       ; 01H if palindrome, 00H otherwise
DATA ENDS

CODE SEGMENT
ASSUME CS:CODE, DS:DATA, ES:DATA
START:
    MOV AX, DATA
    MOV DS, AX
    MOV ES, AX
    LEA SI, STR1 + LEN - 1
    LEA DI, REV
    MOV CX, LEN
REV_LOOP:
    MOV AL, [SI]
    MOV [DI], AL
    DEC SI
    INC DI
    LOOP REV_LOOP

    ; Compare STR1 and REV using REPE CMPSB
    LEA SI, STR1
    LEA DI, REV
    MOV CX, LEN
    CLD
    REPE CMPSB
    JNZ NOT_PAL
    MOV IS_PAL, 01H
NOT_PAL:
    HLT
CODE ENDS
END START
```
