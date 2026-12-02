#!/usr/bin/env python3
"""Gate de licenca: todo item do MANIFEST precisa de license e md5."""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "data" / "MANIFEST.json"

def main() -> None:
    if not MANIFEST.exists():
        print("LICENSE FAIL: data/MANIFEST.json ausente")
        sys.exit(1)
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    items = data.get("items", [])
    if not items:
        print("LICENSE FAIL: manifest sem items")
        sys.exit(1)
    bad = []
    for it in items:
        if not it.get("license"):
            bad.append(f"{it.get('id', '?')}: license ausente")
        if not it.get("md5") and not it.get("sha256"):
            bad.append(f"{it.get('id', '?')}: hash ausente")
        if it.get("license", "").lower() in {"cc-by-nc", "non-commercial", "noassertion"}:
            if it.get("payload", False):
                bad.append(f"{it.get('id', '?')}: payload restrito")
    if bad:
        print("LICENSE FAIL:")
        print("\n".join(bad[:20]))
        sys.exit(1)
    print("LICENSE OK")

if __name__ == "__main__":
    main()
