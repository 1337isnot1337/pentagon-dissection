"""Four triangular patches give the 208 to 198 exchange and a sharp 16-line example.

Use the oriented boundary chain of each union. Arithmetic is exact in the
basis (1,z) over Q(sqrt(5)). See Exchange.md for the geometric argument.
"""
from collections import Counter, defaultdict
from itertools import combinations
import json
from pathlib import Path

from verify import O, ONE, add, sub, point, key, mirror, rotate, sides, cross, require, check_convex


G = ("", "S", "R", "SR")
U = ("", "SRS", "RSR", "SRRSRS")
W = tuple(g+u for u in U for g in G)
PIVOT = point([0, 0, 0, 1, 4])
OLD = tuple(map(point, [[1, -4, 4, -2, 8], [0, -1, 1, 0, 4], [1, -2, 2, -1, 4]]))
P = point([-2, 0, 1, 0, 6])
SMALL = (P, add(P, point([2, 0, 0, 0, 300])), add(P, point([2, 0, 1, 0, 300])))


def act(word, p):
    for step in reversed(word):
        if step == "S":
            p = mirror(p)
        else:
            require(step == "R", "unknown generator")
            p = add(PIVOT, rotate(sub(p, PIVOT), 2))
    return p


def polygon(word, vs):
    row = [act(word, p) for p in vs]
    if word.count("S") % 2:
        row.reverse()
    return row


def signature(w):
    return tuple(act(w, p) for p in ((O, O), (ONE, O), (O, ONE)))


def permutation():
    sig = list(map(signature, W))
    require(len(set(sig)) == 16, "repeated map")
    perm = [sig.index(signature(w+"S")) for w in W]
    for i, j in enumerate(perm):
        require(i % 4 != j % 4 and perm[j] == i, "wrong change of color")
    print("Right multiplication by S pairs the 16 maps (one-based):",
          [(i+1, j+1) for i, j in enumerate(perm) if i < j])


def cells(tag):
    data = json.loads(Path(__file__).with_name(f"{tag}.json").read_text())
    require(point(data["center"]) == PIVOT and data["rotation_steps"] == 2,
            "unexpected placements")
    return [list(map(point, raw)) for raw in data["convex_cells"]]


def separated(p, q, strict):
    for a, b in sides(p):
        rightmost = max(cross(sub(b, a), sub(x, a)) for x in q)
        if rightmost < O or (rightmost == O and not strict):
            return True
    return False


def disjoint(seed, strict):
    copies = [polygon(w, seed) for w in W]
    for p in copies:
        check_convex(p)
    for p, q in combinations(copies, 2):
        require(separated(p, q, strict) or separated(q, p, strict), "overlap")


def insert(delta, poly, weight, skip_ordinary=False):
    for a, b in sides(poly):
        if skip_ordinary and ordinary(sub(a, b)):
            continue
        line, t, u = key(a, b)
        delta[line][t] += weight
        delta[line][u] -= weight


def change():
    disjoint(OLD, False)
    delta = defaultdict(Counter)
    for sign, tag in ((1, 208), (-1, 198)):
        for cell in cells(tag):
            insert(delta, cell, sign)
    for h in U:
        insert(delta, polygon(h, OLD), -1)
        insert(delta, polygon(h+"S", OLD), 1)
    require(all(not any(table.values()) for table in delta.values()), "nonzero boundary")
    print("PASS 208 to 198. All 16 patches have disjoint interiors."
          " The oriented boundary difference vanishes.")


def strict_inside(p, vs):
    return all(cross(sub(b, a), sub(p, a)) > O for a, b in sides(vs))


def ordinary(v):
    # Five rotations of a mirror direction, and five of a side direction.
    for d in ((ONE, O), sub((O, ONE), mirror((O, ONE)))):
        if any(cross(v, rotate(d, k)) == O for k in range(5)):
            return True
    return False


def sharp():
    original = cells(168)
    # Internal diagonals of the convex decomposition are not seams.
    delta = defaultdict(Counter)
    for cell in original:
        insert(delta, cell, 1, skip_ordinary=True)
    require(all(not any(row.values()) for row in delta.values()), "unexpected old direction")
    for h in U:
        require(any(all(strict_inside(p, cell) for p in polygon(h, SMALL)) for cell in original),
                "patch crosses a cell edge")
    disjoint(SMALL, True)
    lines = set()
    for w in W:
        a, b, c = (act(w, v) for v in SMALL)
        require(ordinary(sub(b, a)) and ordinary(sub(c, b)) and not ordinary(sub(c, a)),
                "wrong directions")
        lines.add(key(a, c)[0])
    require(len(lines) == 16, "coincident new supports")
    print("PASS small exchange in 168. The 16 isolated triangles add exactly"
          " 16 cuts in one new direction family and 32 cuts in the old directions.")


if __name__ == "__main__":
    permutation()
    change()
    sharp()
