#!/usr/bin/env python3
"""make.fun entry: Bitcoin Price Call — one number, one case.

Writes a single short BTC/USD forecast for 21:00 WIB (14:00 UTC)
on 5 December 2026 to /output/entry.txt. Deterministic, stdlib only,
no network: the forecast text is fixed in this file.
"""

import os

ENTRY = (
    "BTC $54,000 at 21:00 WIB (14:00 UTC) 5 Dec 2026. After the 3 Dec "
    "quantum crash to $50,855 (-11.5%, $2.64B liquidated), BTC oversold "
    "at $52,500; the bounce reclaims a third of the drop to $59,500, "
    "stalling at $54,000 under $55,000 resistance. Invalid if BTC breaks "
    "below $50,855."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry length {len(text)} out of range"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
