#!/usr/bin/env python3
"""Count components of the tile and of its interior, using exact coordinates."""
from bisect import bisect_left, bisect_right
from collections import defaultdict
import json
from pathlib import Path
import sys

from verify import O, cross, key, point, require, sides, sub, verify


class Components:
    def __init__(self, size):
        self.parent = list(range(size))
        self.count = size

    def root(self, i):
        while self.parent[i] != i:
            self.parent[i] = self.parent[self.parent[i]]
            i = self.parent[i]
        return i

    def join(self, i, j):
        i, j = self.root(i), self.root(j)
        if i != j:
            self.parent[i] = j
            self.count -= 1


def counts(cells):
    """Requires closed convex polygons of positive area with disjoint interiors.

    Shared open intervals connect interiors. A path in the interior can
    avoid the finite set of vertices by small detours. For the closed
    union we must also join point contacts, including a vertex that lies
    strictly inside a different cell's edge. Every contact contains a
    vertex of at least one cell as transverse crossings would overlap.
    """
    vertices = {}
    lines = defaultdict(list)
    interior, closed = Components(len(cells)), Components(len(cells))
    for i, poly in enumerate(cells):
        for a, b in sides(poly):
            closed.join(i, vertices.setdefault(a, i))
            line, x, y = key(a, b)
            lines[line].append((min(x, y), max(x, y), i, 1 if x < y else -1))

    for intervals in lines.values():
        # At most two cells can cover the same open interface.
        active = []
        for x, y, i, _ in sorted(intervals):
            active = [(z, j) for z, j in active if z > x]
            for _, j in active:
                interior.join(i, j)
                closed.join(i, j)
            active.append((y, i))

    points = sorted(vertices)
    for i, poly in enumerate(cells):
        for a, b in sides(poly):
            if b < a:
                a, b = b, a
            lo, hi = sorted((a[1], b[1]))
            direction = sub(b, a)
            for p in points[bisect_right(points, a):bisect_left(points, b)]:
                j = vertices[p]
                if closed.root(i) != closed.root(j) and lo <= p[1] <= hi:
                    if cross(direction, sub(p, a)) == O:
                        closed.join(i, j)

    # Cancel internal edges and merge consecutive intervals only if
    # they border the same interior component in the same direction.
    edges = 0
    for intervals in lines.values():
        changes = defaultdict(int)
        for x, y, i, sign in intervals:
            r = interior.root(i)
            changes[r, x] += sign
            changes[r, y] -= sign
        edges += sum(abs(n) for n in changes.values())
    require(edges % 2 == 0, "odd number of boundary endpoints")
    return interior.count, closed.count, edges // 2


def main():
    files = [Path(arg) for arg in sys.argv[1:]] or sorted(
        Path(__file__).resolve().parent.glob("[0-9]*.json"))
    require(files, "no certificates")
    print("file       interior   closed   directed boundary runs per color")
    for path in files:
        cert = json.loads(path.read_text())
        metrics = verify(cert)
        result = counts([list(map(point, p)) for p in cert["convex_cells"]])
        require(result[0] == metrics["regions_per_color"], "interior count differs")
        print(f"{path.name:10} {result[0]:8} {result[1]:8} {result[2]:8}")


if __name__ == "__main__":
    main()
