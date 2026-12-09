#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins (make.fun).

Writes one sharp ETH call for the next trading day to /output/entry.txt:
a direction, one specific checkable catalyst, and one exact invalidation
price. The call is built from named parts and self-checked against the
judge brief before it is written. No network, no arguments, deterministic.
"""

import os
import re

# --- the call, as named parts (judge brief: direction + ONE catalyst +
# --- one exact invalidation price, committed to one direction) ---
DIRECTION = "rallies"  # up
CATALYST = (
    "the Fed hikes 25bp exactly as priced and Warsh's dot plot "
    "signals no more 2027 hikes"
)
INVALIDATION_USD = 1407  # the 8 Dec low: a trade below it kills the call

# Basis, checked 9 Dec 2026 ~07:20 WIB: ETH ~$1,433 (24h range $1,406-$1,467;
# Dec 8 low $1,407, high $1,467; -14% in 7 days). FOMC decision today
# 9 Dec 2:00pm ET: a 25bp hike to 4.00-4.25% is ~95% priced in, so the
# market-moving part is the dot plot + Chair Warsh's 2:30pm ET presser.
# A dovish plot (no more 2027 hikes) is the relief trigger.
CALL = (
    f"ETH {DIRECTION} tomorrow: {CATALYST}. "
    f"Call dead if ETH trades below ${INVALIDATION_USD:,}."
)


def check_call(text: str) -> None:
    """The entry must satisfy the judge brief before it is written."""
    if not 1 <= len(text) <= 240:
        raise SystemExit(f"entry is {len(text)} chars, must be 1-240")
    if not 1 <= text.count(".") <= 2:
        raise SystemExit("entry must be 1-2 sentences")
    prices = re.findall(r"\$\d[\d,]*", text)
    if len(prices) != 1:
        raise SystemExit(f"entry must name exactly one price, got {prices}")
    if DIRECTION not in text or CATALYST.split(" and ")[0] not in text:
        raise SystemExit("entry must state its direction and catalyst")


def main() -> None:
    text = CALL.strip()
    check_call(text)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
