#!/usr/bin/env python3
"""Check the 151-interior cat-state tile with the local arithmetic and counts.

Supply the external JSON on disk. Only its convex coordinates are used.
See Connected.md for the source, version, authorship and file digest.
"""
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import sys

from connected import CENTER
from topology import counts
from verify import K, O, add, analyze, cross, mirror, require, rotate, sub

DIGEST = "d70e054abd2bff98e29e80e8b7227e9b512eaae8fe6db606c63fdb5d9ff3f665"


def scalar(pair):
    # phi = 1 + tau. Both tables use the oblique basis (1,z).
    a, b = map(Fraction, pair)
    return K(a+b, b)


def cell(row):
    poly = [tuple(map(scalar, p)) for p in row]
    # Allow subdivision points on a straight edge, but no backtracking.
    while len(poly) > 2:
        for i, p in enumerate(poly):
            a, b = poly[i-1], poly[(i+1) % len(poly)]
            if cross(sub(a, p), sub(b, p)) == O:
                require(min(a, b) < p < max(a, b), "backtracking edge")
                del poly[i]
                break
        else:
            break
    require(len(poly) >= 3, "degenerate cell")
    if cross(sub(poly[1], poly[0]), sub(poly[2], poly[0])) < O:
        poly.reverse()

    # Choose the copy that has our standard position. Reflection reverses winding.
    return [add(rotate(sub(mirror(w), CENTER), -2), CENTER) for w in poly[::-1]]


def main(path):
    raw = Path(path).read_bytes()
    require(sha256(raw).hexdigest() == DIGEST, "expected the pinned cat-state file")
    cells = list(map(cell, json.loads(raw)["convex_pieces_Q_phi"]))
    stats = analyze(cells, CENTER, 2)
    topology = counts(cells)
    require(stats == {"interior_segments": 619, "interior_lines": 163,
                      "convex_cells_per_color": 289, "regions_per_color": 151},
            "unexpected geometry")
    require(topology == (151, 1, 608), "unexpected topology")
    print("PASS cat-state, 619 cuts on 163 lines, 289 supplied cells, "
          "151 interiors, one closed component and 608 boundary runs.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Supply the path to beta0_1_certificate_q_sqrt5.json")
    main(sys.argv[1])
