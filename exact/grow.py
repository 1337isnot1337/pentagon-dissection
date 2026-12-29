"""Larger finite samples for cuts and strokes of the fixed placements."""
from collections import Counter
from pathlib import Path
import sys

import hints
from gaps import junctions, limit_runs
from rays import D, S, orbit, seeds, status
from residues import CenterTests, level, residue
from returns import insertions, side_sample
from verify import require


def center(pen=False):
    p = CenterTests()
    if pen:
        points = [(D//2, 0, 0, 0), (0, D//4, 0, 0), (-D//4, -D//4, 0, 0)]
        depth = 8
    else:
        points = junctions()
        depth = 5
    bases = {x for x, _ in p.sites}
    bases.update(x for x, _ in orbit([(v, 0) for v in points], depth))
    new = [(x, k) for x in sorted(bases) for k in range(20) if status((x, k))
           and (residue(x) == 2 if k % 2 else level((x, k)) == 0)]
    p.build(list(dict.fromkeys(p.sites + new)))
    require(set(p.sites) == set(map(S, p.sites)), "missing center mirror")
    if pen:
        p.template()
    limit_runs(p, 10 if pen else 33)
    return p


def side(pen=False):
    p, _ = side_sample(6)
    old = p.sites
    bases = sorted({x for x, _ in orbit(seeds(1, 1), 8 if pen else 7)})
    new = [(x, k) for x in bases for k in range(1, 20, 2) if status((x, k))]
    p.build(list(dict.fromkeys(old + new)))
    require(all(k % 2 and residue(x) == 4 for x, k in p.sites), "wrong class")
    require(set(p.sites) == set(map(S, p.sites)), "missing side mirror")
    if pen:
        p.template()
        limit_runs(p, 9)
    else:
        extra = insertions(p, old)
        score, factor = p.weights()
        require(factor == 1, "wrong scale")
        total = Counter(score)
        total.update(extra)
        # The exact depth-six list needs 29 by Returns.md.
        p.limit(extra, 2)
        p.limit(total, 31)
    return p


TESTS = {"center": center, "centerpen": lambda: center(True),
         "side": side, "sidepen": lambda: side(True)}


def main():
    if len(sys.argv) == 3 and sys.argv[1] == "--cnf" and sys.argv[2] in TESTS:
        p = TESTS[sys.argv[2]]()
        print("p cnf", len(p.names), len(p.clauses))
        for row in p.clauses:
            print(*row, 0)
        return
    require(len(sys.argv) == 1, "usage: grow.py [--cnf case]")
    for tag, build in TESTS.items():
        p = build()
        trace = Path(__file__).resolve().parent / "Proofs" / ("grow-" + tag + ".lrat.gz")
        steps = hints.replay(p, trace)
        print(f"PASS {tag}: {len(p.sites)} rays, {len(p.clauses)} clauses, {steps} steps.")


if __name__ == "__main__":
    main()
