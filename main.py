"""Emit a fixed BTC/USD forecast for 21:00 WIB on 5 December 2026."""

import os
from pathlib import Path


FORECAST = "BTC/USD $54,211 at 21:00 WIB (14:00 UTC), 5 December 2026: a $1.9B quantum-fear long flush favors relief; 67,848 BTC inflows cap it at $50,855 + 38.2% of the $8,785 drop after a $53,000 reclaim. Losing the twice-held low voids the call."

output_directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_directory.mkdir(parents=True, exist_ok=True)
output_path = output_directory / "entry.txt"
output_path.write_text(FORECAST + "\n", encoding="utf-8")

written_text = output_path.read_text(encoding="utf-8")
assert written_text == FORECAST + "\n"
assert 1 <= len(written_text[:-1]) <= 280 and written_text[:-1].strip()
