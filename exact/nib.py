"""Count both seams and the strokes that produce them in a single new family."""
from collections import Counter
from math import gcd
from pathlib import Path
import sys

import hints
from facing import Facing, runs
from gaps import between
from rays import R, S, inverse, mul, status, sub, turn
from residues import residue
from verify import require


def mirror(u):
    x, k = u
    return S((x, (k+1) % 20))


def candidates(u):
    for v in (u, mirror(u), inverse(u), inverse(mirror(u))):
        # Every such point lies off the pentagon boundary. The arbitrary
        # choice of the lower bank for the inside test then has no effect.
        require(residue(v[0]) == residue(R(v)[0]) == 2, "wrong side label")
        if status(v) == 3 and status(R(v)) == 3:
            yield v


def direction(v, k):
    """Rotate the line into sector 0 modulo a half-turn. Return B/A for A+Bz."""
    require(k % 2 == 0, "need an even sector")
    a, b, c, d = turn(v, -3*(k//2))
    conjugate = a-b, -b
    norm, zero = mul((a, b), conjugate)
    i, j = mul((c, d), conjugate)
    require(zero == 0 and norm != 0 and (i or j), "unexpected grid direction")
    g = gcd(norm, i, j)*(1 if norm > 0 else -1)
    return i//g, j//g, norm//g


class Pen(Facing):
    def count(self, markers, pen):
        points = sorted({p for p, _ in markers})
        require(all((p, k) in markers for p in points for k in range(20)),
                "missing sector")
        cost = Counter()
        for k in (range(10) if pen else range(0, 10, 2)):
            for i, p in enumerate(points):
                a, b = markers[p, k], markers[p, k+10]
                h = self.var(("pen" if pen else "seen", i, k))
                prev = []
                for j, q in enumerate(points):
                    v = sub(p, q)
                    if not between(v, k):
                        continue
                    w = markers[q, k]
                    if self.select:
                        d = direction(v, k)
                        label = self.slopes.setdefault(d, self.var(("sl", d)))
                        pair = self.var(("same", "seen", i, j, k))
                        self.add(-pair, label)
                        self.add(-pair, w)
                        prev.append(pair)
                    else:
                        prev.append(w)
                self.add(-b, h, *prev)
                self.add(-a, b, h)
                cost[h] += 1
        return cost

    def preimages(self):
        drawn = {}
        for u in self.changes:
            if u > mirror(u):
                continue
            choices = []
            for v in candidates(u):
                bit = self.var(("ink", v))
                drawn[v] = bit
                choices.append(bit)
                for t in (v, R(v)):
                    if t in self.changes:
                        self.add(-bit, self.changes[t])
            self.add(-self.changes[u], *choices)
        return drawn

    def restrict(self, n, m):
        self.select = n == 7
        self.slopes = {}
        if not self.select:
            drawn = self.preimages()
        axis, g = runs(self, 0)
        require(g == 2, "axis parity")
        if not self.select:
            self.limit(self.count(drawn, True), m)
        seams = self.count(self.changes, False)
        if self.select:
            self.limit({k: 1 for k in self.slopes.values()}, 1)
        self.sites = [u for u in self.sites if u[1] % 2 == 0]
        self.template()
        strokes, h = self.weights()
        self.limit(strokes, n//h)
        self.limit(axis, (4*n-4)//g)
        self.limit(seams, 2*m)


TESTS = {"seven": (7, 5, 0), "eight": (8, 4, 0)}


def problem(tag):
    n, m, depth = TESTS[tag]
    p = Pen(True, depth)
    p.restrict(n, m)
    return p


def main():
    if len(sys.argv) == 3 and sys.argv[1] == "--cnf" and sys.argv[2] in TESTS:
        p = problem(sys.argv[2])
        print("p cnf", len(p.names), len(p.clauses))
        for row in p.clauses:
            print(*row, 0)
        return
    require(len(sys.argv) == 1, "usage: nib.py [--cnf case]")
    for tag in TESTS:
        p = problem(tag)
        trace = Path(__file__).resolve().parent / "Proofs" / ("nib-" + tag + ".lrat.gz")
        steps = hints.replay(p, trace)
        print(f"PASS {tag}: {len(p.bases)} bases, {len(p.clauses)} clauses, {steps} steps.")


if __name__ == "__main__":
    main()
