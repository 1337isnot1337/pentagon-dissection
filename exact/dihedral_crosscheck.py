"""Expand by columns, change the reduction map, and reverse the term order."""

from itertools import product
from collections import Counter
import dihedral as d
from random import Random

rng = Random(552241)
# R^i S^j
G = list(product(range(5), range(2)))


def compose(g, h):
    return ((g[0] + (-1) ** g[1] * h[0]) % 5, g[1] ^ h[1])


def inverse(g):
    return ((-((-1) ** g[1]) * g[0]) % 5, g[1])


def char(j):
    return tuple(int(j % 5 == i) - int(j % 5 == 4) for i in range(4))


def inc(row, j):
    return tuple(u + v for u, v in zip(row, char(j)))


def fresh(h, a):
    L = (
        [(0, 0), (1, 0), (0, 1), (h, 1)]
        if a is None
        else [(0, 0), (0, 1), (a, 0), (h, 1)]
    )
    # Expand by permuting *columns* and receiving a row g=L*h.
    poly = Counter()

    def dfs(col, rows, w, x):
        if col == 10:
            poly[x] += w
            return
        for action, t in enumerate(L):
            g = compose(t, G[col])
            if g in rows:
                continue
            order = sum(a > g for a in rows)
            if action > 1:
                j, flip = inverse(g)
                k = 2 * (action - 2) + flip
                v = x[:k] + (inc(x[k], j),) + x[k + 1 :]
            else:
                v = x
            dfs(col + 1, rows + [g], w * (-1) ** order, v)

    dfs(0, [], 1, ((0, 0, 0, 0),) * 4)
    return {k: w for k, w in poly.items() if w}


def power(c, k):
    return tuple(sum(t * char(i + k)[j] for i, t in enumerate(c)) for j in range(4))


def times(c, x):
    return tuple(sum(v * power(c, j)[i] for j, v in enumerate(x)) for i in range(4))


def conj(c):
    return tuple(sum(v * char(-j)[i] for j, v in enumerate(c)) for i in range(4))


def audit(h, a):
    e = fresh(h, a)
    assert e == d.expansions(h, a)

    def test_row(r):
        g = tuple(tuple(conj(t)) for t in (r[1], r[0], r[3], r[2]))
        assert d.star(r) == g

    for r in e:
        test_row(r)
    print("second expansion matches", h, a, len(e), flush=True)
    return e


for _ in range(600):
    x = tuple(rng.randrange(-42, 42) for j in range(8))
    assert d.mul(x[:4], x[4:]) == times(x[:4], x[4:])
    assert d.inv(x[:4]) == conj(x[:4])
cases = [(None, h) for h in range(3)] + [(0, 1), (1, 1), (1, 2), (1, 4)]
for a, h in cases:
    audit(h, a)

# Change the reduction map, reverse insertion order, rescale each normal
# elimination by a common nonzero field element. Zero rows still compare.
d.Z = 9
d.reduce.cache_clear()


def normal(r, basis):
    for j, b in basis:
        left = tuple(d.mul(x, b[j]) for x in r)
        right = tuple(d.mul(x, r[j]) for x in b)
        r = d.diff(right, left)
    return r


def reverse(h, a):
    return dict(reversed(list(fresh(h, a).items())))


d.normal = normal
d.expansions = reverse
d.main()
