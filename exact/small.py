#!/usr/bin/env python3
"""Enumerate convex subdivisions and test congruence of four tiles.

All arithmetic and output counts are integral. Run without arguments.
See Small.md for the geometric reductions and completeness proof.
"""

from collections import Counter
from functools import cache
from itertools import combinations, permutations, product


# Each interior event is (list of continuing segments, list of terminations).
def events(m, faces):
    universe = tuple(range(m))
    patterns = []
    for n in range(2, m + 1):
        for incident in combinations(universe, n):
            pairs = frozenset(combinations(incident, 2))
            for k in range(int(n == 2), n + 1):
                for going in combinations(incident, k):
                    ends = tuple(i for i in incident if i not in going)
                    patterns.append(((going, ends), pairs))

    def generate(ix, spec, used, degs, remain):
        # Each +1 of face surplus uses at least one pair of cuts.
        # A deficit of one needs at least three pairs at a free junction.
        free = m * (m - 1) // 2 - len(used)
        if remain > free or -3 * remain > free:
            return
        if remain == 0:
            if unseen(spec):
                yield spec
        if not free:
            return
        for j in range(ix, len(patterns)):
            (going, ends), pairs = patterns[j]
            if used & pairs or any(degs[i] >= 2 for i in ends):
                continue
            more = list(degs)
            for i in ends:
                more[i] += 1
            if sum(more) > 2 * m - 3:
                continue
            yield from generate(
                j + 1, spec + ((going, ends),), used | pairs, more, remain - len(going) + 1
            )

    seen = set()

    def unseen(spec):
        # One representative modulo all permutations of seam names.
        def perm(p):
            return tuple(
                sorted(
                    tuple(tuple(sorted(p[i] for i in side)) for side in pair) for pair in spec
                )
            )

        canon = min(perm(p) for p in permutations(universe))
        if canon in seen:
            return False
        seen.add(canon)
        return True

    yield from generate(0, (), frozenset(), [0] * m, faces - 1 - m)


def line_orders(spec, i):
    on = [j for j, (a, b) in enumerate(spec) if i in a]
    ends = [j for j, (a, b) in enumerate(spec) if i in b]
    while len(ends) < 2:
        ends.append(-2 * i - len(ends) - 1)
    for p in permutations(on):
        # With two free tips we may orient this line either way.
        if ends[0] < 0 and p[::-1] < p:
            continue
        yield (ends[0], *p, ends[1])


def rotations(through, stop):
    # A dart is encoded by a signed line name ±(i+1), positive in line order.
    if through:
        i = through[0] + 1
        for perm in permutations(through[1:]):
            for signs in product((1, -1), repeat=len(perm)):
                first = (i,) + tuple(s * (k + 1) for k, s in zip(perm, signs))
                init = first + tuple(-x for x in first)

                def insert(row, idx):
                    if idx == len(stop):
                        yield row
                        return
                    for pos in range(1, len(row) + 1):
                        yield from insert(row[:pos] + (stop[idx],) + row[pos:], idx + 1)

                yield from insert(init, 0)
    else:
        for perm in permutations(stop[1:]):
            yield (stop[0], *perm)


def rotations_on_graph(m, spec):
    """All local cyclic orders consistent with a planar drawing of the cuts."""
    for words in product(*(line_orders(spec, i) for i in range(m))):
        nxt = {}
        cyclic = []
        leaves = {}
        for k, path in enumerate(words, 1):
            for u, v in zip(path, path[1:]):
                nxt[u, k] = v
                nxt[v, -k] = u
            if path[0] < 0:
                leaves[path[0]] = k
            if path[-1] < 0:
                leaves[path[-1]] = -k
        for j, (thr, end) in enumerate(spec):
            stop = tuple(i + 1 if j == words[i][0] else -i - 1 for i in end)
            cyclic.append(tuple(rotations(thr, stop)))
        con = {}

        def label(v, n):
            if v in con:
                return
            con[v] = n
            for (u, d), w in nxt.items():
                if v == u:
                    label(w, n)

        for i, d in sorted(nxt):
            if i not in con:
                label(i, i)
        components = set(con.values())
        if set(con[v] for v in leaves) != components:
            continue
        # Walk the faces on the left of the outgoing darts.
        for rotation in product(*cyclic):
            after = {
                (i, -x): p[k - 1] for i, p in enumerate(rotation) for k, x in enumerate(p)
            }
            for v, t in leaves.items():
                after[v, -t] = t
            used = set()
            ext = []
            faces = 0
            for start in nxt:
                if start in used:
                    continue
                u, d = start
                face = []
                while (u, d) not in used:
                    used.add((u, d))
                    if u < 0:
                        face.append(u)
                    u = nxt[u, d]
                    d = after[u, d]
                faces += 1
                if face:
                    ext.append(tuple(face))
            if len(ext) != len(components):
                continue
            if len(con) - len(nxt) // 2 + faces != 2 * len(components):
                continue
            yield ext, nxt, after, leaves


def cyclic(seq):
    pos = seq.index(min(seq))
    return seq[pos:] + seq[:pos]


def outsides(ext):
    # Left walks run clockwise on each component's outer face. Insert the
    # other components into gaps in all orders, keeping each cycle intact.
    cycles = [cyclic(e[::-1]) for e in ext]
    ans = set()
    for rest in permutations(cycles[1:]):
        batch = {cycles[0]}
        for part in rest:
            batch = {
                cyclic(q[:i] + part[j:] + part[:j] + q[i:])
                for q in batch
                for i in range(len(q))
                for j in range(len(part))
            }
        ans.update(batch)
    return sorted(ans)


def layout(order, nxt, after, leaves):
    """Walk all faces, recording a boundary gap i as ~i = -1-i."""
    to = {v: (k, order[(k + 1) % len(order)]) for k, v in enumerate(order)}
    visited = set()
    result = []
    for start in nxt:
        if start in visited:
            continue
        path = []
        u, d = start
        while (u, d) not in visited:
            visited.add((u, d))
            v = nxt[u, d]
            if v >= 0:
                u, t = v, after[v, d]
                path.append((d, t, v))
            else:
                k, u = to[v]
                t = leaves[u]
                path.append((d, t, ~k))
            d = t
        result.append(path)
    return result


def branches(m, faces):
    for spec in events(m, faces):
        for ext, nxt, after, leaves in rotations_on_graph(m, spec):
            for order in outsides(ext):
                graph = layout(order, nxt, after, leaves)
                if len(graph) != faces:
                    continue
                yield spec, order, graph, tuple(abs(leaves[v]) - 1 for v in order)


def arrays(n, total, limit=2):
    if n == 0:
        if total == 0:
            yield ()
        return
    for i in range(max(0, total - limit * (n - 1)), min(limit, total) + 1):
        for p in arrays(n - 1, total - i, limit):
            yield (i,) + p


def real_gaps(l, ids, blocked):
    # Only endpoints of different lines with no previous contact can coincide.
    for subset in range(1, 1 << l):
        num = subset.bit_count()
        if num < 3:
            continue
        taken = set(blocked)
        pos = tuple(k for k in range(l) if subset >> k & 1)
        ok = True
        for j, i in enumerate(pos):
            start = pos[j - 1]
            if start > i:
                start -= l
            for u, v in combinations((ids[t] for t in range(start + 1, i + 1)), 2):
                pair = tuple(sorted((u, v)))
                if u == v or pair in taken:
                    ok = False
                    break
                taken.add(pair)
            if not ok:
                break
        if ok:
            yield pos


def borders(spec, order, graph, ids, copies=4):
    """Between successive tips allow coincidence, or a gap with 0, 1 or 2 corners."""
    L = len(order)
    blocked = {tuple(sorted(p)) for a, b in spec for p in combinations(a + b, 2)}
    plain = [sum(1 for d, t, v in walk if d != t or v < 0) for walk in graph]
    gaps = [tuple(~v for d, t, v in walk if v < 0) for walk in graph]
    for pos in real_gaps(L, ids, blocked):
        n = len(pos)
        for used in range(min(5, n) + 1):
            if (sum(plain) + n + 5 - used) % copies:
                continue
            for counters in arrays(n, 5 - used):
                inside = [-1] * L
                for i, t in zip(pos, counters):
                    inside[i] = t
                sizes = [
                    base + sum(inside[i] + 1 for i in group)
                    for base, group in zip(plain, gaps)
                ]
                if min(sizes) < 3 or any(c % copies for c in Counter(sizes).values()):
                    continue
                for choice in combinations(pos, used):
                    # The point just before each positive gap has a label.
                    # The label denotes a pentagon vertex, or an open side.
                    r = 0
                    groups = [None] * L
                    for j, i in enumerate(pos):
                        prev = pos[j - 1]
                        if prev > i:
                            prev -= L
                        for t in range(prev + 1, i + 1):
                            groups[t] = (i, r if i in choice else None)
                        r += int(i in choice) + inside[i]
                    assert r == 5
                    yield inside, groups


def expand(m, spec, graph, inside, groups):
    # v=0...I-1 interior, v=I...I+L-1 leaf group, then unsplit corners.
    I, L = len(spec), len(groups)
    corner = {}
    arcs = {}
    r = 0
    for i, w in enumerate(inside):
        a = I + groups[i][0]
        b = I + groups[(i + 1) % L][0]
        path = []
        if w >= 0:
            if groups[i][1] is not None:
                assert groups[i][1] == r
                corner[a] = r
                r += 1
            for j in range(w):
                path.append((a, I + L + r, m + 1 + (r - 1) % 5))
                a = I + L + r
                corner[a] = r
                r += 1
            path.append((a, b, m + 1 + (r - 1) % 5))
        arcs[i] = path
    assert r == 5

    def end(v):
        if v >= 0:
            return v
        return I + groups[(~v + 1) % L][0]

    walks = []
    for walk in graph:
        u = end(walk[-1][-1])
        seq = []
        for d, t, v in walk:
            a = v if v >= 0 else I + groups[~v][0]
            seq.append((u, a, d))
            if v < 0:
                seq.extend(arcs[~v])
            u = end(v)
        if len({v for v, w, d in seq}) != len(seq):
            return
        if any(a == b or a != seq[j - 1][1] for j, (a, b, d) in enumerate(seq)):
            return
        starts = [j for j, (a, b, d) in enumerate(seq) if d != seq[j - 1][2]]
        if len(starts) < 3:
            return
        j = starts[0]
        walks.append(seq[j:] + seq[:j])
    return tuple(Cell(p, corner) for p in walks)


def diameters(labels):
    # Only nonadjacent pentagon vertices attain the pentagon diameter.
    return sum((i - j) % 5 in (2, 3) for i, j in combinations(labels, 2))


class Cell:
    def __init__(self, path, corner):
        self.points = frozenset(u for u, v, d in path)
        self.vertices = frozenset(corner[u] for u in self.points if u in corner)
        self.word = tuple(d for j, (u, v, d) in enumerate(path) if d != path[j - 1][2])
        self.kind = len(self.word), diameters(self.vertices)


def colorings(cells, copies=4):
    """Form unordered pairs. Their order within a tile is fixed by the reference."""
    if len(cells) == copies:
        yield tuple((a,) for a in cells)
        return
    assert len(cells) == 2 * copies

    def form(a, b):
        return a.kind, b.kind, len(a.points & b.points), diameters(a.vertices | b.vertices)

    def extend(rest, kind):
        if not rest:
            yield ()
            return
        u = rest[0]
        for j in range(1, len(rest)):
            v = rest[j]
            for a, b in ((u, v), (v, u)):
                if form(a, b) == kind:
                    for more in extend(rest[1:j] + rest[j + 1 :], kind):
                        yield ((a, b),) + more

    a = cells[0]
    for j, b in enumerate(cells[1:], 1):
        kind = form(a, b)
        if kind[2] > 1:
            continue
        rest = cells[1:j] + cells[j + 1 :]
        if sorted(p.kind for p in rest) != sorted(kind[:2] * (copies - 1)):
            continue
        for more in extend(rest, kind):
            yield ((a, b),) + more


@cache
def direction(d, m):
    """In units of 36 degrees, relative to the directed first outside edge."""
    i = abs(d)
    constant = 5 * int(d < 0) + (2 * (i - m - 1) if i > m else 0)
    return tuple(int(j == i) for j in range(1, m + 1)) + (constant,)


def equations(src, dst, m):
    """One translation-free system for each cyclic match with either handedness."""
    for s in (1, -1):
        for shifts in product(*(range(len(u.word)) for u in src)):
            rows = []
            for u, v, k in zip(src, dst, shifts):
                for i, d in enumerate(u.word):
                    x = direction(d, m)
                    y = direction(s * v.word[(k + s * i) % len(v.word)], m)
                    rows.append(tuple(a - s * b for a, b in zip(y, x)))
            # Every row is the same unknown placement angle modulo ten.
            yield [tuple(x - y for x, y in zip(r, rows[0])) for r in rows[1:]]


def add_rows(basis, rows):
    """Triangularize integer congruences, reducing only constants mod ten."""
    b = list(basis)
    for x in rows:
        for j, y in enumerate(b):
            if not x[j]:
                continue
            # Integer row operations preserve the solution set on the circle.
            while y is not None and x[j]:
                q = x[j] // y[j]
                x = tuple(a - q * c for a, c in zip(x, y))
                if x[j]:
                    x, y = y, x
            if x[j]:
                y = tuple(-a for a in x) if x[j] < 0 else x
                b[j] = y[:-1] + (y[-1] % 10,)
                break
            b[j] = y
        else:
            if x[-1] % 10:
                return None
    return tuple(b)


def possible(tiles, m):
    def search(j, b):
        if j == len(tiles):
            return True
        for rows in equations(tiles[0], tiles[j], m):
            trial = add_rows(b, rows)
            if trial is not None and search(j + 1, trial):
                return True
        return False

    return search(1, (None,) * m)


def check(m, faces):
    """Count encodings, encodings with a grouping, and ordered groupings tried."""
    layouts = selected = tried = 0
    for spec, order, graph, ids in branches(m, faces):
        for inside, groups in borders(spec, order, graph, ids):
            cells = expand(m, spec, graph, inside, groups)
            if not cells:
                continue
            # A convex cell cannot contain the triangle on any three corners.
            if any(len(c.vertices) > 2 for c in cells):
                continue
            if any(v % 4 for v in Counter(c.kind for c in cells).values()):
                continue
            layouts += 1
            seen = False
            for tiles in colorings(cells):
                tried += 1
                seen = True
                if possible(tiles, m):
                    print([[(u.word, u.points, u.vertices) for u in tile] for tile in tiles])
                    raise ValueError("surviving direction system")
            selected += int(seen)
    return layouts, selected, tried


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Please enable assertions")
    for m, f in [(2, 4), (3, 4), (4, 4), (4, 8), (5, 4)]:
        print(m, f, *check(m, f), flush=True)
