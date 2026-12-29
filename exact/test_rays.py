"""Test the ray constraints on the actual tile, and reject bad proof traces."""
from functools import cache
from itertools import groupby
import json
from pathlib import Path

from rays import (CASES, D, Problem, S, U, cross, hints, instance, inverse,
                  location, rup, sign, status, sub)
from verify import require


def convert(row):
    *nums, h = row
    require(D % h == 0, "vertex cannot be scaled")
    return tuple(x*(D//h) for x in nums)


def read_cells(filename="168.json"):
    table = json.loads(Path(__file__).with_name(filename).read_text())
    for poly in table["convex_cells"]:
        vs = list(map(convert, poly))
        yield [(x, sub(y, x)) for x, y in zip(vs, vs[1:]+vs[:1])]


def drawn_rays(filename):
    table = json.loads(Path(__file__).with_name(filename).read_text())
    spans = {}
    for stroke in table["strokes"]:
        a, b = map(convert, stroke)
        k, = (j for j in range(10) if not sign(cross(sub(b, a), U[j])))
        line, (x, _) = location((a, k))
        y = location((b, k))[1][0]
        if sign(sub(x, y)) > 0:
            x, y = y, x
        spans.setdefault(line, []).append((x, y))

    def drawn(ray):
        line, (q, forward) = location(ray)
        for lo, hi in spans.get(line, []):
            a, b = sign(sub(q, lo)), sign(sub(hi, q))
            if not forward:
                a, b = b, a
            if a >= 0 and b > 0:
                return True
        return False

    return drawn


def geometry(filename):
    cells = list(read_cells(filename))
    drawn = drawn_rays(filename)

    @cache
    def candidates(p):
        # For every cell containing p, cache just the edges passing through p.
        possible = []
        for cell in cells:
            touch = []
            for a, edge in cell:
                t = sign(cross(edge, sub(p, a)))
                if t < 0:
                    break
                if t == 0:
                    touch.append(edge)
            else:
                possible.append(touch)
        return possible

    @cache
    def inside(ray, s):
        p, k = ray
        return any(all((sign(cross(u, U[k])) or
                        (-1)**s * sign(cross(u, U[(k+5) % 20]))) > 0
                       for u in touch) for touch in candidates(p))

    def label(ray, s):
        members = [inside(ray, s), inside(S(ray), 1-s),
                   inside(inverse(ray), s), inside(inverse(S(ray)), 1-s)]
        require(sum(members) == ((status(ray) >> s) & 1), "wrong covering count")
        return members.index(True) if any(members) else None

    return inside, label, drawn


def sample(filename="168.json"):
    inside, label, drawn = geometry(filename)
    for case, (odd, n, depth, lower) in CASES.items():
        p = Problem(odd, n, depth)
        if case.startswith("pen-"):
            p.template()
        truth = {p.off: False}
        for ray in p.sites:
            a, b = label(ray, 0), label(ray, 1)
            if a is not None and b is not None:
                v = p.names["cut", min(ray, S(ray))]
                require(truth.setdefault(v, a != b) == (a != b), "mirror mismatch")
        for key, v in p.names.items():
            if key and key[0] == "tile":
                truth[v] = inside(*key[1:])
            if key and key[0] == "pen":
                truth[v] = drawn(key[1])
        cost = sum(x for w in p.runs for x, _ in groupby(truth[i] for i in w))
        weights, divisor = p.weights()
        for key, v in p.names.items():
            if key and key[0] == "start":
                _, first, second = key
                truth[v] = not truth[first] and truth[second]
        require(all(any(truth[abs(v)] == (v > 0) for v in c) for c in p.clauses),
                "failed a clause")
        require(cost == divisor*sum(w*truth[v] for v, w in weights.items()),
                "weighted count differs from direct count")
        require(cost >= lower, "lower bound exceeds feasible count")
        print(f"{filename}, {case}: all coverage and start clauses satisfied, {cost} visible runs")


def reject_invalid():
    f = [[1, 2], [-1, 2], [-1, -2], [1, -2]]
    require(rup.check(2, f, ["1 0", "0"]) == 2, "valid proof failed")
    a, b = "5 1 0 1 4 0", "6 0 5 2 3 0"
    require(hints.check(2, f, [a, b]) == 2, "valid hints failed")
    for rows in ([], [a], [b], [a, b, b], ["5 0 5 0"], ["5 1 0 1 2 0", b],
                 ["5 0 1 3 0"], [a, "6 0 5 2 3 1 0"], [a, "6 0 5 2 0"],
                 ["5 3 0 1 3 0", b], [a, "6 0 5 -2 3 0"], [a, "6 0"]):
        try:
            hints.check(2, f, rows)
        except ValueError:
            continue
        raise ValueError("accepted invalid hints")
    for rows in [[], ["0"], ["1 0"], ["3 0", "0"], ["1", "0"], ["1 0", "0", "0"]]:
        try:
            rup.check(2, f, rows)
        except ValueError:
            continue
        raise ValueError("accepted a broken proof")
    for case in CASES:
        p = instance(case)
        try:
            rup.check(len(p.names), p.clauses, ["0"])
        except ValueError:
            continue
        raise ValueError("accepted a spurious one-step proof")
    print("Rejected all invalid proofs.")


if __name__ == "__main__":
    sample()
    sample("182.json")
    reject_invalid()
