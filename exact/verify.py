#!/usr/bin/env python3
"""Independent certificate check using only Python's standard library.

Let z = exp(2 pi i / 5), t = z + 1/z. Use the positively oriented real
basis (1,z). A point [a,b,c,d,h] means ((a+b*t)+(c+d*t)*z)/h.

The winding number of a counterclockwise convex boundary is 1 on its
interior and 0 outside. We compare directed boundary chains on every
open interval between successive endpoints on every line. If the total
chain equals the pentagon boundary, the sum of the winding numbers
equals the pentagon indicator off the finite union of edges. This gives
disjoint interiors and exact coverage, including edges by closedness.
"""
from collections import Counter, defaultdict
from dataclasses import dataclass
from fractions import Fraction as F
from functools import total_ordering
import json
from pathlib import Path
import sys


@total_ordering
@dataclass(frozen=True)
class K:
    """a + b*t where t^2 = 1 - t."""
    a: F = F(0)
    b: F = F(0)

    def __add__(self, w):
        return K(self.a + w.a, self.b + w.b)

    def __neg__(self):
        return K(-self.a, -self.b)

    def __sub__(self, w):
        return K(self.a - w.a, self.b - w.b)

    def __mul__(self, w):
        a, b, c, d = self.a, self.b, w.a, w.b
        return K(a*c+b*d, a*d+b*c-b*d)

    def __truediv__(self, w):
        a, b = w.a, w.b
        norm = a*a-a*b-b*b
        return self * K((a-b)/norm, -b/norm)

    def __lt__(self, w):
        # Test the sign of u + b sqrt(5) without computing a square root.
        x = self - w
        b = x.b
        u = 2*x.a - b
        if b == 0:
            return u < 0
        if b > 0:
            return u < 0 and u*u > 5*b*b
        return u < 0 or u*u < 5*b*b


O = K()
ONE = K(F(1))
T = K(F(0), F(1))


def require(value, why):
    if not value:
        raise ValueError(why)


def point(p):
    a, b, c, d, h = p
    require(h > 0 and all(type(x) is int for x in p), "invalid coordinate")
    return K(F(a, h), F(b, h)), K(F(c, h), F(d, h))


def add(p, w):
    return p[0]+w[0], p[1]+w[1]


def sub(p, w):
    return p[0]-w[0], p[1]-w[1]


def cross(p, w):
    return p[0]*w[1]-p[1]*w[0]


def rotate(p, steps):
    x, y = p
    for _ in range(steps % 5):
        x, y = -y, x+T*y
    return x, y


def mirror(p):
    x, y = p
    return x+T*y, -y


def sides(p):
    return zip(p, p[1:]+p[:1])


def check_convex(poly):
    require(len(poly) >= 3 and len(set(poly)) == len(poly), "repeated vertex")
    for a, b in sides(poly):
        for v in poly:
            if v != a and v != b:
                require(cross(sub(b, a), sub(v, a)) > O, "cell is not strictly convex and CCW")


def key(a, b):
    """Canonical line key and directed interval in basis coordinates."""
    dx, dy = sub(b, a)
    if dx == O:
        require(dy != O, "zero-length segment")
        return (None, a[0]), a[1], b[1]
    m = dy/dx
    return (m, a[1]-m*a[0]), a[0], b[0]


def verify(data):
    pivot = point(data["center"])
    steps = data["rotation_steps"]
    cells = [list(map(point, p)) for p in data["convex_cells"]]
    strokes = [tuple(map(point, s)) for s in data["strokes"]]
    result = analyze(cells, pivot, steps, strokes)
    require(result == data["metrics"], f"reported counts differ from {result}")
    return result


def analyze(cells, pivot, steps, strokes=None):
    """Check a four-copy tiling. A prototype table carries no stroke list."""
    require(type(steps) is int and steps in (1, 2, 3, 4), "invalid rotation")

    def image(v, copy):
        if copy >= 2:
            v = add(rotate(sub(v, pivot), steps), pivot)
        return mirror(v) if copy % 2 else v

    pent = [rotate((ONE, O), i) for i in range(5)]
    require(cells, "empty template")
    for p in cells:
        check_convex(p)

    events = defaultdict(lambda: defaultdict(Counter))

    def insert(a, b, tag):
        line, lo, hi = key(a, b)
        events[line][lo][tag] += 1
        events[line][hi][tag] -= 1

    for a, b in sides(pent):
        insert(a, b, (-1, 0))
    for j in range(4):
        for i, p in enumerate(cells):
            vertices = [image(v, j) for v in p]
            if j % 2:
                vertices.reverse()
            for a, b in sides(vertices):
                insert(a, b, (j, i))
        for i, (a, b) in enumerate(strokes or ()):
            insert(image(a, j), image(b, j), (4+j, i))

    parent = [list(range(len(cells))) for _ in range(4)]

    def root(j, i):
        while parent[j][i] != i:
            i = parent[j][i]
        return i

    count = 0
    active_lines = 0
    for table in events.values():
        current = Counter()
        previously_cut = False
        used = False
        for x in sorted(table):
            current.update(table[x])
            current = Counter({k: v for k, v in current.items() if v})
            exterior = current.get((-1, 0), 0)
            edges = [(j, i, v) for (j, i), v in current.items() if 0 <= j < 4]
            require(sum(v for _, _, v in edges) == exterior, "uncancelled edge")
            require(len(edges) <= 2 and all(abs(t[2]) == 1 for t in edges), "multiple coverage")
            cut = False
            if len(edges) == 2:
                (j, a, _), (k, b, _) = edges
                if j == k:
                    parent[j][root(j, a)] = root(j, b)
                else:
                    cut = True
            if strokes is not None:
                drawn = any(j >= 4 for j, _ in current)
                require(cut == drawn, "four stroke sets do not match interior cuts")
            count += int(cut and not previously_cut)
            previously_cut = cut
            used |= cut
        require(not current, "unclosed line sweep")
        active_lines += int(used)
    regions = [len({root(j, i) for i in range(len(cells))}) for j in range(4)]
    require(len(set(regions)) == 1, "inconsistent region counts")
    result = {"interior_segments": count, "interior_lines": active_lines,
              "convex_cells_per_color": len(cells), "regions_per_color": regions[0]}
    if strokes is not None:
        result["template_segments"] = len(strokes)
    return result


def check_replay(data, path):
    """Compare an optional construction against the certificate as oriented chains."""
    tokens = iter(map(int, Path(path).read_text().split()))

    def number():
        value = next(tokens, None)
        require(value is not None, "truncated replay")
        return value

    def read_point():
        return point([number() for _ in range(4)] + [200])

    require(number() == data["rotation_steps"], "different rotation")
    require(read_point() == point(data["center"]), "different center")
    changes = Counter()

    def update(a, b, sign):
        line, lo, hi = key(a, b)
        changes[line, lo] += sign
        changes[line, hi] -= sign

    for p in data["convex_cells"]:
        for a, b in sides(list(map(point, p))):
            update(a, b, 1)
    count = number()
    require(count > 0, "empty or invalid replay")
    for _ in range(count):
        update(read_point(), read_point(), -1)
    require(next(tokens, None) is None, "unexpected replay data")
    require(not any(changes.values()), "reconstruction and certificate differ")


def read_table(path):
    """The dtq1997 prototype format has a fixed motion and denominator 8."""
    cells = []
    for line in path.read_text().splitlines():
        row = list(map(int, line.split()))
        require(len(row) >= 12 and len(row) % 4 == 0, "invalid prototype row")
        cells.append([point(row[i:i+4]+[8]) for i in range(0, len(row), 4)])
    return cells


def check_table(data, path):
    require(data["rotation_steps"] == 2 and point(data["center"]) == (O, T/K(F(4))),
            "incompatible prototype motion")
    cells = read_table(path)
    require(cells == [list(map(point, cell)) for cell in data["convex_cells"]],
            "prototype table differs from certificate")


def check_quarters(cert):
    """Locate the turn by matching two segments of length 3/4 of a side.

    The diagrams show z at the upper right and 1 at the top. In these
    screen coordinates multiplication by z^2 turns clockwise.
    """
    top, _, right, left, shoulder = [rotate((ONE, O), i) for i in range(5)]
    pivot = point(cert["center"])

    def quarter(a, b):
        return add(a, tuple(x / K(F(4)) for x in sub(b, a)))

    def turn(a):
        return add(pivot, rotate(sub(a, pivot), cert["rotation_steps"]))

    require(turn(quarter(left, right)) == top, "first registration mark")
    require(turn(right) == quarter(shoulder, top), "second registration mark")


def main():
    if len(sys.argv) > 3:
        raise SystemExit("Use verify.py [certificate.json [replay.txt]]")
    folder = Path(__file__).resolve().parent
    paths = [Path(sys.argv[1])] if len(sys.argv) > 1 else sorted(folder.glob("[0-9]*.json"))
    require(paths, "no geometry certificates found")
    for path in paths:
        cert = json.loads(path.read_text())
        result = verify(cert)
        check_quarters(cert)
        table = path.parent / "prototypes" / (path.stem + ".txt")
        if table.exists() or len(sys.argv) == 1:
            check_table(cert, table)
        print("PASS", path.name, json.dumps(result))
        if len(sys.argv) == 3:
            check_replay(cert, sys.argv[2])
            print("PASS. The reconstructed template matches the exact certificate.")
    print("PASS. All four copies cover the regular pentagon with disjoint interiors.")
    print("PASS. Both quarter marks give the exact rotation in every checked drawing.")


if __name__ == "__main__":
    main()
