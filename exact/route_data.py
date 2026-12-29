#!/usr/bin/env python3
"""Build or check the numbers inside the offline point-contact viewer."""
import argparse
import json
from math import sqrt
from pathlib import Path

from connected import CASES, CENTER, example, longest_route
from verify import K, O, ONE, add, mirror, require, rotate, sub


def screen(p):
    tau = (sqrt(5)-1)/2
    # Rounding is confined to display coordinates.
    u, v = [float(k.a) + tau*float(k.b) for k in p]
    return [round(600 + 584*v*sqrt(1-(tau/2)**2), 5),
            round(620 - 584*(u+v*tau/2), 5)]


def placed(p, i):
    if i >= 2:
        p = add(rotate(sub(p, CENTER), 2), CENTER)
    return mirror(p) if i % 2 else p


def route_data(cuts):
    cells, graph = example(cuts)
    ids, vertices = {}, []

    def index(p):
        if p not in ids:
            ids[p] = len(vertices)
            vertices.append(p)
        return ids[p]

    rows = [[index(p) for p in poly] for poly in cells]
    copies = [[screen(placed(p, k)) for p in vertices] for k in range(4)]
    midpoints = [screen(tuple(sum(coords, O) / K(len(poly)) for coords in zip(*poly)))
                 for poly in cells]
    links = [[i, j, *screen(p)] for i, edges in enumerate(graph)
             for j, p in edges.items() if i < j]
    return dict(cuts=cuts, interiors=CASES[cuts][0], runs=CASES[cuts][2],
                cells=rows, points=copies, centers=midpoints, links=links,
                outline=[screen(rotate((ONE, O), k)) for k in range(5)],
                path=longest_route(graph))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, help="Connected.html")
    parser.add_argument("--write", action="store_true", help="replace the data block")
    opt = parser.parse_args()
    html = opt.file.read_text(encoding="utf-8")
    before, marker, rest = html.partition('<script id="data" type="application/json">')
    old, end, after = rest.partition("</script>")
    require(marker and end, "missing data block")
    data = {str(cuts): route_data(cuts) for cuts in CASES}
    if opt.write:
        rendered = json.dumps(data, separators=(",", ":"))
        opt.file.write_text(before+marker+rendered+end+after, encoding="utf-8")
    else:
        require(data == json.loads(old), "viewer data differs from checked tables")
    print("PASS", opt.file.name, "contact points and four placements for", *CASES)


if __name__ == "__main__":
    main()
