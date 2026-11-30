"""Microprocessor Toolkit: Mini 8085 Assembly Simulator + 8086 Addressing & Instruction Format."""

from __future__ import annotations

from dataclasses import dataclass, field


def _parse_hex(token: str) -> int:
    cleaned = token.strip().upper()
    if cleaned.endswith("H"):
        return int(cleaned[:-1], 16)
    if cleaned.startswith("0X"):
        return int(cleaned, 16)
    return int(cleaned)


@dataclass
class Flags8085:
    S: int = 0
    Z: int = 0
    AC: int = 0
    P: int = 0
    CY: int = 0

    def update_arith(self, raw_result: int, aux_carry: int | None = None) -> int:
        byte = raw_result & 0xFF
        self.CY = 1 if (raw_result < 0 or raw_result > 0xFF) else 0
        self.Z = 1 if byte == 0 else 0
        self.S = 1 if (byte & 0x80) else 0
        self.P = 1 if bin(byte).count("1") % 2 == 0 else 0
        if aux_carry is not None:
            self.AC = aux_carry
        return byte


@dataclass
class Sim8085:
    """Executes a core subset of Intel 8085 assembly instructions."""

    regs: dict[str, int] = field(
        default_factory=lambda: {"A": 0, "B": 0, "C": 0, "D": 0, "E": 0, "H": 0, "L": 0}
    )
    flags: Flags8085 = field(default_factory=Flags8085)
    memory: bytearray = field(default_factory=lambda: bytearray(65536))
    pc: int = 0
    sp: int = 0xFFFF
    halted: bool = False

    def _hl(self) -> int:
        return (self.regs["H"] << 8) | self.regs["L"]

    def _de(self) -> int:
        return (self.regs["D"] << 8) | self.regs["E"]

    def _set_pair(self, pair: str, value: int) -> None:
        val = value & 0xFFFF
        hi, lo = (val >> 8) & 0xFF, val & 0xFF
        if pair == "B":
            self.regs["B"], self.regs["C"] = hi, lo
        elif pair == "D":
            self.regs["D"], self.regs["E"] = hi, lo
        elif pair == "H":
            self.regs["H"], self.regs["L"] = hi, lo
        else:
            raise ValueError(f"Unsupported register pair: {pair}")

    def _read_op(self, op: str) -> int:
        if op == "M":
            return self.memory[self._hl()]
        return self.regs[op]

    def _write_op(self, op: str, val: int) -> None:
        byte = val & 0xFF
        if op == "M":
            self.memory[self._hl()] = byte
        else:
            self.regs[op] = byte

    def run(self, source: str, max_steps: int = 2000) -> int:
        return len(self.run_with_trace(source, max_steps=max_steps))

    def run_with_trace(self, source: str, max_steps: int = 2000) -> list[dict[str, object]]:
        instructions: list[str] = []
        labels: dict[str, int] = {}

        for raw_line in source.splitlines():
            line = raw_line.split(";", 1)[0].strip()
            if not line:
                continue
            if ":" in line:
                lbl, rest = line.split(":", 1)
                labels[lbl.strip().upper()] = len(instructions)
                line = rest.strip()
                if not line:
                    continue
            instructions.append(line)

        self.pc = 0
        self.halted = False
        trace: list[dict[str, object]] = []

        while 0 <= self.pc < len(instructions) and not self.halted:
            if len(trace) >= max_steps:
                raise RuntimeError("8085 execution limit reached (possible infinite loop).")
            pc_before = self.pc
            stmt = instructions[self.pc]
            self.pc += 1

            parts = stmt.replace(",", " ").split()
            mnem = parts[0].upper()
            args = [a.upper() for a in parts[1:]]

            if mnem == "HLT":
                self.halted = True
            elif mnem == "NOP":
                pass
            elif mnem == "MVI":
                self._write_op(args[0], _parse_hex(args[1]))
            elif mnem == "MOV":
                self._write_op(args[0], self._read_op(args[1]))
            elif mnem == "LXI":
                self._set_pair(args[0], _parse_hex(args[1]))
            elif mnem == "LDA":
                self.regs["A"] = self.memory[_parse_hex(args[0])]
            elif mnem == "STA":
                self.memory[_parse_hex(args[0])] = self.regs["A"]
            elif mnem == "STAX":
                addr = self._de() if args[0] == "D" else (self.regs["B"] << 8) | self.regs["C"]
                self.memory[addr] = self.regs["A"]
            elif mnem == "INX":
                pair = args[0]
                cur = (self.regs[pair] << 8) | self.regs[{"B": "C", "D": "E", "H": "L"}[pair]]
                self._set_pair(pair, cur + 1)
            elif mnem == "DCX":
                pair = args[0]
                cur = (self.regs[pair] << 8) | self.regs[{"B": "C", "D": "E", "H": "L"}[pair]]
                self._set_pair(pair, cur - 1)
            elif mnem == "INR":
                old = self._read_op(args[0])
                res = (old + 1) & 0xFF
                cy_saved = self.flags.CY
                self.flags.update_arith(res, aux_carry=1 if ((old & 0x0F) + 1) > 0x0F else 0)
                self.flags.CY = cy_saved
                self._write_op(args[0], res)
            elif mnem == "DCR":
                old = self._read_op(args[0])
                res = (old - 1) & 0xFF
                cy_saved = self.flags.CY
                self.flags.update_arith(res, aux_carry=0)
                self.flags.CY = cy_saved
                self._write_op(args[0], res)
            elif mnem in ("ADD", "ADI"):
                val = self._read_op(args[0]) if mnem == "ADD" else _parse_hex(args[0])
                a = self.regs["A"]
                ac = 1 if ((a & 0x0F) + (val & 0x0F)) > 0x0F else 0
                self.regs["A"] = self.flags.update_arith(a + val, aux_carry=ac)
            elif mnem in ("SUB", "SUI"):
                val = self._read_op(args[0]) if mnem == "SUB" else _parse_hex(args[0])
                self.regs["A"] = self.flags.update_arith(self.regs["A"] - val)
            elif mnem == "CMP":
                val = self._read_op(args[0])
                self.flags.update_arith(self.regs["A"] - val)
            elif mnem == "JMP":
                self.pc = labels[args[0]]
            elif mnem == "JZ" and self.flags.Z == 1:
                self.pc = labels[args[0]]
            elif mnem == "JNZ" and self.flags.Z == 0:
                self.pc = labels[args[0]]
            elif mnem == "JC" and self.flags.CY == 1:
                self.pc = labels[args[0]]
            elif mnem == "JNC" and self.flags.CY == 0:
                self.pc = labels[args[0]]

            trace.append(
                {
                    "step": len(trace) + 1,
                    "pc": pc_before,
                    "instruction": stmt,
                    "A": f"{self.regs['A']:02X}H",
                    "HL": f"{self._hl():04X}H",
                    "C": f"{self.regs['C']:02X}H",
                    "flags": {
                        "S": self.flags.S,
                        "Z": self.flags.Z,
                        "AC": self.flags.AC,
                        "P": self.flags.P,
                        "CY": self.flags.CY,
                    },
                }
            )

        return trace


# ---------------------------------------------------------------------------
# 8086 Physical Address, Relocation & Instruction Format Helpers
# ---------------------------------------------------------------------------

_REG_ENCODING_8086: dict[str, tuple[int, int]] = {
    "AL": (0b000, 0), "CL": (0b001, 0), "DL": (0b010, 0), "BL": (0b011, 0),
    "AH": (0b100, 0), "CH": (0b101, 0), "DH": (0b110, 0), "BH": (0b111, 0),
    "AX": (0b000, 1), "CX": (0b001, 1), "DX": (0b010, 1), "BX": (0b011, 1),
    "SP": (0b100, 1), "BP": (0b101, 1), "SI": (0b110, 1), "DI": (0b111, 1),
}


def compute_8086_physical_address(segment: int, offset: int) -> dict[str, str]:
    """Compute 20-bit physical address from 16-bit Segment and Offset."""
    if not (0 <= segment <= 0xFFFF and 0 <= offset <= 0xFFFF):
        raise ValueError("Segment and offset must be 16-bit values (0x0000..0xFFFF).")
    pa = ((segment << 4) + offset) & 0xFFFFF
    seg_end = min(((segment << 4) + 0xFFFF), 0xFFFFF)
    return {
        "segment": f"{segment:04X}H",
        "offset": f"{offset:04X}H",
        "physical_address": f"{pa:05X}H",
        "segment_range": f"{(segment << 4):05X}H..{seg_end:05X}H",
    }


def relocate_program(old_cs: int, new_cs: int, ip_offset: int) -> dict[str, str]:
    """Show how changing CS relocates a 8086 program while keeping IP offset fixed."""
    old_pa = compute_8086_physical_address(old_cs, ip_offset)["physical_address"]
    new_pa = compute_8086_physical_address(new_cs, ip_offset)["physical_address"]
    return {
        "offset": f"{ip_offset:04X}H",
        "old_physical": old_pa,
        "new_physical": new_pa,
    }


def encode_8086_mov_reg_reg(dst: str, src: str) -> dict[str, str]:
    """Encode 2-byte `MOV dst, src` (opcode 100010, D=1, W, MOD=11, REG=dst, R/M=src)."""
    dst_code, dst_w = _REG_ENCODING_8086[dst.upper()]
    src_code, src_w = _REG_ENCODING_8086[src.upper()]
    if dst_w != src_w:
        raise ValueError("Operand sizes must match (both 8-bit or both 16-bit).")
    opcode6 = 0b100010
    d_bit = 1
    w_bit = dst_w
    mod = 0b11
    byte1 = (opcode6 << 2) | (d_bit << 1) | w_bit
    byte2 = (mod << 6) | (dst_code << 3) | src_code
    return {
        "instruction": f"MOV {dst.upper()}, {src.upper()}",
        "hex": f"{byte1:02X} {byte2:02X}",
        "binary": f"{byte1:08b} {byte2:08b}",
        "fields": f"Opcode={opcode6:06b} D={d_bit} W={w_bit} | MOD={mod:02b} REG={dst_code:03b} R/M={src_code:03b}",
    }


def main() -> None:
    print("=== 8085 Array Maximum Simulation ===")
    cpu = Sim8085()
    values = [0x14, 0x7A, 0x39, 0xC2, 0x55]
    cpu.memory[0x2100] = len(values)
    for idx, v in enumerate(values):
        cpu.memory[0x2101 + idx] = v

    program = """
        LXI H, 2100H
        MOV C, M
        INX H
        MOV A, M
        DCR C
        JZ DONE
    LOOP:
        INX H
        CMP M
        JNC SKIP
        MOV A, M
    SKIP:
        DCR C
        JNZ LOOP
    DONE:
        STA 2200H
        HLT
    """
    steps = cpu.run(program)
    print(f"Array: {[f'{x:02X}H' for x in values]} -> Max at 2200H = {cpu.memory[0x2200]:02X}H (steps={steps})")

    print("\n=== 8086 Physical Address & Relocation ===")
    print("CS:IP = 2000H:1234H ->", compute_8086_physical_address(0x2000, 0x1234))
    print("Relocate CS 2000H -> 4500H:", relocate_program(0x2000, 0x4500, 0x1234))

    print("\n=== 8086 Instruction Encoding ===")
    print(encode_8086_mov_reg_reg("AX", "BX"))


if __name__ == "__main__":
    main()
