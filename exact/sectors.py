#!/usr/bin/env python3
"""A second set of cut and template tests for the ten directions at multiples of 18°.

For the complete lower bound also run rays.py and directions.py. The latter
handles tilings with any directions outside this list. See Sectors.md.
"""
from functools import cache
from pathlib import Path
import sys

from euler import points
from rays import CASES, Problem, S, hints, inverse, location, orbit, seeds, status
from verify import require

BOUNDS = {False: (29, "sectors"), True: (9, "sector-strokes")}


@cache
def side_sites(case):
    odd, n, depth, _ = CASES[case]
    return orbit(seeds(odd, n), depth)


def lines(sites):
    return {location(u)[0] for u in sites if status(u) == 3}


def source_lines(sites):
    return {location(v)[0] for u in sites if status(u) == 3
            for v in (u, S(u), inverse(u), inverse(S(u)))}


def check_separation(sites, first_cuts, first_strokes):
    cuts = lines(sites)
    strokes = source_lines(sites)
    require(cuts.isdisjoint(lines(first_cuts)), "overlap between tested cut lines")
    require(strokes.isdisjoint(source_lines(first_strokes)), "overlap between stroke lines")
    return cuts, strokes


class SectorTests(Problem):
    def __init__(self):
        # Leave the lines in the first (side) test entirely to that count.
        first = side_sites("odd")
        reserved = lines(first)
        sites = list(side_sites("even"))
        seen = set(sites)
        for p in points():
            for k in range(20):
                ray = (p, k)
                if location(ray)[0] in reserved:
                    continue
                for v in (ray, S(ray)):
                    if v not in seen and status(v):
                        sites.append(v)
                        seen.add(v)
        require(len(set(sites)) == len(sites) and set(map(S, sites)) == set(sites),
                "invalid probe set")
        self.lines, self.sources = check_separation(sites, first, side_sites("pen-odd"))
        self.build(sites)

    def member_key(self, ray, s):
        # The clockwise bank of ray k+1 and counterclockwise bank of ray k
        # are inside one open sector. Directions here use complex coordinates.
        p, k = ray
        return "sector", p, (k-s) % 20


def instance(pen):
    p = SectorTests()
    if pen:
        p.template()
    weights, scale = p.weights()
    p.limit(weights, (BOUNDS[pen][0]-1)//scale)
    return p


def main():
    if len(sys.argv) == 3 and sys.argv[1] == "--cnf" and sys.argv[2] in ("cuts", "strokes"):
        p = instance(sys.argv[2] == "strokes")
        print("p cnf", len(p.names), len(p.clauses))
        for row in p.clauses:
            print(*row, 0)
        return
    require(len(sys.argv) == 1, "usage: sectors.py [--cnf cuts|strokes]")
    first = (lines(side_sites("odd")), source_lines(side_sites("pen-odd")))
    proofs = Path(__file__).resolve().parent / "Proofs"
    for pen, (bound, stem) in BOUNDS.items():
        p = instance(pen)
        steps = hints.replay(p, proofs / (stem + ".lrat.gz"))
        part = "template strokes" if pen else "cuts"
        n = len(p.sources if pen else p.lines)
        base = CASES["pen-odd" if pen else "odd"][3]
        print(part, "on disjoint sets of", len(first[pen]), "and", n, "lines.")
        print(len(p.sites), "rays,", len(p.names), "variables,", len(p.clauses),
              "clauses,", steps, "proof steps.")
        print("PASS. With the side test,", base, "+", bound, "=", base+bound, part,
              "are necessary in the ten directions.")


if __name__ == "__main__":
    main()
