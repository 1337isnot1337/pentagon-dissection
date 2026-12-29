#!/usr/bin/env python3
"""Verify all color silhouettes and highlighted patches in Appearance.html."""
from collections import Counter
import json
from math import isclose, sqrt
from pathlib import Path
import sys

from appearance import LAYOUTS, T, approx, compare
from route_data import placed
from verify import key, require, sides


def screen(p, j):
    x, y = map(approx, placed(p, j))
    return f'{500 - 500*y*sqrt(1-T*T/4):.5f},{547.74575 - 500*(x+T*y/2):.5f}'


def chain(polygons):
    events = Counter()
    for polygon in polygons:
        require(len(polygon) >= 3, 'short polygon')
        for a, b in sides(polygon):
            line, lo, hi = key(a, b)
            events[line, lo] += 1
            events[line, hi] -= 1
    return {p: v for p, v in events.items() if v}


def decode(svg, lookup, reverse):
    require(svg.startswith('M') and svg.endswith('Z'), 'bad path')
    for row in svg[1:-1].split('ZM'):
        points = [lookup[s] for s in row.split()]
        yield points[::-1] if reverse else points


def check(path):
    text = path.read_text(encoding='utf-8')
    data, _ = json.JSONDecoder().raw_decode(text.split('const drawings=', 1)[1])
    require(set(data) == set(map(str, LAYOUTS)), 'wrong selection')
    for k in LAYOUTS:
        info = data[str(k)]
        stats, cells, small = compare(k)
        for name, v in stats.items():
            require(isclose(info[name], v, rel_tol=1e-12), 'wrong '+name)
        vertices = {p for cell in cells for p in cell}
        all_edges = chain(cells)
        tiny_edges = chain([cells[i] for i in small])
        for j in range(4):
            lookup = {screen(p, j): p for p in vertices}
            require(len(lookup) == len(vertices), 'ambiguous display vertex')
            # Silhouettes are oriented alike on screen. The highlighted
            # cells keep the original order of their template vertices.
            shape = decode(info['paths'][j], lookup, j % 2)
            patches = decode(info['fragments'][j], lookup, False)
            require(chain(shape) == all_edges, 'wrong outline')
            require(chain(patches) == tiny_edges, 'wrong highlighted region')
        print(k, 'OK')


if __name__ == '__main__':
    check(Path(sys.argv[1]))
