#!/usr/bin/env python3
"""Gate de preflight: falha se o JSON nao tiver os campos/minimos da classe T."""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
PREFLIGHT = ROOT / "preflight.json"

MIN_KNOWLEDGE = {
    "T0": 4, "T1": 3, "T2": 4, "T3": 5, "T4": 4,
    "T5": 4, "T6": 3, "T7": 3, "T8": 4,
}
MIN_MCP = {"T0": 3, "T1": 3, "T2": 3, "T3": 3, "T4": 2,
           "T5": 4, "T6": 0, "T7": 0, "T8": 2}

def fail(msg: str) -> None:
    print(f"PREFLIGHT FAIL: {msg}")
    sys.exit(1)

def main() -> None:
    if not PREFLIGHT.exists():
        fail("preflight.json ausente")
    try:
        pf = json.loads(PREFLIGHT.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        fail(f"json invalido: {e}")

    cls = pf.get("task_class")
    if cls not in MIN_KNOWLEDGE:
        fail(f"task_class invalida: {cls}")
    if pf.get("gate") != "pass":
        fail("gate != pass")
    if pf.get("local_execution") != "none":
        fail("local_execution != none")
    if not pf.get("task_card_read", {}).get("hash"):
        fail("task_card_read sem hash")

    kr = pf.get("knowledge_read", [])
    if len(kr) < MIN_KNOWLEDGE[cls]:
        fail(f"knowledge_read {len(kr)} < {MIN_KNOWLEDGE[cls]}")
    for item in kr:
        if not item.get("hash") or not item.get("note"):
            fail(f"card sem hash/note: {item.get('path')}")

    mcp = pf.get("mcp_calls", [])
    if len(mcp) < MIN_MCP[cls]:
        fail(f"mcp_calls {len(mcp)} < {MIN_MCP[cls]}")

    for src in pf.get("sources", []):
        if src.get("read") == "snippet" and cls in {"T1", "T3", "T4", "T5"}:
            fail(f"fonte snippet em claim material: {src.get('id')}")
        if not src.get("note"):
            fail(f"fonte sem note: {src.get('id')}")

    lic = pf.get("license_check", {})
    if lic.get("status") == "blocked":
        fail("license_check blocked")

    print("PREFLIGHT OK")

if __name__ == "__main__":
    main()
