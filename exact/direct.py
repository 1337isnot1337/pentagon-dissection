#!/usr/bin/env python3
"""Check the 51-stroke alternative and count components of each flat stencil.

Only the outline rule changes. Every original stroke remains in the interior.
A transformed copy of one stroke is allowed to lie on a pentagon edge.
"""
import json
from pathlib import Path

from minimum import interval, minimum, options
from tracing import groups, union
from verify import O, ONE, add, mirror, point, require, rotate, sides, sub, verify


def pairs(doc):
    return [tuple(map(point, stroke)) for stroke in doc["strokes"]]


def check(data, alt):
    verify(data)
    pivot = point(data["center"])
    exterior = list(sides([rotate((ONE, O), j) for j in range(5)]))
    border = {interval(a, b)[0] for a, b in exterior}

    def turn(v):
        return add(rotate(sub(v, pivot), data["rotation_steps"]), pivot)

    def all_copies(lines):
        combined = list(exterior)
        for a, b in lines:
            for u, v in ((a, b), (turn(a), turn(b))):
                combined.extend([(u, v), (mirror(u), mirror(v))])
        return union(combined)

    lines = pairs(alt)
    require(all(interval(a, b)[0] not in border for a, b in lines),
            "the first placement must use interior strokes")
    overlaps = [i for i, (a, b) in enumerate(lines)
                if interval(turn(a), turn(b))[0] in border]
    require(len(overlaps) == 1, "expected one stroke to rotate onto a side")
    require(all_copies(lines) == all_copies(pairs(data)), "wrong interior drawing")
    _, rows = options(data, True)
    require(minimum(rows) == len(lines), "nonminimal outline variant")
    return overlaps[0]


if __name__ == "__main__":
    folder = Path(__file__).resolve().parent
    for f in sorted(folder.glob("[0-9]*.json")):
        doc = json.loads(f.read_text())
        verify(doc)
        lines = pairs(doc)
        print(f.name, len(lines), "strokes in", len(set(groups(lines))), "groups")
    alternative = json.loads((folder / "direct51.json").read_text())
    cert = json.loads((folder / (alternative["layout"] + ".json")).read_text())
    i = check(cert, alternative)
    print("PASS. Minimum with outline allowed", len(pairs(alternative)))
    print("Stroke", i + 1, "rotates onto the outline.")
