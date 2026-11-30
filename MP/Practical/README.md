# Microprocessor Toolkit (`MP/Practical`)

Python utilities and tests for Unit 1 (8085) and Unit 2 (8086):
- `mp_toolkit.py`:
  - `Sim8085`: runs core 8085 instructions (`MOV`, `MVI`, `LXI`, `LDA`, `STA`, `ADD`, `SUB`, `CMP`, `INR`, `DCR`, `JMP`, `JZ`, `JNZ`, `JC`, `JNC`, `HLT`) with 64 KB memory and `S/Z/AC/P/CY` flags.
  - `compute_8086_physical_address()` & `relocate_program()`: 20-bit `Segment << 4 + Offset` calculation and segment relocation check.
  - `encode_8086_mov_reg_reg()`: generates the 2-byte `Opcode | D | W | MOD | REG | R/M` machine encoding.

- `mp_web.py` + `web/index.html`: local interactive web lab (`http://localhost:8766`) for running 8085 assembly with live register/flag/memory traces and exploring 8086 BIU/EU, segmentation, instruction encoding, and 40-pin Min/Max modes.

```bash
python3 mp_web.py
python3 mp_toolkit.py
python3 -m unittest test_mp_toolkit.py -v
```
