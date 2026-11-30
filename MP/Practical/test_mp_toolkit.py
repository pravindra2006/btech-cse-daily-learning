"""Unit tests for the 8085 simulator and 8086 helpers."""

import unittest

from mp_toolkit import (
    Sim8085,
    compute_8086_physical_address,
    encode_8086_mov_reg_reg,
    relocate_program,
)
from mp_web import handle_mp_api


class TestMPToolkit(unittest.TestCase):
    def test_8085_addition_with_carry(self) -> None:
        cpu = Sim8085()
        cpu.memory[0x2000] = 0xD0
        cpu.memory[0x2001] = 0x50
        prog = """
            LXI H, 2000H
            MOV A, M
            INX H
            ADD M
            MVI C, 00H
            JNC STORE
            INR C
        STORE:
            INX H
            MOV M, A
            INX H
            MOV M, C
            HLT
        """
        cpu.run(prog)
        self.assertEqual(cpu.memory[0x2002], 0x20)
        self.assertEqual(cpu.memory[0x2003], 0x01)
        self.assertEqual(cpu.flags.CY, 1)

    def test_8085_array_max(self) -> None:
        cpu = Sim8085()
        data = [0x10, 0x8F, 0x42, 0xB3, 0x21]
        cpu.memory[0x2100] = len(data)
        for i, val in enumerate(data):
            cpu.memory[0x2101 + i] = val

        prog = """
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
        cpu.run(prog)
        self.assertEqual(cpu.memory[0x2200], 0xB3)

    def test_8086_physical_address_and_relocation(self) -> None:
        res = compute_8086_physical_address(0x2000, 0x1234)
        self.assertEqual(res["physical_address"], "21234H")
        rel = relocate_program(0x2000, 0x4500, 0x1234)
        self.assertEqual(rel["new_physical"], "46234H")

    def test_8086_instruction_encoding(self) -> None:
        enc = encode_8086_mov_reg_reg("AX", "BX")
        self.assertEqual(enc["hex"], "8B C3")

    def test_mp_web_api(self) -> None:
        st, body = handle_mp_api("/api/health", {})
        self.assertEqual(st, 200)
        self.assertEqual(body["status"], "ok")

        st2, body2 = handle_mp_api(
            "/api/8085/run",
            {"program": "MVI A, 25H\nADI 10H\nHLT", "memory": {}, "watch_start": "2000H"},
        )
        self.assertEqual(st2, 200)
        self.assertEqual(body2["registers"]["A"], "35H")

        st3, body3 = handle_mp_api(
            "/api/8086/segment", {"segment": "2000H", "offset": "1234H", "new_segment": "4500H"}
        )
        self.assertEqual(st3, 200)
        self.assertEqual(body3["addressing"]["physical_address"], "21234H")

        st4, body4 = handle_mp_api("/api/8086/encode", {"dst": "AX", "src": "BX"})
        self.assertEqual(st4, 200)
        self.assertEqual(body4["hex"], "8B C3")


if __name__ == "__main__":
    unittest.main()
