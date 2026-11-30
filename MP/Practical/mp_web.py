"""Stdlib Web Server & JSON API for the 8085/8086 Microprocessor Lab."""

from __future__ import annotations

import argparse
import json
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any

from mp_toolkit import (
    Sim8085,
    _parse_hex,
    compute_8086_physical_address,
    encode_8086_mov_reg_reg,
    relocate_program,
)

WEB_DIR = Path(__file__).resolve().parent / "web"


def handle_mp_api(path: str, payload: dict[str, Any]) -> tuple[int, dict[str, Any]]:
    """Route JSON API calls to the 8085 simulator and 8086 helpers."""
    try:
        if path == "/api/health":
            return 200, {"status": "ok", "service": "MP-Lab-8085-8086"}

        if path == "/api/8085/run":
            source = str(payload.get("program", ""))
            mem_init = payload.get("memory", {})
            watch_start = _parse_hex(str(payload.get("watch_start", "2100H")))
            watch_len = max(1, min(int(payload.get("watch_len", 16)), 64))

            cpu = Sim8085()
            for addr_str, val_str in dict(mem_init).items():
                addr = _parse_hex(str(addr_str)) & 0xFFFF
                val = _parse_hex(str(val_str)) & 0xFF
                cpu.memory[addr] = val

            trace = cpu.run_with_trace(source)
            mem_dump = [
                {"addr": f"{(watch_start + i) & 0xFFFF:04X}H", "val": f"{cpu.memory[(watch_start + i) & 0xFFFF]:02X}H"}
                for i in range(watch_len)
            ]
            return 200, {
                "steps": len(trace),
                "halted": cpu.halted,
                "registers": {k: f"{v:02X}H" for k, v in cpu.regs.items()},
                "pc": f"{cpu.pc:04X}H",
                "sp": f"{cpu.sp:04X}H",
                "flags": {
                    "S": cpu.flags.S,
                    "Z": cpu.flags.Z,
                    "AC": cpu.flags.AC,
                    "P": cpu.flags.P,
                    "CY": cpu.flags.CY,
                },
                "memory_dump": mem_dump,
                "trace": trace[:60],
            }

        if path == "/api/8086/segment":
            seg = _parse_hex(str(payload.get("segment", "2000H")))
            off = _parse_hex(str(payload.get("offset", "1234H")))
            new_seg = _parse_hex(str(payload.get("new_segment", "4500H")))
            pa_info = compute_8086_physical_address(seg, off)
            reloc = relocate_program(seg, new_seg, off)
            return 200, {"addressing": pa_info, "relocation": reloc}

        if path == "/api/8086/encode":
            dst = str(payload.get("dst", "AX"))
            src = str(payload.get("src", "BX"))
            return 200, encode_8086_mov_reg_reg(dst, src)

        return 404, {"error": f"Unknown API endpoint: {path}"}
    except Exception as exc:  # noqa: BLE001
        return 400, {"error": str(exc)}


class MPWebHandler(BaseHTTPRequestHandler):
    def log_message(self, format: str, *args: object) -> None:  # noqa: A002
        return

    def _send_json(self, status: int, data: dict[str, Any]) -> None:
        body = json.dumps(data).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:  # noqa: N802
        if self.path == "/api/health":
            status, data = handle_mp_api("/api/health", {})
            self._send_json(status, data)
            return
        if self.path in ("/", "/index.html"):
            index_file = WEB_DIR / "index.html"
            if not index_file.exists():
                self.send_error(HTTPStatus.NOT_FOUND, "web/index.html missing")
                return
            html = index_file.read_bytes()
            self.send_response(HTTPStatus.OK)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(html)))
            self.end_headers()
            self.wfile.write(html)
            return
        self.send_error(HTTPStatus.NOT_FOUND, "Not Found")

    def do_POST(self) -> None:  # noqa: N802
        length = int(self.headers.get("Content-Length", "0"))
        raw = self.rfile.read(length) if length > 0 else b"{}"
        try:
            payload = json.loads(raw.decode("utf-8"))
        except json.JSONDecodeError:
            self._send_json(400, {"error": "Invalid JSON body"})
            return
        status, data = handle_mp_api(self.path, payload)
        self._send_json(status, data)


def run_server(host: str = "127.0.0.1", port: int = 8766) -> None:
    server = ThreadingHTTPServer((host, port), MPWebHandler)
    print(f"8085/8086 Microprocessor Lab running at http://{host}:{port}")
    server.serve_forever()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="8085/8086 Microprocessor Web Lab")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8766)
    args = parser.parse_args()
    run_server(args.host, args.port)
