#!/usr/bin/env python3
"""Exhaustive finite line-arrangement check. Requires python-sat and catalogue.cpp."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import json
import subprocess
import sys

from verify import O, ONE, add, key, mirror, point, require, rotate, sides, sub


def support_counts(paths):
    """Count interior and total supporting lines independently of the C++ arrangement."""
    corners = [rotate((ONE, O), j) for j in range(5)]
    border = {key(a, b)[0] for a, b in sides(corners)}
    interior = set()
    for path in paths:
        data = json.loads(Path(path).read_text())
        center = point(data["center"])

        def images(v):
            p = point(v)
            q = add(center, rotate(sub(p, center), data["rotation_steps"]))
            return p, mirror(p), q, mirror(q)

        for a, b in data["strokes"]:
            for x, y in zip(images(a), images(b)):
                interior.add(key(x, y)[0])
    require(not interior.intersection(border), "a stroke runs along the outside")
    return len(interior), len(interior | border)


def lines(paths):
    segments = []
    for p in paths:
        data = json.loads(Path(p).read_text())
        if data['rotation_steps'] != 2 or data['center'] != [0, 0, 0, 1, 4]:
            raise ValueError('Motions differ')
        for pair in data['strokes']:
            points = []
            for a, b, c, d, h in pair:
                for x in (a, b, c, d):
                    m, rem = divmod(200*x, h)
                    if rem:
                        raise ValueError('Line outside the supported coordinates')
                    points.append(m)
            segments.append(' '.join(map(str, points)))
    return '\n'.join([str(len(segments))] + segments) + '\n'


def report(scores):
    print('Exhaustive count', sum(scores.values()), 'layouts')
    names = ('segments', 'regions per color', 'template strokes',
             'paths along interior seams', 'paths with outline allowed')
    for idx, name in enumerate(names):
        feasible = [k for k in scores if k[idx] > 0]
        if not feasible:
            print('No feasible', name)
            continue
        cost = min(k[idx] for k in feasible)
        best = [k for k in feasible if k[idx] == cost]
        print('Minimum', name, cost, 'attained by', sum(scores[k] for k in best),
              'layouts. Example', min(best))

    # In sorted order only earlier triples can dominate a new distinct triple.
    print('Nondominated counts for segments, regions, template strokes')
    counts = Counter()
    for key, n in scores.items():
        if key[2] > 0:
            counts[key[:3]] += n
    front = []
    for (a,b,c),n in sorted(counts.items()):
        if not any(y <= b and z <= c for y,z in front):
            front.append((b,c))
            print(a,b,c,'multiplicity',n)
    invalid = sum(n for k,n in scores.items() if k[2] < 0)
    if invalid:
        print('Layouts without a direct interior-only template', invalid)


def analyse(binary, paths):
    from pysat.solvers import Solver
    interior, total = support_counts(paths)
    with subprocess.Popen([str(Path(binary).resolve())], stdin=subprocess.PIPE,
                          stdout=subprocess.PIPE, text=True) as calc:
        calc.stdin.write(lines(paths))
        calc.stdin.flush()
        nf, n, nl = map(int, calc.stdout.readline().split())
        rows = {tuple(sorted(int(x) for x in calc.stdout.readline().split() if int(x)))
                for _ in range(nf)}
        require(nl == interior and total == nl+5, "inconsistent supporting lines")
        print('Interior lines', nl, 'including sides', total, 'faces', nf,
              'variables', n, 'equations', len(rows), flush=True)
        with Solver(name='cadical195') as solver:
            for row in sorted(rows):
                solver.add_clause(list(row))
                for a, b in combinations(row, 2):
                    solver.add_clause([-a, -b])
            count = 0
            while solver.solve():
                model = solver.get_model()
                if len(model) != n:
                    raise ValueError('Unexpected model length')
                calc.stdin.write('0'+''.join('1' if j > 0 else '0' for j in model)+'\n')
                count += 1
                # Every variable occurs in a positive exact-one equation.
                # No other solution can select a superset of the true variables.
                solver.add_clause([-i for i in model if i > 0])
        calc.stdin.close()
        scores = Counter()
        for line in calc.stdout:
            a, b, strokes, paths_inside, paths_border, c = map(int, line.split())
            scores[a, b, strokes, paths_inside, paths_border] += c
        if calc.wait() or sum(scores.values()) != count:
            raise RuntimeError('Scoring failed')
        report(scores)
        return scores


if __name__ == '__main__':
    if len(sys.argv) < 3:
        raise SystemExit('Use family.py catalogue-binary certificate.json ...')
    analyse(sys.argv[1], sys.argv[2:])
