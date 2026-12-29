#!/usr/bin/env python3
"""Prove minimal direct stroke counts for fixed layouts and fixed motions.

The five exterior sides cost nothing, but a template cannot draw over them.
All four copies of each entire stroke must lie on interior seams.
This proof makes no assertion about other layouts or other isometries.
"""
from collections import defaultdict
from functools import lru_cache
import json
from pathlib import Path
import sys

from verify import add, key, mirror, point, require, rotate, sub, verify


def interval(a, b):
    line, x, y = key(a, b)
    return line, min(x, y), max(x, y)


def lift(line, x):
    m, h = line
    return (h, x) if m is None else (x, m*x+h)


def merge(intervals):
    result = []
    for a, b in sorted(intervals):
        if result and a <= result[-1][1]:
            result[-1] = result[-1][0], max(b, result[-1][1])
        else:
            result.append((a, b))
    return result


def options(data, outline=False, segments=None):
    """Reduce all possible continuous strokes to a finite covering problem."""
    pivot = point(data["center"])
    steps = data["rotation_steps"]

    def turn(v, k):
        return add(rotate(sub(v, pivot), k*steps), pivot)

    def copies(a, b):
        for x, y in [(a, b), (turn(a, 1), turn(b, 1))]:
            yield interval(x, y)
            yield interval(mirror(x), mirror(y))

    # verify() has already proved this set E is exactly the internal cut locus.
    raw = defaultdict(list)
    for stroke in data["strokes"]:
        for line, lo, hi in copies(*map(point, stroke)):
            raw[line].append((lo, hi))
    seams = {k: merge(v) for k, v in raw.items()}

    allowed = dict(seams)
    if outline:
        from verify import O, ONE, sides
        for a, b in sides([rotate((ONE, O), i) for i in range(5)]):
            l, x, y = interval(a, b)
            require(l not in allowed, "interior seam on exterior side")
            allowed[l] = [(x, y)]

    # E is mirror-symmetric. A stroke is legal iff it lies in E and R^-1 E.
    # On any supporting line it can be extended to the entire common run.
    candidates = []
    for line, runs in allowed.items():
        for a, b in runs:
            out, p, q = interval(turn(lift(line, a), 1), turn(lift(line, b), 1))
            for x, y in allowed.get(out, []):
                l, r = max(p, x), min(q, y)
                if l < r:
                    candidates.append((turn(lift(out, l), -1), turn(lift(out, r), -1)))

    # The no-retracing proof subdivides the legal runs at their crossings.
    if segments is not None:
        candidates = segments

    # Between consecutive endpoints the available strokes are constant.
    spans = defaultdict(list)
    for i, stroke in enumerate(candidates):
        for line, x, y in copies(*stroke):
            spans[line].append((x, y, i))
    rows = set()
    for line, runs in seams.items():
        items = spans[line]
        for a, b in runs:
            pts = sorted({a, b} | {v for x, y, _ in items for v in (x, y) if a < v < b})
            for l, r in zip(pts, pts[1:]):
                ids = {i for x, y, i in items if x <= l and r <= y}
                require(ids, "uncoverable seam")
                rows.add(sum(1 << i for i in ids))
    return candidates, tuple(sorted(rows))


def constraints(data):
    candidates, rows = options(data)
    return len(candidates), rows


def bits(n):
    while n:
        v = n & -n
        yield v
        n ^= v


@lru_cache(maxsize=None)
def minimum(rows):
    """Minimum hitting set. Rows are nonempty bit masks of candidate strokes."""
    if not rows:
        return 0

    # A row containing another row imposes no further condition.
    req = []
    for r in sorted(rows, key=int.bit_count):
        if not any(r & a == a for a in req):
            req.append(r)
    required = 0
    for r in req:
        if r.bit_count() == 1:
            required |= r
    if required:
        rest = tuple(sorted(r for r in req if not r & required))
        return required.bit_count() + minimum(rest)

    # A stroke can be discarded if another covers every row that it covers.
    by_column = defaultdict(int)
    for i, r in enumerate(req):
        for j in bits(r):
            by_column[j] |= 1 << i
    keep = mask = 0
    maximal = []
    for j, support in sorted(by_column.items(), key=lambda x: -x[1].bit_count()):
        mask |= j
        if not any(support & k == support for k in maximal):
            maximal.append(support)
            keep |= j
    if keep != mask:
        return minimum(tuple(sorted({r & keep for r in req})))

    # Independent components can be minimized separately.
    component = req[0]
    while True:
        old = component
        for r in req:
            if r & component:
                component |= r
        if component == old:
            break
    if component != mask:
        return (minimum(tuple(sorted(r for r in req if r & component))) +
                minimum(tuple(sorted(r for r in req if not r & component))))

    # Every solution must include at least one bit of the first row.
    return 1 + min(minimum(tuple(sorted(r for r in req if not r & j)))
                   for j in bits(req[0]))


def main():
    folder = Path(__file__).resolve().parent
    files = [Path(v) for v in sys.argv[1:]] or sorted(folder.glob("[0-9]*.json"))
    require(files, "no geometry certificates found")
    for path in files:
        cert = json.loads(path.read_text())
        metrics = verify(cert)
        size, rows = constraints(cert)
        optimum = minimum(rows)
        require(optimum == metrics["template_segments"], f"true optimum is {optimum}")
        print(f"PASS {path.name}   {size} possible maximal strokes, minimum {optimum}")
        minimum.cache_clear()
    print("These minima apply to the given seams and four motions only.")


if __name__ == "__main__":
    main()
