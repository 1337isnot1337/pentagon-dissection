"""Count lines directly from the strokes, without a solver or compiled code."""
from pathlib import Path
from family import support_counts
from verify import require


if __name__ == "__main__":
    for ids, expected in [((208,), (91, 96)),
                          ((168, 170, 182), (89, 94)),
                          ((168, 170, 182, 198, 208), (97, 102))]:
        files = [Path(__file__).with_name(f"{n}.json") for n in ids]
        interior, total = support_counts(files)
        require((interior, total) == expected, "catalogue count differs")
        print(f"PASS {ids} on {interior} interior lines, {total} including the sides.")
