#!/usr/bin/env python3
"""Verify coverage, point contacts and paths in a connected pentagon tile."""
from bisect import bisect_left, bisect_right
from collections import defaultdict
from itertools import combinations
from pathlib import Path
import sys

from topology import counts
from verify import K, O, analyze, cross, point, read_table, require, sides, sub

CENTER = point([0, 0, 0, 1, 4])
EXAMPLES = Path(__file__).resolve().parent / "Examples"
# Full-pentagon cuts -> interior components, closed components, boundary runs.
CASES = {327: (70, 1, 288), 363: (69, 1, 309),
         396: (90, 1, 366), 399: (84, 1, 351),
         588: (166, 1, 655), 603: (149, 1, 609), 619: (147, 1, 604)}


def contacts(cells):
    """For every touching pair of convex cells, choose an exact shared point.

    Coverage has already been checked. Two distinct cells cannot meet
    transversely across the interiors of two edges. Any common point or
    endpoint of a shared interval is therefore a vertex of at least one cell.
    """
    owners = defaultdict(set)
    for i, poly in enumerate(cells):
        for p in poly:
            owners[p].add(i)
    vertices = sorted(owners)
    for i, poly in enumerate(cells):
        for a, b in sides(poly):
            a, b = sorted((a, b))
            lo, hi = sorted((a[1], b[1]))
            direction = sub(b, a)
            left, right = bisect_right(vertices, a), bisect_left(vertices, b)
            for p in vertices[left:right]:
                if lo <= p[1] <= hi and cross(direction, sub(p, a)) == O:
                    owners[p].add(i)

    witnesses = defaultdict(list)
    for p in vertices:
        for pair in combinations(sorted(owners[p]), 2):
            witnesses[pair].append(p)
    graph = [{} for _ in cells]
    for (i, j), pts in sorted(witnesses.items()):
        # Use the middle of an interval, or the point itself for a single contact.
        a, b = pts[0], pts[-1]
        mid = tuple((x+y) / K(2) for x, y in zip(a, b))
        graph[i][j] = graph[j][i] = mid
    return graph


def longest_route(graph):
    """One shortest path between two cells at maximum graph distance."""
    require(graph, "empty tile")
    best = []
    for i in range(len(graph)):
        parent = {i: None}
        queue = [i]
        for j in queue:
            for k in graph[j]:
                if k not in parent:
                    parent[k] = j
                    queue.append(k)
        require(len(queue) == len(graph), "disconnected contact graph")
        path = []
        j = queue[-1]
        while j is not None:
            path.append(j)
            j = parent[j]
        if len(path) > len(best):
            best = path[::-1]
    return best


def example(cuts):
    cells = read_table(EXAMPLES / f"connected-{cuts}.txt")
    result = analyze(cells, CENTER, 2)
    topology = counts(cells)
    require(topology == CASES[cuts], "wrong topology or boundary count")
    require(result["regions_per_color"] == topology[0], "inconsistent region counts")
    require(result["interior_segments"] == cuts, "wrong cut count")
    return cells, contacts(cells)


def main():
    for cuts in map(int, sys.argv[1:] or CASES):
        cells, graph = example(cuts)
        route = longest_route(graph)
        k, closed, runs = CASES[cuts]
        print(f"PASS {cuts} cuts, {len(cells)} convex cells, {k} interiors, "
              f"{closed} closed component, {runs} boundary runs")
        print(f"  Any two points connect in at most {len(route)} straight segments.")
        print("  A longest shortest cell route, in table row numbers:")
        print(" ", *[j+1 for j in route])


if __name__ == "__main__":
    main()
