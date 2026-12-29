#!/usr/bin/env python3
"""Visual measures for a verified pentagon partition. Uses no image data."""
from collections import defaultdict
import json
from math import sqrt
from pathlib import Path

from connected import CENTER
from topology import Components
from verify import (F, K, O, add, analyze, cross, key, point, read_table,
                    require, rotate, sides, sub)

ROOT = Path(__file__).resolve().parent
LAYOUTS = (168, 170, 182, 187, 198, 200, 208)
TINY = K(F(1, 400))

T = (sqrt(5)-1)/2
SIDE = sqrt(2-T)


def approx(k):
    return float(k.a) + T*float(k.b)


def measures(cells, copies):
    """Return the areas as fractions of the pentagon and length in side units."""
    groups = Components(len(cells))
    areas = []
    lines = defaultdict(list)
    for i, cell in enumerate(cells):
        area = O
        for a, b in sides(cell):
            area += cross(a, b)
            line, x, y = key(a, b)
            lines[line].append((min(x, y), max(x, y), i))
        # The pentagon has double area 5 in the (1,z) basis.
        areas.append(area / K(F(5)))

    perimeter = 0.
    for (slope, _), intervals in lines.items():
        # The sum of interval lengths counts each internal edge twice.
        # A positive overlap also joins two cells in the same open region.
        length = O
        active = []
        for left, right, i in sorted(intervals):
            length += right-left
            active = [(r, j) for r, j in active if r > left]
            require(len(active) <= 1, "overlapping cells")
            for r, j in active:
                groups.join(i, j)
                common = min(r, right)-left
                length -= common+common
            active.append((right, i))
        m = approx(slope) if slope is not None else 0.
        perimeter += approx(length)*sqrt(1+T*m+m*m)
    sizes = defaultdict(K)
    for i, size in enumerate(areas):
        sizes[groups.root(i)] += size
    require(sum(sizes.values(), O) == K(F(1, copies)), "wrong area")
    # All perimeters count each seam twice and the five outer sides once.
    return sizes, [groups.root(j) for j in range(len(cells))], (copies*perimeter/SIDE - 5)/2


def read(cuts):
    if cuts in (187, 200):
        return read_table(ROOT/'Examples'/f'visual-{cuts}.txt')
    data = json.loads((ROOT/f'{cuts}.json').read_text())
    require(point(data['center']) == CENTER and data['rotation_steps'] == 2,
            'unexpected placement')
    return [list(map(point, row)) for row in data['convex_cells']]


def compare(cuts):
    cells = read(cuts)
    proof = analyze(cells, CENTER, 2)
    require(proof['interior_segments'] == cuts, 'incorrect cut count')
    sizes, roots, seams = measures(cells, 4)
    require(proof['regions_per_color'] == len(sizes), 'incorrect region count')
    turned = [[add(rotate(sub(v, CENTER), 2), CENTER) for v in cell]
              for cell in cells]
    families, _, contrast = measures(cells + turned, 2)
    small = [i for i, r in enumerate(roots) if sizes[r] < TINY]
    stats = dict(cuts=cuts, regions=len(sizes), tiny=sum(s < TINY for s in sizes.values()),
                 seams=seams, paired_regions=len(families), paired_seams=contrast)
    return stats, cells, small


if __name__ == '__main__':
    print('cuts  regions  <1/400  seams/s  paired regions  paired seams/s')
    for k in LAYOUTS:
        m, _, _ = compare(k)
        print(('{cuts:4} {regions:8} {tiny:7} {seams:8.4f} '
               '{paired_regions:15} {paired_seams:15.4f}').format(**m))
