#!/usr/bin/env python3
"""Certify the fewest straight moves in a single path without retracing.

No arguments runs a Python proof for 180. Pass the path to the compiled
moves.cpp program to check both 172 and 180 using the same argument.

The four copies must reproduce the given interior seams. Drawing on the
outside edges is allowed. This proof concerns one continuous pen path.
It does not constrain the order of turns, crossings or start/end points.
"""
from collections import defaultdict
from itertools import combinations
import json
import subprocess
import sys
from pathlib import Path

from minimum import bits, options
from tracing import check, contacts, groups
from verify import O, add, cross, require, sub, verify


def split_strokes(strokes):
    """Subdivide the maximal legal runs at every possible switch of direction."""
    vertices = [set(s) for s in strokes]
    for i, j in contacts(strokes):
        a, b = strokes[i]
        c, d = strokes[j]
        r, s = sub(b, a), sub(d, c)
        det = cross(r, s)
        require(det != O, "maximal runs should not overlap")
        t = cross(sub(c, a), s) / det
        p = add(a, (t * r[0], t * r[1]))
        vertices[i].add(p)
        vertices[j].add(p)

    index = {}
    atoms, edges = [], []
    for line, vs in enumerate(vertices):
        points = sorted(vs)
        ids = [index.setdefault(p, len(index)) for p in points]
        for a, b, u, v in zip(points, points[1:], ids, ids[1:]):
            atoms.append((a, b))
            edges.append((u, v, line))
    return atoms, edges, len(index)


def edge_sets(edges, rows, count):
    """Enumerate every cover with zero or two odd-degree vertices.

    Singleton rows force their edges. In each component of the remaining
    graph, a spanning tree gives a unique parity correction for any allowed
    endpoints. The fundamental cycles account for every other correction.
    """
    fixed = 0
    for r in rows:
        if r.bit_count() == 1:
            fixed |= r
    need = sorted((r for r in rows if not r & fixed), key=int.bit_count)

    adjacent = [[] for _ in range(count)]
    odd = 0
    for i, (a, b, _) in enumerate(edges):
        if fixed >> i & 1:
            odd ^= (1 << a) | (1 << b)
        else:
            adjacent[a].append((b, i))
            adjacent[b].append((a, i))

    root = [-1] * count
    path = [0] * count
    tree = 0
    rest = set()
    for start in range(count):
        if root[start] >= 0:
            continue
        root[start] = start
        queue = [start]
        parity = 0
        for v in queue:
            parity ^= odd >> v & 1
            for w, i in adjacent[v]:
                if root[w] == -1:
                    root[w] = start
                    path[w] = path[v] | (1 << i)
                    tree |= 1 << i
                    queue.append(w)
        if parity:
            rest.add(start)

    base = fixed
    for bit in bits(odd):
        base ^= path[bit.bit_length() - 1]
    cycles = [0]
    for bit in bits(((1 << len(edges)) - 1) ^ tree ^ fixed):
        a, b, _ = edges[bit.bit_length() - 1]
        circuit = path[a] ^ path[b] ^ bit
        cycles += [c ^ circuit for c in cycles]

    def corrections():
        if not rest:
            yield 0
        for a, b in combinations(range(count), 2):
            if {root[a]} ^ {root[b]} == rest:
                yield path[a] ^ path[b]

    for change in corrections():
        for cycle in cycles:
            active = base ^ change ^ cycle
            if all(active & r for r in need):
                yield active


def lower_bound(edges, active):
    """A K-run drawing needs at least K straight moves.

    First join maximal runs at common endpoints only. If this leaves C
    components, at least C-1 extra moves are needed. Each split of a run
    gives one additional point where its endpoint can join the endpoints
    of other runs. At any one point those other endpoints have already
    been identified. Thus a split can decrease C by at most one.
    """
    at = defaultdict(dict)
    ids = [b.bit_length() - 1 for b in bits(active)]
    parent = list(range(len(edges)))

    def root(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    def join(i, j):
        parent[root(i)] = root(j)

    for i in ids:
        a, b, line = edges[i]
        for v in (a, b):
            inc = at[v]
            if line in inc:
                j = inc[line]
                join(i, j)
                inc[line] = -1
            else:
                inc[line] = i

    ends = 0
    for inc in at.values():
        tips = [i for i in inc.values() if i >= 0]
        ends += len(tips)
        for j in tips[1:]:
            join(tips[0], j)
    components = len({root(i) for i in ids})

    # Test whether any continuous walk at all can cover the chosen edges.
    first = {}
    for i in ids:
        for v in edges[i][:2]:
            join(first.setdefault(v, i), i)
    if any(root(i) != root(ids[0]) for i in ids):
        return None
    return ends // 2 + components - 1


def accelerated(program, n, edges, clauses):
    """Run the faster C++ parity enumeration on the same exact graph."""
    lines = [f"{n} {len(edges)} {len(clauses)}"]
    lines.extend(f"{u} {v} {line}" for u, v, line in edges)
    for row in clauses:
        ids = [str(b.bit_length() - 1) for b in bits(row)]
        lines.append(f"{len(ids)} " + " ".join(ids))
    result = subprocess.run(
        [program], input="\n".join(lines) + "\n", text=True,
        stdout=subprocess.PIPE, check=True
    )
    return tuple(map(int, result.stdout.split()))


def prove(data, program=None):
    candidates, rows = options(data, True)
    labels = groups(candidates)
    viable = []
    for g in sorted(set(labels)):
        mask = sum(1 << i for i, h in enumerate(labels) if h == g)
        if all(mask & row for row in rows):
            viable.append([s for s, h in zip(candidates, labels) if h == g])
    require(viable, "no single legal component covers all seams")

    # Apart from a path's two endpoints, each atom is used fully or not at
    # all. A partial terminal interval can be extended straight to the next
    # vertex. If both ends occupy the same atom, fill the intervening gap
    # instead. This preserves coverage, never retraces and adds no move.
    bounds = []
    total = connected = closed = 0
    for runs in viable:
        atoms, edges, n = split_strokes(runs)
        _, clauses = options(data, True, atoms)
        if program is not None:
            size, count, bound, loops = accelerated(program, n, edges, clauses)
            total += size
            connected += count
            closed += loops
            if count:
                require(bound > 0, "empty lower bound")
                bounds.append(bound)
            continue
        for m in edge_sets(edges, clauses, n):
            total += 1
            bound = lower_bound(edges, m)
            if bound is not None:
                bounds.append(bound)
                connected += 1
    require(bounds, "no admissible path")
    print("Covering edge sets with admissible parity", total)
    print("Connected edge sets", connected)
    if program is not None:
        print("Connected sets with no odd vertices", closed)
    return min(bounds)


def certify(layout, program):
    print("Layout", layout)
    folder = Path(__file__).resolve().parent
    cert = json.loads((folder / f"{layout}.json").read_text())
    verify(cert)
    doc = json.loads((folder / f"paths-{layout}.json").read_text())
    route = next(v for v in doc["variants"] if v.get("no_retrace") and v["outline"])
    n, _ = check(cert, route)
    require(n == 1, "expected one pencil path")
    size = len(route["paths"][0]) - 1
    bound = prove(cert, program)
    require(size == bound, f"{size} moves do not match the lower bound {bound}")
    print("PASS. Minimum straight moves for one path without retracing", size)

if __name__ == "__main__":
    if len(sys.argv) == 1:
        certify("180", None)
    elif len(sys.argv) == 2:
        for layout in ("172", "180"):
            certify(layout, Path(sys.argv[1]).resolve())
    else:
        raise SystemExit("Specify one compiled moves.cpp program or no arguments.")
