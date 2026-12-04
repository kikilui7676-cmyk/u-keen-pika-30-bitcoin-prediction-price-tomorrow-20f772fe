"""Bitcoin price forecast for the close of 6 Dec 2026.

Writes one short forecast text to $MAKEFUN_OUTPUT_DIR/entry.txt.
The call: $55,300 — a bounce to the 38.2% retracement of the
$61,701 -> $51,289 weekly drop ($55,266), driven by dip-buying and
short-covering after a 16% weekly selloff. Invalidated by a close
below the $51,289 weekly low, in which case $48,000 is next.
"""

import os

ENTRY = (
    "Bitcoin closes 6 Dec at $55,300. A 16% weekly selloff to $51,289 "
    "leaves it oversold: dip-buying plus short-covering lift it to the "
    "38.2% retracement of the $61,701-$51,289 drop, $55,266. Wrong if "
    "it closes below $51,289 - then $48,000 is next."
)
# Forecast arithmetic (verified 4 Dec 2026, CoinGecko spot $51,792):
# weekly drop $61,701 - $51,289 = $10,412; 38.2% retracement is
# $51,289 + 0.382 * $10,412 = $55,266, rounded to the $55,300 call.
# 23.6% = $53,746 and 50% = $56,495 bracket the neighbouring scenarios.


def main() -> None:
    # Gate (competition rules): entry.txt must be UTF-8 text of
    # 1 to 280 characters, not only white space.
    text = ENTRY.encode("utf-8").decode("utf-8")
    assert 1 <= len(text) <= 280, f"entry length {len(text)} out of gate"
    assert text.strip(), "entry must not be only white space"
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
