"""Two disjoint cut counts for the 144-degree layout with the original center.

See Residues.md. The full 56-cut bound also uses the ray tests in rays.py
and the exclusion of off-grid angles from Directions.md.
No solution file or drawing is read.
"""
from collections import defaultdict
from functools import cache, cmp_to_key
from pathlib import Path
import sys

import hints
from euler import points
from rays import D, Problem, R, S, compare, inverse, location, orbit, seeds, status, turn
from sectors import SectorTests, lines, side_sites
from verify import require

TESTS = {"center": (29, "center-runs"), "extended": (30, "extended-runs"),
         "sides": (26, "side-runs")}


@cache
def quarter(p):
    unit = D//4
    require(D == unit*4 and all(x % unit == 0 for x in p), "point outside quarter module")
    return tuple(x//unit for x in p)


def residue(p):
    a, b, c, d = quarter(p)
    return (a+2*b+c+2*d) % 5


def level(ray):
    """Label of a line parallel to z^j. A turn preserves it, a mirror negates it."""
    p, k = ray
    require(k % 2 == 0, "not an axis direction")
    j = -k % 5  # 4*j = k modulo 10
    _, _, c, d = turn(quarter(p), -j)
    return (c+2*d+2*j) % 5


def sites(case):
    center = case == "center"
    require(center or case == "sides", "unknown case")
    seen = dict.fromkeys(orbit(seeds(0, 1), 9) if center else orbit(seeds(1, 1), 7))
    for p in points():
        for k in range(20):
            u = p, k
            if k % 2:
                if residue(p) != (2 if center else 4):
                    continue
            elif not center or level(u):
                continue
            if status(u):
                seen[u] = seen[S(u)] = None
    rays = list(seen)
    require(set(seen) == set(map(S, seen)), "missing mirror")
    for u in rays:
        p, k = u
        if k % 2:
            require(residue(p) == (2 if center else 4), "unexpected side line")
        else:
            require(center and level(u) == 0, "unexpected axis line")
    return rays


class SideTests(Problem):
    def __init__(self):
        self.build(sites("sides"))

    def member_key(self, ray, bank):
        # Only used when all directions are multiples of 18 degrees and no
        # axis-direction seam on the quarter module has nonzero level.
        p, k = ray
        require(k % 2 == 1 and residue(p) == 4, "invalid sector")
        if bank == 0 and level((p, k+1)) != 0:
            return "sector", p, (k+1) % 20
        return "sector", p, (k-bank) % 20


class CenterTests(SectorTests):
    def __init__(self):
        self.build(sites("center"))


def extra_sites(p):
    """Map extra interior rays to adjacent tested cut variables on that line."""
    table = defaultdict(list)
    tested = set(p.sites)
    for u in p.sites:
        if status(u) == 3:
            line, pos = location(u)
            table[line].append((pos, p.names["cut", min(u, S(u))]))
    for row in table.values():
        row.sort(key=cmp_to_key(compare))

    def adjacent(u):
        line, pos = location(u)
        row = table[line]
        lo, hi = 0, len(row)
        while lo < hi:
            mid = (lo+hi)//2
            if compare(row[mid], (pos, None)) < 0:
                lo = mid+1
            else:
                hi = mid
        require(lo == len(row) or compare(row[lo], (pos, None)) != 0, "duplicate ray position")
        return tuple(v for _, v in row[max(lo-1, 0):lo+1])

    def member(u, s):
        if not status(u) & status(R(u)) & (1 << s):
            return p.off
        return p.names[p.member_key(u, s)]

    extra = {}
    for u in p.sites:
        for r in (u, inverse(u)):
            a, b = member(r, 0), member(r, 1)
            if a == b:
                continue
            for v in (r, R(r)):
                if v in tested or status(v) != 3:
                    continue
                point, k = v
                require(residue(point) == 2 if k % 2 else level(v) == 0, "wrong extra line")
                if v not in extra:
                    extra[v] = adjacent(v)
                yield r, v, a, b, extra[v]


class ExtendedTests(CenterTests):
    def __init__(self):
        super().__init__()
        # Conditional test. Assume every cut in these classes is already
        # witnessed by at least one of the original rays.
        rows = set()
        for _, _, a, b, near in extra_sites(self):
            rows.add((a, -b, *near))
            rows.add((b, -a, *near))
        for row in sorted(rows):
            self.add(*row)


def problem(case):
    return {"center": CenterTests, "extended": ExtendedTests, "sides": SideTests}[case]()


def instance(case):
    p = problem(case)
    weights, scale = p.weights()
    p.limit(weights, (TESTS[case][0]-1)//scale)
    return p


def separation():
    first = lines(sites("center"))
    first |= lines([v for _, v, *_ in extra_sites(CenterTests())])
    for second in (sites("sides"), side_sites("odd")):
        require(first.isdisjoint(lines(second)), "overlapping line counts")


def main():
    if len(sys.argv) == 3 and sys.argv[1] == "--cnf" and sys.argv[2] in TESTS:
        p = instance(sys.argv[2])
        print("p cnf", len(p.names), len(p.clauses))
        for row in p.clauses:
            print(*row, 0)
        return
    require(len(sys.argv) == 1, "usage: residues.py [--cnf center|extended|sides]")
    separation()
    for case, (bound, stem) in TESTS.items():
        p = instance(case)
        trace = Path(__file__).resolve().parent / "Proofs" / (stem + ".lrat.gz")
        steps = hints.replay(p, trace)
        if case == "extended":
            added = {v for _, v, *_ in extra_sites(p)}
            print(f"PASS adding {len(added)} rays rules out 29 runs ({steps} steps).")
        else:
            print(f"PASS {case}: {len(p.sites)} rays on {len(lines(p.sites))} two-sided lines,"
                  f" at least {bound} runs ({steps} steps).")
    print("PASS. The sets of charged lines are disjoint.")


if __name__ == "__main__":
    main()
