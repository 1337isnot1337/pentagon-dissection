#!/usr/bin/env python3
"""Prove the minimum number of convex pieces in each fixed color set.

This also rules out improvements by adding new vertices or using overlapping
convex covers. All arithmetic here and in verify.py is exact.
"""
from collections import defaultdict
from itertools import combinations
import json
from pathlib import Path
import sys

from verify import K, add, cross, key, point, require, sides, sub, verify

ZERO, ONE = K(0, 0), K(1, 0)


def groups(cells):
    """Interior components are the connected components under side adjacency."""
    line = defaultdict(list)
    for i, cell in enumerate(cells):
        for a, b in sides(cell):
            l, x, y = key(a, b)
            line[l].append((min(x, y), max(x, y), i))
    neighbors = [set() for _ in cells]
    for intervals in line.values():
        for (a, b, i), (p, q, j) in combinations(intervals, 2):
            if max(a, p) < min(b, q):
                neighbors[i].add(j)
                neighbors[j].add(i)
    seen = set()
    for i in range(len(cells)):
        if i not in seen:
            component = [i]
            seen.add(i)
            for j in component:
                for k in neighbors[j] - seen:
                    seen.add(k)
                    component.append(k)
            yield sorted(component)


def before(p, q):
    """Compare fractions with positive denominators."""
    return p[0]*q[1] < q[0]*p[1]


def clip(a, b):
    """The closed parameter interval for which segment ab lies in one cell.

    Here a and b are the lists of signed side tests at the endpoints. Each
    inequality along the segment is linear in the parameter.
    """
    lo, hi = (ZERO, ONE), (ONE, ONE)
    for p, q in zip(a, b):
        if p < ZERO and q < ZERO:
            return None
        if p < ZERO:
            r = (-p, q-p)
            if before(lo, r):
                lo = r
        elif q < ZERO:
            r = (p, p-q)
            if before(r, hi):
                hi = r
        if before(hi, lo):
            return None
    return lo, hi


def check_witnesses(cells, marks):
    """An interior witness per proposed cell. No pair sees each other."""
    def tests(p):
        return [[cross(sub(b,a),sub(p,a)) for a,b in sides(cell)] for cell in cells]

    rows = [tests(p) for p in marks]
    for i, row in enumerate(rows):
        require(min(row[i]) > ZERO, 'non-interior witness')
    for x,y in combinations(rows,2):
        # Merge closed intervals cut out of this chord by the convex cells.
        # A gap proves that the chord leaves the region.
        intervals = [cut for a,b in zip(x,y) if (cut := clip(a,b))]
        end = (ZERO, ONE)
        while before(end, (ONE, ONE)):
            old = end
            for a,b in intervals:
                if not before(end,a) and before(end,b):
                    end = b
            if old == end:
                break
        require(before(end,(ONE,ONE)), 'visible pair of witnesses')


def prove(data):
    info = verify(data)
    cells = [list(map(point, row)) for row in data['convex_cells']]
    pieces = list(groups(cells))
    require(len(pieces) == info['regions_per_color'], 'different component count')
    # A positive-area convex piece has connected interior, hence belongs to
    # the closure of one interior component. All our witnesses lie strictly
    # inside those components. Each piece can contain at most one of them.
    raw = data['convex_witnesses']
    require(len(raw)==len(cells), 'wrong number of witnesses')
    result = []
    for part in pieces:
        check_witnesses([cells[i] for i in part],[point(raw[i]) for i in part])
        result.append([raw[i] for i in part])
    return result


if __name__ == '__main__':
    folder = Path(__file__).resolve().parent
    files = [Path(v) for v in sys.argv[1:]] or sorted(folder.glob('[0-9]*.json'))
    require(files, 'no geometry certificates found')
    for f in files:
        answer = prove(json.loads(f.read_text()))
        print('PASS', f.name, 'exact convex minimum', sum(map(len, answer)),
              'across', len(answer), 'regions')
