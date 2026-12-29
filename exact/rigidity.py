"""Recover the graph that carries a boundary interval between the four copies."""
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path
import json
import sys

from connected import CENTER
from minimum import interval, lift, merge
from verify import (K, O, ONE, T, add, analyze, cross, key, mirror, point, read_table,
                    require, rotate, sides, sub)

ROOT = Path(__file__).resolve().parent
AXIS = O, O
PENTAGON = [rotate((ONE, O), j) for j in range(5)]
OUTER = {key(a, b)[0] for a, b in sides(PENTAGON)}
SIDE_SLOPES = {m for m, h in OUTER}
AXIAL_SLOPES = {key((O, O), p)[0][0] for p in PENTAGON}
LAYOUTS = ('168', '170', '170b', '172', '180', '182', '185', '187', '198', '200', '208')


def read(label):
    if label in ('187', '200'):
        return read_table(ROOT/'Examples'/f'visual-{label}.txt')
    data = json.loads((ROOT/f'{label}.json').read_text())
    require(point(data['center']) == CENTER and data['rotation_steps'] == 2,
            'unexpected isometries')
    return [[point(v) for v in p] for p in data['convex_cells']]


def exposed(cells):
    """Disregard point contacts. Cancel every interval internal to the template."""
    changes = defaultdict(Counter)
    for poly in cells:
        for a, b in sides(poly):
            line, x, y = key(a, b)
            changes[line][x] += 1
            changes[line][y] -= 1
    for line, row in changes.items():
        total = 0
        for x, delta in sorted(row.items()):
            if not delta:
                continue
            if total:
                a, b = lift(line, last), lift(line, x)
                yield (a, b) if total > 0 else (b, a)
            total += delta
            require(abs(total) <= 1, 'bad interval multiplicity')
            last = x
        require(total == 0, 'unbalanced endpoints')


def rigid_template(cells):
    """Three canonical points force every self-isometry to be the identity."""
    points = {v for pair in exposed(cells) for v in pair}
    n = K(len(points))
    sx, sy = (sum(column, O) for column in zip(*points))
    counts = Counter()
    point_at = {}
    for x, y in points:
        a, b = n*x-sx, n*y-sy
        d = a*a+T*a*b+b*b
        counts[d] += 1
        point_at[d] = (x, y)
    fixed = [point_at[t] for t in counts if counts[t] == 1]
    if len(fixed) < 3:
        return False
    u, v = fixed[:2]
    return any(cross(sub(v, u), sub(w, u)) != O for w in fixed[2:])


def turn(v):
    return add(CENTER, rotate(sub(v, CENTER), 2))


def images(a, b):
    for x, y in ((a, b), (turn(a), turn(b))):
        yield interval(x, y)
        yield interval(mirror(x), mirror(y))


def placed(cells):
    """Each placed interval is on just one cut or one outer side."""
    images4 = [tuple(images(a, b)) for a, b in exposed(cells)]
    bins = defaultdict(list)
    for row in images4:
        for line, start, end in row:
            bins[line].append((start, end))
    cuts = [(line, a, b) for line, ranges in bins.items() for a, b in merge(ranges)]
    by_line = defaultdict(list)
    for j, (line, a, b) in enumerate(cuts):
        by_line[line].append((a, b, j))

    def locate(line, start, end):
        matches = [j for a, b, j in by_line[line] if a <= start and end <= b]
        require(len(matches) == 1, 'ambiguous interval index')
        return matches[0]

    rows = [tuple(locate(*v) for v in row) for row in images4]
    return cuts, rows


class Graph:
    def __init__(self, cuts, rows, full_lines=False):
        self.parts = list(dict.fromkeys(l for l, a, b in cuts)) if full_lines else cuts
        index = {v: j for j, v in enumerate(self.parts)}
        number = [index[p[0] if full_lines else p] for p in cuts]
        self.side = {number[j] for j, p in enumerate(cuts) if p[0] in OUTER}
        self.axis = {number[j] for j, p in enumerate(cuts) if p[0] == AXIS}
        require(len(self.side) == 5 and len(self.axis) == 1, 'missing anchor')
        self.neighbors = [set() for p in self.parts]
        self.flip = {}
        for row in rows:
            quartet = [number[q] for q in row]
            for i, j in enumerate(quartet):
                self.neighbors[j].update(quartet)
                other = quartet[i ^ 1]
                require(self.flip.setdefault(j, other) == other, 'reflection mismatch')
        self.nodes = set(range(len(self.parts)))
        require(self.nodes == set(self.flip), 'missing reflected interval')
        self.pairs = [{i, j} for i, j in self.flip.items() if i <= j]

    def reach(self, start, skip=frozenset()):
        seen = set(start)
        stack = list(seen)
        while stack:
            i = stack.pop()
            if i not in skip:
                for j in self.neighbors[i] - seen:
                    seen.add(j)
                    stack.append(j)
        return seen

    def blocked(self, include_sides):
        """Worst missing counts with zero, one or two surplus objects."""
        anchors = self.side | self.axis
        options = [pair for pair in self.pairs
                   if not (pair & self.axis) and (include_sides or not pair & self.side)]
        singles = [p for p in options if len(p) == 1]
        missed = len(self.nodes - self.reach(anchors))
        result = [missed]*3
        for pair in options:
            m = len(self.nodes - self.reach(anchors, pair))
            result[len(pair)] = max(result[len(pair)], m)
        for p, q in combinations(singles, 2):
            m = len(self.nodes - self.reach(anchors, p | q))
            result[2] = max(result[2], m)
        # Two surplus objects can also merge into the axis in the limit.
        # The axis always lies on a seam. Its turned image pins some
        # other axial node. Verify that ANY such node will do.
        other = self.reach(self.axis) - self.axis
        require(other, 'isolated axis')
        for v in other:
            m = len(self.nodes - self.reach(anchors | {v}, self.axis))
            result[2] = max(result[2], m)
        result[2] = max(result[2], result[1])
        return tuple(result)

    def describe(self):
        side, axis = self.reach(self.side), self.reach(self.axis)
        require(not side & axis, 'incompatible direction families')
        return (len(side)-5, len(axis), len(self.nodes-side-axis))


def graphs(label, check=True):
    cells = read(label)
    cuts, rows = placed(cells)
    g, h = (Graph(cuts, rows, k) for k in (False, True))
    if check:
        require(rigid_template(cells), 'self-isometry test failed')
        require(all(m in SIDE_SLOPES | AXIAL_SLOPES for m, _ in h.parts),
                'unexpected direction family')
        metrics = analyze(cells, CENTER, 2)
        require(len(g.nodes)-5 == metrics['interior_segments'], 'incorrect cut count')
        require(len(h.nodes)-5 == metrics['interior_lines'], 'incorrect support count')
    return g, h


def score(g, line_mode):
    missing = g.blocked(line_mode)
    # A group with no known lines needs at least six distinct supports.
    extra = sum(i + left < 6 for i, left in enumerate(missing))
    return len(g.parts) - 5, g.describe(), missing, extra


if __name__ == '__main__':
    print('layout | cuts, groups, missed, increase | lines, groups, missed, increase')
    for label in sys.argv[1:] or LAYOUTS:
        a, b = graphs(label)
        print(label, score(a, False), score(b, True), sep=' | ', flush=True)
