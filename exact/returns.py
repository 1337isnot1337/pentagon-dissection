"""Count additional runs in the intervals between old tests.

The three line counts belong to different classes of the fixed four
placements. See Returns.md for the geometry and case split.
"""
from collections import Counter, defaultdict
from functools import cmp_to_key
from pathlib import Path
import sys

import hints
from gaps import Wedges, limit_runs
from rays import Problem, S, compare, location, orbit, seeds, status
from residues import CenterTests, SideTests, residue
from verify import require


def side_sample(depth):
    p = SideTests()
    old = p.sites
    bases = sorted({x for x, _ in orbit(seeds(1, 1), depth)})
    added = [(x, k) for x in bases for k in range(1, 20, 2) if status((x, k))]
    p.build(list(dict.fromkeys(old + added)))
    require(all(k % 2 and residue(x) == 4 for x, k in p.sites), "wrong label")
    require(set(p.sites) == set(map(S, p.sites)), "sample lacks mirrors")
    return p, old


def insertions(p, original):
    """Score returns to the left bit separately in each padded gap."""
    keep = set(original)
    require(keep <= set(p.sites), "lost old ray")
    table = defaultdict(list)
    for u in p.sites:
        if status(u) == 3:
            line, pos = location(u)
            bit = p.names["cut", min(u, S(u))]
            table[line].append((pos, (bit, u in keep)))
    p.runs = []
    extra = Counter()
    for (d, _), row in table.items():
        seq = [item for _, item in sorted(row, key=cmp_to_key(compare))]
        old = [x for x, known in seq if known]
        if old:
            p.runs.append(old)
        # Vertical lines are fixed as sets. Each other line has a distinct
        # reflected copy with the same number of returns.
        require(d in (1, 3, 5, 7, 9), "unexpected direction")
        if d > 5:
            continue
        weight = 1 if d == 5 else 2
        left = prev = p.off
        for cur, known in seq + [(p.off, True)]:
            if left != prev and prev != cur:
                y = p.var(("gap", left, prev, cur))
                extra[y] += weight
                p.add(-left, prev, -cur, y)
                p.add(left, -prev, cur, y)
            prev = cur
            if known:
                left = cur
    return extra


def sides():
    p, old = side_sample(6)
    extra = insertions(p, old)
    score, factor = p.weights()
    require(factor == 1, "wrong scale")
    total = Counter(score)
    total.update(extra)
    # Residues.md already requires 26 runs on this exact old list.
    p.limit(extra, 2)
    p.limit(total, 28)
    return p


def strokes():
    p, _ = side_sample(5)
    p.template()
    limit_runs(p, 8)
    return p


def axis_runs(p, sites, upper):
    groups = defaultdict(list)
    for u in sites:
        if u[1] % 2 or status(u) != 3:
            continue
        line, pos = location(u)
        if line != (0, (0, 0)):  # charge the mirror once separately
            groups[line].append((pos, p.names["cut", min(u, S(u))]))
    p.runs = [[v for _, v in sorted(row, key=cmp_to_key(compare))]
              for row in groups.values()]
    limit_runs(p, upper-1)


def combined():
    p = Wedges()
    base = Problem(0, 1, 9)
    ids = [0] + [p.var(key) for key in base.names]
    for row in base.clauses:
        p.clauses.append(tuple(ids[abs(x)]*(1 if x > 0 else -1) for x in row))
    p.sites.extend(base.sites)
    return p


def center_strokes():
    p = CenterTests()
    p.template()
    limit_runs(p, 9)
    return p


def nineteen():
    p = combined()
    axis_runs(p, p.sites, 19)
    p.limit(p.firsts(), 10)
    return p


def twenty_one():
    p = combined()
    p.limit(p.firsts(), 8)
    axis_runs(p, p.sites, 21)
    return p


TESTS = {"side": sides, "pen": strokes, "centerpen": center_strokes,
         "axis19": nineteen, "axis21": twenty_one}


def main():
    if len(sys.argv) == 3 and sys.argv[1] == "--cnf" and sys.argv[2] in TESTS:
        p = TESTS[sys.argv[2]]()
        print("p cnf", len(p.names), len(p.clauses))
        for row in p.clauses:
            print(*row, 0)
        return
    require(len(sys.argv) == 1, "usage: returns.py [--cnf case]")
    for tag, build in TESTS.items():
        p = build()
        trace = Path(__file__).resolve().parent / "Proofs" / ("returns-" + tag + ".lrat.gz")
        steps = hints.replay(p, trace)
        print(f"PASS {tag}: {len(p.sites)} rays, {len(p.clauses)} clauses, {steps} steps.")


if __name__ == "__main__":
    main()
