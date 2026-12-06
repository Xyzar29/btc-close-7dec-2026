#!/usr/bin/env python3
"""Bitcoin closing-price call for 7 December 2026.

Writes one exact price call plus one sentence of concrete reasoning to
``/output/entry.txt`` (or ``$MAKEFUN_OUTPUT_DIR/entry.txt``), for the
Binance BTC/USDT daily close on 7 December 2026.

The call was set from the live market on 6 December 2026, when BTC traded
near $43,100: closes of $52,853 on 3 December, $45,500 on 4 December and
$45,028 on 5 December, a $42,000 low tested twice (4 and 6 December), and
6 December hourly highs stalling at $44,997 and $44,667. The call looks
for a bounce off that twice-tested low, back above the $44,000 shelf but
still under the stalled hourly highs.

Pure standard library; no network, no environment secrets, deterministic.
"""

import os
import sys

# The call: one exact price, one sentence of reasoning naming real levels.
CALL = (
    "Bitcoin closes at $44,362, back above the $44,000 shelf after dip "
    "buyers defended the twice-tested $42,000 low and the 6 December "
    "hourly highs stalled at $44,997 and $44,667."
)

# The gate the sealed scorer applies: 1 to 240 characters, not only
# whitespace, UTF-8 text.
MIN_LEN = 1
MAX_LEN = 240


def build_call() -> str:
    """Return the entry text, checking it against the gate first."""
    text = CALL.strip()
    if not (MIN_LEN <= len(text) <= MAX_LEN):
        raise ValueError(
            "entry text is %d characters, outside the %d-%d gate"
            % (len(text), MIN_LEN, MAX_LEN)
        )
    if not text.strip():
        raise ValueError("entry text must not be only whitespace")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry text must be exactly one sentence")
    return text


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(build_call() + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
