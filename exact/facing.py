"""Charge a cut in an open angle only at its first marked point.

For each of the five chosen pairs of opposite sectors, there can be only
one unoriented direction in that pair when just one new family is present.
The implications below also account for an endpoint at the base of a ray.
"""
from collections import defaultdict
from functools import cmp_to_key
from pathlib import Path
import sys

import hints
from gaps import Wedges, between, junctions
from rays import S, compare, inverse, location, orbit, seeds, status, sub
from residues import level, residue
from verify import require


def runs(p, parity):
    """Odd rays in this list have side label 2. Even rays include the mirror."""
    groups = defaultdict(list)
    for u in p.sites:
        if status(u) == 3 and u[1] % 2 == parity:
            line, pos = location(u)
            if line != (0, (0, 0)):
                groups[line].append((pos, p.names["cut", min(u, S(u))]))
    p.runs = [[x for _, x in sorted(row, key=cmp_to_key(compare))]
              for row in groups.values()]
    return p.weights()


class Facing(Wedges):
    def member_key(self, ray, bank):
        if self.no_two and ray[1] % 2:
            require(residue(ray[0]) == 2, "unexpected side line")
            bank = 0
        return "tile", ray, bank

    def __init__(self, no_two, depth=1):
        self.no_two = no_two
        start = [(x, 0) for x in junctions()]
        self.bases = sorted({x for x, _ in orbit(start, depth)})
        require(all(level((x, 0)) == 0 and residue(x) == 2 for x in self.bases),
                "unexpected line labels")
        rays = [(x, k) for x in self.bases for k in range(20)]
        require(all(status(u) == 3 for u in rays), "need interior bases")
        anchor = orbit(seeds(0, 1), 9)
        self.build(list(dict.fromkeys(rays + anchor)))
        require(set(map(S, self.sites)) == set(self.sites), "missing mirrors")
        self.changes = {}
        for u in rays:
            x, k = u
            v = x, (k+1) % 20
            y = self.var(("change", min(u, S(v))))
            self.changes[u] = y
            for a, b, bank in ((u, v, 0), (S(u), S(v), 1),
                               (inverse(u), inverse(v), 0), (inverse(S(u)), inverse(S(v)), 1)):
                i, j = self.member(a, bank), self.member(b, 1-bank)
                self.add(-i, j, y)
                self.add(-j, i, y)
                self.add(-i, -j, -y)

    def charges(self):
        weights = {}
        for k in range(0, 10, 2):
            for i, x in enumerate(self.bases):
                a = self.changes[x, k]
                b = self.changes[x, k+10]
                charge = self.var(("cost", i, k))
                prev = [self.changes[q, k] for q in self.bases if between(sub(x, q), k)]
                # A negative ray can share an earlier charge only with
                # a positive ray pointing in the same direction toward x.
                self.add(-b, charge, *prev)
                # A positive ray alone must start a segment at x.
                self.add(-a, b, charge)
                weights[charge] = 1
        return weights


TESTS = {"two": (21, 18, 8), "axis21": (21, 24, 0),
         "axis23": (23, 18, 0), "axis25": (25, 16, 0)}


def problem(tag):
    bound, angled, side = TESTS[tag]
    p = Facing(side == 0)
    axis, g = runs(p, 0)
    require(g == 2, "axis parity")
    starts = p.charges()
    if side:
        odd, h = runs(p, 1)
        p.limit(odd, side//h)
    p.limit(axis, (bound-1)//g)
    p.limit(starts, angled//2)
    return p


def main():
    if len(sys.argv) == 3 and sys.argv[1] == "--cnf" and sys.argv[2] in TESTS:
        p = problem(sys.argv[2])
        print("p cnf", len(p.names), len(p.clauses))
        for row in p.clauses:
            print(*row, 0)
        return
    require(len(sys.argv) == 1, "usage: facing.py [--cnf case]")
    for tag in TESTS:
        p = problem(tag)
        trace = Path(__file__).resolve().parent / "Proofs" / ("facing-" + tag + ".lrat.gz")
        steps = hints.replay(p, trace)
        print(f"PASS {tag}: {len(p.sites)} rays, {len(p.clauses)} clauses, {steps} steps.")


if __name__ == "__main__":
    main()
