#!/usr/bin/env python3
"""Entry for make.fun 'One Line for 2027: Bitcoin and AI'.

Writes one line to entry.txt (gate: UTF-8, 1-200 chars).
"""
import os

ENTRY = (
    "By the end of 2027, Bitcoin holds above $150,000 while AI agents settle "
    "a third of on-chain trades \u2014 and the first agent-run fund quietly beats "
    "the average human trader."
)


def validate(text: str) -> None:
    """Gate check: non-blank UTF-8 text of at most 200 characters."""
    assert text.strip() and len(text) <= 200, f"gate: {len(text)} chars"


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        path = os.path.join(os.getcwd(), "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
