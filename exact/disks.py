#!/usr/bin/env python3
"""Exclude G(x)=z^2 x for every real half-turn center a in [-1,1]."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import json

import rup
from rays import S, add, sign, sub, turn
from verify import require

# Multiply a, all coordinates, and the radius by D. A tuple (A,B,C,E)
# represents (A+B*tau)+(C+E*tau)*z, with tau = z+1/z.
D = 10**10
DATA = Path(__file__).parent / 'Proofs' / 'disks.json'


def point(endpoint, row):
    a, x, y = endpoint
    e, j, s, *n = row
    q = turn((e*x, -e*s*y, 2*e*s*y, 0), j)
    for k, m in enumerate(n):
        q = add(q, turn((2*a*m, 0, 0, 0), k))
    return q


def half(a, p):
    return sub((2*a, 0, 0, 0), p)


def gap(p, k, r):
    """Sign of D*(1+tau) + 2*Re(z^k p) - 2*r."""
    a, b, c, d = turn(p, k)
    return sign((D+2*a+d-2*r, D+2*b+c-d))


def outside(q, base, r):
    # T is contained a.e. in P and in (HG)^(-1) P. The SAME choice
    # of set and separating side must work at both endpoints.
    image = tuple(half(b[0], turn(p, 2)) for b, p in zip(base, q))
    return any(all(gap(p, k, -r) <= 0 for p in pair)
               for pair in (q, image) for k in range(5))


def preimages(base, row):
    """Pair of centers and linear part for each of the four terms."""
    e, j, s = row[:3]
    y = tuple(point(b, row) for b in base)
    other = tuple(half(b[0], p) for b, p in zip(base, y))
    return [(y, e, j, s),
            (tuple(S((p, 0))[0] for p in y), e, -j % 5, -s),
            (tuple(turn(p, -2) for p in y), e, (j-2) % 5, s),
            (tuple(turn(p, -2) for p in other), -e, (j-2) % 5, s)]


def check(w):
    base = w['left'], w['right']
    r, rows = w['radius'], w['rows']
    boolean = 'proof' in w
    require(all(len(b) == 3 for b in base), 'bad endpoints')
    require(all(len(row) == (7 if boolean else 8) for row in rows), 'bad rows')
    require(all(type(n) is int for n in [r, *base[0], *base[1]]
                + [n for row in rows for n in row]), 'noninteger data')
    require(r > 0 and base[0][0] < base[1][0] and rows, 'empty interval or disk')
    totals, variables, clauses = Counter(), {}, []
    for row in rows:
        e, j, s = row[:3]
        require(abs(e) == 1 and 0 <= j < 5 and abs(s) == int(boolean),
                'bad linear part')
        terms = preimages(base, row[:7])
        if boolean or row[7] < 0:
            require(all(gap(p, k, r) >= 0 for p in terms[0][0] for k in range(5)),
                    'disk leaves P')
        if boolean:
            # A common free displacement in the disk. Equal keys give
            # identical points throughout the interval for every displacement.
            ids = [variables.setdefault(t, len(variables)+1)
                   for t in terms if not outside(t[0], base, r)]
            clauses.append(ids)
            clauses.extend([[-x, -y] for x, y in combinations(ids, 2)])
        else:
            # Integrals over disks of the same radius need only the centers.
            for pair, *_ in terms:
                totals[pair] += row[7]
    if boolean:
        steps = rup.check(len(variables), clauses, w['proof'])
        return f'{len(variables)} variables, {len(clauses)} clauses, {steps} RUP steps'
    require(sum(row[7] for row in rows) < 0, 'no negative bound on the right')
    for pair, weight in totals.items():
        require(weight >= 0 or outside(pair, base, r), 'unpaid negative coefficient')
    return '1 signed disk' if len(rows) == 1 else f'{len(rows)} signed disks'


def check_all(witnesses):
    end = -D
    results = []
    for w in sorted(witnesses, key=lambda v: v['left'][0]):
        result = check(w)
        left, right = w['left'][0], w['right'][0]
        require(left <= end, 'gap between intervals')
        end = max(end, right)
        results.append((left, right, result))
    require(end >= D, 'incomplete cover')
    return results


if __name__ == '__main__':
    for lo, hi, result in check_all(json.loads(DATA.read_text())):
        print(f'[{lo}, {hi}] / {D}   {result}')
    print('G(x) = z^2 x excluded on [-1, 1].')
