#!/usr/bin/env python3
"""An exact lower bound on straight cuts, for fixed motions and arbitrary lines.

Run without arguments to check the supplied proofs. No solution or arrangement
is read. Use --cnf and the name of a case to export an instance as DIMACS.
"""
from collections import Counter, defaultdict
from functools import cache, cmp_to_key
from itertools import combinations, groupby
from math import gcd
from pathlib import Path
import sys

import hints
import rup

# Points encode ((a + b*t) + (c + d*t)*z)/D, t = z + 1/z, z = exp(2*pi*i/5).
# The vectors U below have denominator 1. Positive scales do not affect signs.
D = 240


def sign(x):
    """Sign of a + b*t, or equivalently (2*a-b) + b*sqrt(5)."""
    a, b = x
    if not b:
        return (a > 0) - (a < 0)
    u = 2*a - b
    if u*b > 0 or 5*b*b > u*u:
        return 1 if b > 0 else -1
    return -1 if b > 0 else 1


def sub(v, w):
    return tuple(a-b for a, b in zip(v, w))


def add(v, w):
    return tuple(a+b for a, b in zip(v, w))


def mul(u, v):
    (a, b), (c, d) = u, v
    return a*c+b*d, a*d+b*c-b*d  # t^2 = 1 - t


def cross(p, q):
    return sub(mul(p[:2], q[2:]), mul(q[:2], p[2:]))


def turn(v, k):
    for _ in range(k % 5):
        a, b, c, d = v
        v = -c, -d, a+d, b+c-d  # z^2 = -1 + t*z
    return v


P = tuple(turn((D, 0, 0, 0), k) for k in range(5))
L = (-D//2, -D//2, 0, 0)           # midpoint opposite vertex 1
B = (D//4, -D//4, D//4, 0)         # (1 - z^4)/4
U = {}
for j in range(5):
    # Ray k makes angle k*pi/10. Build from 1 and z - conjugate(z).
    for offset, base in [(0, (1, 0, 0, 0)), (5, (0, -1, 2, 0))]:
        vector = turn(base, j)
        U[(offset + 4*j) % 20] = vector
        U[(offset + 10 + 4*j) % 20] = tuple(-q for q in vector)


def S(ray):
    (a, b, c, d), k = ray
    return (a+d, b+c-d, -c, -d), -k % 20


def R(ray):
    p, k = ray
    return add(turn(p, 2), B), (k+8) % 20


def inverse(ray):
    p, k = ray
    return turn(sub(p, B), 3), (k-8) % 20


@cache
def status(ray):
    """Bit s denotes membership in P of p + e U[k] + (-1)^s e^2 U[k+5]."""
    p, k = ray
    mask = 3
    for a, b in zip(P, P[1:]+P[:1]):
        edge = sub(b, a)
        test = sign(cross(edge, sub(p, a))) or sign(cross(edge, U[k]))
        if test < 0:
            return 0
        if not test:
            last = sign(cross(edge, U[(k+5) % 20]))
            if not last:
                raise ValueError("degenerate test frame")
            mask &= 1 if last > 0 else 2
    return mask


def seeds(odd, n):
    def interp(x, y, j):
        if D % n:
            raise ValueError("subdivision needs a larger denominator")
        return tuple((a*(n-j)+b*j)//n for a, b in zip(x, y))

    if odd:
        for i in range(5):
            for j in range(n):
                for delta, k in [(1, 7), (-1, 13)]:
                    yield interp(P[i], P[(i+delta) % 5], j), (i*4+k) % 20
    else:
        for j in range(n):
            yield interp(P[0], L, j), 10
            yield interp(L, P[0], j), 0


def orbit(start, depth):
    """Finite list of tests. Reflections cost zero, turns cost one each."""
    distance, sites = {}, []

    def insert(ray, d):
        if ray not in distance and status(ray):
            distance[ray] = d
            sites.append(ray)

    for ray in start:
        insert(ray, 0)
        insert(S(ray), 0)
    for ray in sites:
        d = distance[ray]
        if d >= depth:
            break
        for y in (R(ray), inverse(ray)):
            insert(y, d+1)
            insert(S(y), d+1)
    return sites


def location(ray):
    """Line key and position on that line with the backwards ray first."""
    p, k = ray
    d = k % 10
    return (d, cross(U[d], p)), (cross(p, U[d+5]), k < 10)


def compare(left, right):
    (a, u), _ = left
    (b, v), _ = right
    return sign(sub(a, b)) or int(u)-int(v)


class Problem:
    def __init__(self, odd, n, depth):
        self.build(orbit(seeds(odd, n), depth))

    def member_key(self, ray, s):
        return "tile", ray, s

    def build(self, sites):
        self.names = {}
        self.off = self.var(None)
        self.clauses = [[-self.off]]
        self.sites = sites
        lines = defaultdict(list)

        def member(ray, s):
            # If the point belongs to the template, both it and its turn fit.
            if status(ray) & status(R(ray)) & (1 << s):
                return self.var(self.member_key(ray, s))
            return self.off

        def colors(ray, s):
            return (member(ray, s), member(S(ray), 1-s),
                    member(inverse(ray), s), member(inverse(S(ray)), 1-s))

        for ray in self.sites:
            a, b = colors(ray, 0), colors(ray, 1)
            for s, choices in enumerate((a, b)):
                if status(ray) & (1 << s):
                    self.add(*choices)
                    for i, j in combinations(choices, 2):
                        self.add(-i, -j)
            if status(ray) == 3:
                # The mirror permutes colors, so the cut bit is shared.
                cut = self.var(("cut", min(ray, S(ray))))
                for u, v in zip(a, b):
                    self.add(-u, v, cut)
                    self.add(-v, u, cut)
                    self.add(-u, -v, -cut)
                line, position = location(ray)
                lines[line].append((position, cut))

        self.runs = [[v for _, v in sorted(vals, key=cmp_to_key(compare))]
                     for vals in lines.values()]
        self.clauses = list(dict.fromkeys(tuple(sorted(c)) for c in self.clauses))

    def var(self, key):
        return self.names.setdefault(key, len(self.names)+1)

    def add(self, *lits):
        if -self.off not in lits:
            self.clauses.append([v for v in lits if v != self.off])

    def template(self):
        """Switch from counting cut runs to counting runs on the template."""
        lines = defaultdict(list)
        marks = {}
        seen = set(self.sites)

        def mark(ray):
            if ray in marks:
                return marks[ray]
            v = self.off
            # Both unreflected placements must be interior to the pentagon.
            if status(ray) == 3 and status(R(ray)) == 3:
                v = self.var(("pen", ray))
                for r in (ray, R(ray)):
                    if r in seen:
                        self.add(-v, self.names["cut", min(r, S(r))])
            marks[ray] = v
            line, pos = location(ray)
            lines[line].append((pos, v))
            return v

        for r in self.sites:
            if status(r) != 3 or r > S(r):
                continue
            cut = self.names["cut", r]
            sources = (r, S(r), inverse(r), inverse(S(r)))
            self.add(-cut, *(mark(u) for u in dict.fromkeys(sources)))

        self.runs = [[v for _, v in sorted(vals, key=cmp_to_key(compare))]
                     for vals in lines.values() if any(v != self.off for _, v in vals)]

    def weights(self):
        """Lower-bound the sum of runs with variables for run starts."""
        groups = Counter()
        for seq in self.runs:
            w = tuple(k for k, _ in groupby(seq))
            groups[min(w, w[::-1])] += 1

        scores = Counter()
        for w, multiplicity in groups.items():
            scores[w[0]] += multiplicity
            for x, y in zip(w, w[1:]):
                start = self.var(("start", x, y))
                self.add(x, -y, start)  # (not x and y) implies start
                scores[start] += multiplicity
        divisor = gcd(*scores.values())
        return {k: v//divisor for k, v in scores.items()}, divisor

    def limit(self, scores, bound):
        """Merge unary counts, keeping only implications towards the root."""
        def combine(items):
            if len(items) == 1:
                literal, weight = items[0]
                return [literal]*min(bound+1, weight)
            half = len(items)//2
            a, b = combine(items[:half]), combine(items[half:])
            u = [self.var(("threshold", len(self.names)))
                 for _ in range(min(len(a)+len(b), bound+1))]
            for i, x in enumerate(a):
                self.clauses.append([-x, u[i]])
            for i, y in enumerate(b):
                self.clauses.append([-y, u[i]])
            for i, x in enumerate(a):
                for j, y in enumerate(b):
                    if i+j >= bound:
                        break
                    self.clauses.append([-x, -y, u[i+j+1]])
            return u
        out = combine(list(scores.items()))
        self.clauses.append([-out[bound]])


# Parity of the direction, subdivisions, depth, and proposed lower bound.
CASES = {"even": (0, 1, 9, 17), "odd": (1, 1, 9, 23),
         "pen-even": (0, 1, 9, 6), "pen-odd": (1, 2, 6, 7)}


def instance(case):
    odd, n, depth, lower = CASES[case]
    problem = Problem(odd, n, depth)
    if case.startswith("pen-"):
        problem.template()
    scores, divisor = problem.weights()
    problem.limit(scores, (lower-1)//divisor)
    return problem


def main():
    if len(sys.argv) == 3 and sys.argv[1] == "--cnf" and sys.argv[2] in CASES:
        p = instance(sys.argv[2])
        print("p cnf", len(p.names), len(p.clauses))
        for c in p.clauses:
            print(*c, 0)
        return
    if len(sys.argv) > 1:
        raise SystemExit("usage: rays.py [--cnf even|odd|pen-even|pen-odd]")
    totals = Counter()
    proofs = Path(__file__).resolve().parent / "Proofs"
    for case, (_, _, _, lower) in CASES.items():
        p = instance(case)
        if case == "even":
            with (proofs / "even.rup").open() as proof:
                steps = rup.check(len(p.names), p.clauses, proof)
        else:
            steps = hints.replay(p, proofs / (case+".lrat.gz"))
        unit = "strokes" if case.startswith("pen-") else "segments"
        print(f"{case}: {len(p.sites)} rays, {len(p.runs)} lines, "
              f"{len(p.names)} variables, {len(p.clauses)} clauses, "
              f"{steps} proof steps. At least {lower} {unit}.")
        totals[unit] += lower
    print(f"At least {totals['segments']} interior segments "
          f"and {totals['strokes']} template strokes.")


if __name__ == "__main__":
    main()
