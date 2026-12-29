"""Count boundary label changes and interior junctions in a half-pentagon.

The proof data are a list of 90 points and a reverse unit propagation proof.
Run with Python 3.10 or newer. No SAT solver or third-party package is needed.
"""
from collections import defaultdict
from functools import cmp_to_key
from itertools import combinations
import json
from pathlib import Path
import sys

from contacts import EDGES, compare, contact, image, violations
from rays import D, cross, sign, sub
from verify import require
import rup

DATA = Path(__file__).resolve().parent / "Proofs"
BOUND = 22


def points():
    require(D % 4 == 0, "cannot represent quarters")
    rows = json.loads((DATA / "junctions.json").read_text())
    result = []
    for row in rows:
        require(len(row) == 4 and all(type(v) is int for v in row), "bad point")
        p = tuple(v*(D//4) for v in row)
        require(all(sign(cross(d, sub(p, a))) >= 0 for a, d, _ in EDGES),
                "base outside the closed half")
        result.append(p)
    require(len(set(result)) == len(result), "repeated base")
    return result


def probes(bases):
    for p in bases:
        fan = [(p, k, s) for k in range(20) for s in (1, 0)
               if (-1)**s*k % 4 == 1 and not violations((p, k, s))]
        require(fan, "no inward probe")
        if contact(fan[0]) is not None:
            fan.sort(key=cmp_to_key(compare))
        yield from fan


class Matching:
    """Pair exact probes. Each pair variable occurs at both of its endpoints."""

    def __init__(self, sites):
        self.n = 0
        self.clauses = []
        self.choices = {}
        self.edges = {}
        self.circles = defaultdict(list)
        self.flags = {}
        incident = defaultdict(set)
        for u in sites:
            row = {}
            for f in "aAbBcCdD":
                v = image(u, f)
                if violations(v):
                    continue
                require(u != v and image(v, f.swapcase()) == u, "bad inverse")
                # Both ends of the same possible pair share one variable.
                key = (v if f.isupper() else u, f.lower())
                if key not in self.edges:
                    self.edges[key] = self.new()
                x = self.edges[key]
                row[f] = x
                incident[v].add(x)
                incident[u].add(x)
            self.choices[u] = row
            self.add(*row.values())
            # None indexes the outer boundary. Each interior base has its own circle.
            self.circles[u[0] if contact(u) is None else None].append(u)

        # One mate at most, including at a partner outside the probe list.
        for edges in incident.values():
            for x, y in combinations(sorted(edges), 2):
                self.add(-x, -y)

    def new(self):
        self.n += 1
        return self.n

    def add(self, *lits):
        self.clauses.append(lits)

    def count(self, bits, cap):
        """At least j inputs force the j-th output. Only keep the first cap."""
        if len(bits) < 2:
            return bits
        m = len(bits)//2
        a = self.count(bits[:m], cap)
        b = self.count(bits[m:], cap)
        out = [self.new() for _ in range(min(cap, len(a)+len(b)))]
        for part in (a, b):
            for i, bit in enumerate(part):
                self.add(-bit, out[i])
        for i, x in enumerate(a):
            for j, y in enumerate(b[:cap-1-i]):
                self.add(-x, -y, out[i+j+1])
        return out


class Junctions(Matching):
    def __init__(self, bases):
        super().__init__(probes(bases))
        self.charges = []
        for p, circle in self.circles.items():
            if p is None:
                circle.sort(key=cmp_to_key(compare))
                require(all(compare(a, b) < 0 for a, b in zip(circle, circle[1:])),
                        "indistinguishable boundary probes")
            else:
                circle.sort(key=lambda u: (u[1], 1-u[2]))
            if len(circle) < (2 if p is None else 3):
                continue
            changes = []
            for u, v in zip(circle, circle[1:]+circle[:1]):
                x = self.flags[u, v] = self.new()
                changes.append(x)
                a, b = self.choices[u], self.choices[v]
                for source, target in ((a, b), (b, a)):
                    for f, bit in source.items():
                        if f in target:
                            self.add(-bit, x, target[f])
                        else:
                            self.add(-bit, x)
                for f, bit in a.items():
                    if f in b:
                        self.add(-bit, -b[f], -x)
            if p is None:
                self.charges.extend(changes)
            else:
                # Each interior point contributes max(0, changes - 2).
                self.charges.extend(self.count(changes, len(changes))[2:])
        total = self.count(self.charges, BOUND+1)
        self.add(-total[BOUND])


def main():
    bases = points()
    model = Junctions(bases)
    if sys.argv[1:] == ["--cnf"]:
        print("p cnf", model.n, len(model.clauses))
        for row in model.clauses:
            print(*row, 0)
        return
    require(len(sys.argv) == 1, "usage: euler.py [--cnf]")
    print(len(bases), "bases,", len(model.choices), "probes,",
          len(model.circles[None]), "on the boundary.")
    print(model.n, "variables,", len(model.clauses), "clauses.")
    with (DATA / "junctions.rup").open() as proof:
        steps = rup.check(model.n, model.clauses, proof)
    print("PASS.", steps, "proof steps rule out a score of", BOUND, "or less.")
    print("Each color needs at least seven connected interior components.")


if __name__ == "__main__":
    main()
