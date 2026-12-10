"""BTC Tomorrow: The Sharpest One-Line Call.

Writes one exact BTC/USD closing-price call for Friday 11 December 2026
plus the single catalyst behind it, to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback /output/entry.txt). Grounded 2026-12-10: BTC ~$50,100 after
reclaiming $50k post-FOMC; resistance $50,680, on-chain realised price
$51,570. Catalyst: the preliminary University of Michigan December
consumer-sentiment print, 10:00 ET Friday 11 Dec 2026, with its one-year
inflation-expectations reading.
"""

import os

ENTRY = (
    "Bitcoin closes Friday at $51,240 as the 10:00 ET Michigan sentiment "
    "print cools one-year inflation expectations and shorts cover into "
    "the $50,680 breakout."
)


def main() -> None:
    line = ENTRY.strip()
    assert 1 <= len(line) <= 160, f"entry must be 1-160 chars, got {len(line)}"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert line.count(".") == 1 and line.endswith("."), (
        "entry must be a single sentence ending in a full stop"
    )
    assert "$51,240" in line and "Michigan" in line
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    # Round-trip check: what the grader reads must be exactly the line.
    with open(path, encoding="utf-8") as f:
        assert f.read() == line, "written entry does not round-trip"
    print(f"wrote {path} ({len(line)} chars)")


if __name__ == "__main__":
    main()
