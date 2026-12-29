"""Small support graphs and short-orbit equations for 144-degree turns."""
from collections import Counter
from itertools import combinations

import axial
import coast
import pentagram
import support144 as side


def graphs(limit):
    """Grow the exterior component. Fill a deficient degree first when possible."""
    visited = set()

    def extend(g, cost):
        if g in visited:
            return
        visited.add(g)
        best = None
        neighbors = set()
        for p in sorted(g):
            adjacent = side.neighbors(p)
            missing = adjacent-g
            neighbors.update(missing)
            if p in side.OUT:
                continue
            need = side.cost(p)-len(adjacent & g)
            if need > 0:
                choices = [(sum(map(side.cost, a)), a)
                           for a in combinations(sorted(missing), need)]
                choices = [(w, a) for w, a in choices if cost+w <= limit]
                if not choices:
                    return
                if best is None or len(choices) < len(best):
                    best = choices
        if best is not None:
            for w, a in best:
                yield from extend(g.union(a), cost+w)
            return
        if side.possible(g):
            yield cost, g
        if cost < limit:
            for q in sorted(neighbors):
                if cost+side.cost(q) <= limit:
                    yield from extend(g | {q}, cost+side.cost(q))

    yield from extend(side.OUT | {side.X, side.Y}, 4)


def sides(g):
    labels = set()
    for kind, x, y in g:
        p = 1, (0, 2, 1)[kind], x, y
        labels.update((p, coast.mirror_line(p)))
    return frozenset(labels)


def axes(g):
    return frozenset((0, j % 5, 2*(x+y), 2*y)
                     for node in g for j, x, y in axial.labels(node))


def axial_lists(limit):
    for n, g in axial.configurations(limit):
        yield axes(g)


def maximal(options):
    """Keep only inclusion-maximal source-line sets, not just maximum sizes."""
    sources = {frozenset(p for p in g if coast.turn_line(p) in g) for g in options}
    result = []
    for row in sorted(sources, key=lambda t: (-len(t), sorted(t))):
        if not any(row <= r for r in result):
            result.append(row)
    return result


def catalogue(gs, axial_limit, side_limit):
    exterior = sides(side.OUT)
    axis = list(axial_lists(axial_limit))
    slist = [sides(g) for n, g in gs if n <= side_limit]
    lines = set().union(*axis, *slist)
    ordered = sorted(exterior)+sorted(lines-exterior)
    left, right = maximal(axis), maximal(slist)
    src = sorted(set().union(*left, *right))
    codes = {p: 1 << i for i, p in enumerate(src)}
    masks = [sum(codes[p] for p in a | b) for a in left for b in right]
    return ordered, src, masks


def contradiction(rows, off, mask):
    zeros = {p & mask for p in off}
    pending = set()
    for a, b, c, d in rows:
        a, b, c, d = a & mask, b & mask, c & mask, d & mask
        if a == b or a == c or a == d:
            zeros.add(a)
        if b == c or b == d:
            zeros.add(b)
        if c == d:
            zeros.add(c)
        if a in zeros and b in zeros and c in zeros and d in zeros:
            return True
        pending.add((a, b, c, d))
    ones = set()
    while True:
        size = len(ones)+len(zeros)
        todo = []
        for row in pending:
            r = tuple(p for p in row if p not in zeros)
            if not r:
                return True
            if len(r) == 1:
                ones.add(r[0])
                continue
            forced = [t for t in r if t in ones]
            if len(forced) > 1:
                return True
            if forced:
                zeros.update(p for p in r if p != forced[0])
            else:
                todo.append(r)
        if ones & zeros:
            return True
        pending = todo
        if size == len(ones)+len(zeros):
            break

    # The remaining equations also hold modulo two. Bit zero stores the RHS.
    numbers, basis = {}, {}
    for row in pending:
        eq = 1
        for p in row:
            eq ^= 1 << numbers.setdefault(p, len(numbers)+1)
        while eq > 1:
            i = eq.bit_length()
            if i not in basis:
                basis[i] = eq
                break
            eq ^= basis[i]
        if eq == 1:
            return True
    return False


def scales(n):
    all_scales = [(a, b) for b, low, high in pentagram.rows(n)
                  for a in range(low, high+1, 2) if (a, b) != (2, 0)
                  and pentagram.ordinary(a, b, n) and pentagram.star(a, b, n)]
    return coast.ordered(all_scales)


def check_budget(gs, values, k, b, depth=3):
    lines, sources, masks = catalogue(gs, k, b)
    check = coast.Samples(lines, sources, depth)
    masks = [check.expand(m) for m in masks]
    counts = Counter()
    remaining = []

    def block(start, end, group):
        corners, off = check.system(values[start], values[end])
        counts['blocks'] += 1
        counts['tests'] += len(group)
        live = [m for m in group if not contradiction(corners, off, m)]
        if live:
            if start == end:
                remaining.append((values[start], len(live)))
            else:
                mid = (start+end)//2
                block(start, mid, live)
                block(mid+1, end, live)

    if k == 9:
        for i in range(len(values)):
            block(i, i, masks)
    else:
        # One wide block for large scales, then tighter intervals as needed.
        j = sum(coast.sign(coast.sub(a, (4, 0))) < 0 for a in values)
        if j < len(values):
            block(j, len(values)-1, masks)
        if j:
            block(0, j-1, masks)
    print(k, b, len(masks), counts['blocks'], counts['tests'], len(remaining), flush=True)
    return remaining


def run():
    n = 27
    gs = list(graphs(n-9))
    values = scales(n)
    print('Side graphs by cost', sorted(Counter(c for c, _ in gs).items()))
    print('Scales excluding a = 2', len(values))
    print('axial  side  masks  blocks  tests  open')
    failures = []
    for k in range(9, n-12, 2):
        xs = [(-4, 4), (0, 2)] if k == 9 else values
        remaining = check_budget(gs, xs, k, n-k)
        if remaining:
            failures.append((k, remaining))
    if failures:
        raise ValueError(failures)
    print('PASS. Every candidate requires more than', n, 'cuts.')


if __name__ == '__main__':
    run()
