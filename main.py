"""Bitcoin close forecast for 6 Dec 2026.

Writes the single winning prediction line to $MAKEFUN_OUTPUT_DIR/entry.txt.
The line is assembled from three parts: the call, the mechanism, and the
falsification condition. No trailing newline: the entry is the line itself,
and the graded hash is taken over exactly these bytes.
"""

import os

CALL = "Bitcoin closes 6 Dec at $55,300. A 16% weekly selloff to $51,289 leaves it oversold:"
MECHANISM = " dip-buying plus short-covering lift it to the 38.2% retracement of the $61,701-$51,289 drop, $55,266."
FALSIFICATION = " Wrong if it closes below $51,289 - then $48,000 is next."


def build_entry() -> str:
    entry = CALL + MECHANISM + FALSIFICATION
    # The call, the level and the invalidation price must all survive assembly.
    for token in ("$55,300", "$55,266", "$51,289", "$48,000"):
        assert token in entry, f"missing token {token}"
    return entry


def main() -> None:
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    entry = build_entry()
    assert entry, "entry must not be empty"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(entry)


if __name__ == "__main__":
    main()
