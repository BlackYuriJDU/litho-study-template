#!/usr/bin/env python3
"""Gate de privacidade: falha se achar PII/segredo obvio no repo."""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
SKIP = {".git", "node_modules", "__pycache__", ".pytest_cache"}
PATTERNS = [
    (re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"), "email"),
    (re.compile(r"\b\d{3}\.?\d{3}\.?\d{3}-?\d{2}\b"), "cpf"),
    (re.compile(r"\b(?:\+55\s?)?\(?\d{2}\)?\s?9?\d{4}-?\d{4}\b"), "telefone"),
    (re.compile(r"(?i)(api[_-]?key|secret|token|password)\s*[:=]\s*['\"][^'\"]{8,}"), "segredo"),
]
ALLOW = {"PRIVACY.md", "README.md"}

def main() -> None:
    bad = []
    for p in ROOT.rglob("*"):
        if not p.is_file() or any(part in SKIP for part in p.parts):
            continue
        if p.name in ALLOW or p.suffix in {".png", ".jpg", ".pdf", ".zip", ".gz"}:
            continue
        try:
            text = p.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        for rx, label in PATTERNS:
            if rx.search(text):
                bad.append(f"{p.relative_to(ROOT)}: {label}")
    if bad:
        print("PRIVACY FAIL:")
        print("\n".join(bad[:20]))
        sys.exit(1)
    print("PRIVACY OK")

if __name__ == "__main__":
    main()
