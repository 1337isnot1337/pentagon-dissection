"""Three finite tests for the 58-cut theorem in Gaps.md.

In each test the Boolean formula describes a putative small drawing.
Only the run comparisons use an ordering of points on a line.
The angles between grid rays are allowed to be arbitrary in the 'free' test.
"""
from collections import defaultdict
from functools import cmp_to_key
from pathlib import Path
import sys

import hints
from euler import points
from rays import Problem, R, S, U, compare, cross, inverse, location, orbit, seeds, sign, status, sub
from residues import CenterTests, SideTests, level, residue
from verify import require


def limit_runs(p, bound):
    weights, scale = p.weights()
    p.limit(weights, bound//scale)


def split():
    """A total of at most 30 in the center test and at most 27 on axis lines."""
    p = CenterTests()
    keys = dict.fromkeys(location(u)[0] for u in p.sites if status(u) == 3)
    both = p.runs
    require(len(keys) == len(both), "line count mismatch")
    p.runs = [row for (d, _), row in zip(keys, both) if d % 2 == 0]
    limit_runs(p, 27)
    p.runs = both
    limit_runs(p, 30)
    return p


def ordered_gaps(p, original):
    """Insert new observations without increasing the run count.

    In each gap the bits must be monotone. Put a false sentinel at either end.
    Keep only original observations for the later numerical bound.
    """
    keep = set(original)
    require(keep <= set(p.sites), "missing original ray")
    table = defaultdict(list)
    for u in p.sites:
        if status(u) == 3:
            line, pos = location(u)
            bit = p.names["cut", min(u, S(u))]
            table[line].append((pos, (bit, u in keep)))
    p.runs = []
    rows = set()
    for line in table.values():
        seq = [pair for _, pair in sorted(line, key=cmp_to_key(compare))]
        previous = left = p.off
        chosen = []
        for value, old in seq + [(p.off, True)]:
            if previous != left and value != previous:
                # Left=1 forbids 0 to 1. Left=0 forbids 1 to 0.
                rows.add((-left, previous, -value))
                rows.add((left, -previous, value))
            previous = value
            if old:
                left = value
                chosen.append(value)
        if len(chosen) > 1:
            p.runs.append(chosen[:-1])
    for row in sorted(rows):
        p.add(*row)


def sides():
    """Extend the side test under the hypothesis that its 26 runs are all the cuts."""
    p = SideTests()
    old = p.sites
    bases = sorted({x for x, _ in orbit(seeds(1, 1), 4)})
    added = [(x, k) for x in bases for k in range(1, 20, 2) if status((x, k))]
    p.build(list(dict.fromkeys(old + added)))
    require(all(k % 2 and residue(x) == 4 for x, k in p.sites), "wrong side label")
    ordered_gaps(p, old)
    limit_runs(p, 26)
    return p


def junctions():
    base = {x for x in points() if residue(x) == 2 and level((x, 0)) == 0}
    return sorted(base | {S((x, 0))[0] for x in base})


def between(v, k):
    """Is v strictly in the open 18-degree wedge from k to k+1?"""
    return sign(cross(U[k], v)) > 0 and sign(cross(v, U[(k+1) % 20])) > 0


class Wedges(Problem):
    def __init__(self):
        self.bases = junctions()
        rays = [(x, k) for x in self.bases for k in range(20)]
        require(all(status(r) == 3 for r in rays), "need interior points")
        self.build(rays)
        self.changes = {}
        for u in rays:
            x, k = u
            if k % 2:
                # None of the side lines of residue 2 can be used.
                self.add(-self.names["cut", min(u, S(u))])
            v = x, (k+1) % 20
            y = self.var(("change", min(u, S(v))))
            self.changes[u] = y
            # Compare two banks facing the same open wedge for each color.
            for a, b, side in ((u, v, 0), (S(u), S(v), 1),
                               (inverse(u), inverse(v), 0), (inverse(S(u)), inverse(S(v)), 1)):
                i, j = self.member(a, side), self.member(b, 1-side)
                self.add(-i, j, y)
                self.add(-j, i, y)
                self.add(-i, -j, -y)

    def member(self, u, side):
        if status(u) & status(R(u)) & (1 << side):
            return self.names[self.member_key(u, side)]
        return self.off

    def add_axis(self):
        axis = Problem(0, 1, 9)
        # Share all matching memberships, cut bits and the false constant.
        names = [0] + [self.var(key) for key in axis.names]
        for row in axis.clauses:
            self.clauses.append(tuple(names[abs(x)]*(1 if x > 0 else -1) for x in row))
        self.sites.extend(axis.sites)
        ordered_gaps(self, axis.sites)
        limit_runs(self, 17)

    def firsts(self):
        counts = {}
        for (x, k), change in self.changes.items():
            if k % 2 or k >= 10:
                continue
            earlier = []
            for q in self.bases:
                if between(sub(x, q), k):
                    earlier.extend((self.changes[q, k], self.changes[q, k+10]))
            first = self.var(("first", x, k))
            for y in (change, self.changes[x, k+10]):
                self.add(-y, first, *earlier)
            counts[first] = 1
        return counts


def free():
    p = Wedges()
    p.add_axis()
    p.limit(p.firsts(), 8)
    return p


TESTS = {"split": split, "sides": sides, "free": free}


def main():
    if len(sys.argv) == 3 and sys.argv[1] == "--cnf" and sys.argv[2] in TESTS:
        p = TESTS[sys.argv[2]]()
        print("p cnf", len(p.names), len(p.clauses))
        for row in p.clauses:
            print(*row, 0)
        return
    require(len(sys.argv) == 1, "usage: gaps.py [--cnf split|sides|free]")
    for case, make in TESTS.items():
        p = make()
        trace = Path(__file__).resolve().parent / "Proofs" / ("gaps-" + case + ".lrat.gz")
        steps = hints.replay(p, trace)
        print(f"PASS {case}: {len(p.sites)} rays, {len(p.clauses)} clauses, {steps} steps.")


if __name__ == "__main__":
    main()
