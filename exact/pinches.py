#!/usr/bin/env python3
"""Two simultaneous Euler bounds for congruent polygonal tilings.

See Pinches.md for the geometric interpretation. Run --cnf to export the
finite contradiction as a DIMACS formula. No external solver is required.
"""
from collections import defaultdict
from functools import cmp_to_key
from itertools import groupby
import gzip
import sys

from contacts import EDGES, H, compare, contact, violations
from euler import DATA, Matching, points, probes as original
import hints
from rays import cross, sign, sub
from verify import require

K = 8
RAW = 4*K - 2
DISTINCT = 2*K


def color(f):
    # T, ST, RT, SRT in the upper half, respectively.
    return "acbdABCD".index(f) // 2


def tangents(p):
    for i, (a, edge, k) in enumerate(EDGES):
        if sign(cross(edge, sub(p, a))) or p == H[(i+1) % 4]:
            continue
        prev = EDGES[i-1][2] if p == a else k
        return (p, (prev+10) % 20, 1), (p, k, 0)
    raise ValueError("not a boundary base")


def probes(bases):
    for p, it in groupby(original(bases), key=lambda u: u[0]):
        fan = list(it)
        if contact(fan[0]) is not None:
            for u in tangents(p):
                require(not violations(u), "invalid tangent")
                if u not in fan:
                    fan.append(u)
            fan.sort(key=cmp_to_key(compare))
            require((fan[0], fan[-1]) == tangents(p), "bad detour order")
        yield from fan


class Pinches(Matching):
    def __init__(self, bases):
        require(set(H) <= set(bases), "missing half-pentagon corner")
        super().__init__(probes(bases))
        self.events = defaultdict(list)
        self.distinct = []
        self.raw = []

        boundary = self.circles[None]
        boundary.sort(key=cmp_to_key(compare))
        require(all(compare(u, v) < 0 for u, v in zip(boundary, boundary[1:])),
                "boundary order")
        arcs = [list(it) for _, it in groupby(boundary, key=lambda u: u[0])]
        for arc, nxt in zip(arcs, arcs[1:]+arcs[:1]):
            u, v = arc[-1], nxt[0]
            axis = contact(u)[0] == 3
            # The vertex where an edge ends is sorted on the outgoing side.
            # At both endpoints of the mirror count the two mirror pairs.
            groups = axis or u[0] == H[0]
            self.seen_colors(arc, groups, 1)
            self.distinct.append(self.change(u, v, lambda f: color(f) >> axis))
        for p, fan in self.circles.items():
            if p is not None:
                self.seen_colors(fan, False, 2)

        for p, fan in self.circles.items():
            if p is not None:
                fan.sort(key=lambda u: (u[1], 1-u[2]))
            bits = []
            for u, v in zip(fan, fan[1:]+fan[:1]):
                bits.append(self.change(u, v, lambda f: f))
                # Different letters of the same physical color need a detour
                # through at least one other color, hence a second change.
                pairs = [(a, b) for f, a in self.choices[u].items()
                         for g, b in self.choices[v].items()
                         if f != g and color(f) == color(g)]
                if pairs:
                    bits.append(self.any_event(pairs))
            self.raw.extend(bits if p is None else self.count(bits, len(bits))[2:])

        distinct = self.count(self.distinct, DISTINCT+1)
        raw = self.count(self.raw, RAW+1)
        self.add(-distinct[DISTINCT])
        self.add(-raw[RAW])

    def any_event(self, events):
        """Each conjunction on the list is sufficient to force this bit."""
        bit = self.new()
        self.events[bit] = events
        for event in events:
            self.add(*(-x for x in event), bit)
        return bit

    def change(self, u, v, label):
        a, b = self.choices[u], self.choices[v]
        bit = self.new()
        self.events[bit] = [(i, j) for f, i in a.items() for g, j in b.items()
                            if label(f) != label(g)]
        for src, dst in ((a, b), (b, a)):
            for f, x in src.items():
                same = [y for g, y in dst.items() if label(f) == label(g)]
                self.add(-x, bit, *same)
                for y in same:
                    self.add(-x, -y, -bit)
        return bit

    def seen_colors(self, fan, groups, free):
        table = defaultdict(set)
        for u in fan:
            for f, x in self.choices[u].items():
                table[color(f) >> groups].add(x)
        bits = [self.any_event([(x,) for x in sorted(table[i])]) for i in sorted(table)]
        self.distinct.extend(self.count(bits, len(bits))[free:])


def main():
    model = Pinches(points())
    if sys.argv[1:] == ["--cnf"]:
        print("p cnf", model.n, len(model.clauses))
        for row in model.clauses:
            print(*row, 0)
        return
    require(len(sys.argv) == 1, "usage: pinches.py [--cnf]")
    print(len(model.choices), "probes,", model.n, "variables,", len(model.clauses), "clauses.")
    with gzip.open(DATA / "pinches.lrat.gz", "rt", encoding="ascii") as f:
        steps = hints.check(model.n, model.clauses, f)
    print("PASS.", steps, "proof steps rule out simultaneous scores of at most", RAW, "and", DISTINCT)
    print("Interior plus closed components total at least ten. A connected tile needs nine interiors.")


if __name__ == "__main__":
    main()
