"""Exact check of the two placement tables in Dihedral.md.

The columns index 1, R, ..., R^4, S, SR, ..., SR^4.
An exponent row acts on (b, conjugate(b), c, conjugate(c)).
The coefficients are integers in the basis 1, Z, Z^2, Z^3.
"""

from collections import Counter, defaultdict
from functools import lru_cache
from itertools import product
from math import gcd

P = 11
Z = 3  # reduction mod 11 only

O = (0, 0, 0, 0)
U = (1, 0, 0, 0)
z = (U, (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1), (-1, -1, -1, -1))


def sub(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return a - e, b - f, c - g, d - h


def minus(x):
    return sub(O, x)


@lru_cache(maxsize=48000)
def mul(x, y):
    if x == O or y == O:
        return O
    if x == U:
        return y
    if y == U:
        return x
    a, b, c, d = x
    e, f, g, h = y
    i = b * h + c * g + d * f
    return (
        a * e + c * h + d * g - i,
        a * f + b * e + d * h - i,
        a * g + b * f + c * e - i,
        a * h + b * g + c * f + d * e - i,
    )


def diff(r, s):
    return tuple(map(sub, r, s))


def canon(r):
    f = gcd(*(x for a in r for x in a))
    if f <= 1:
        return r
    return tuple(tuple(x // f for x in a) for a in r)


def normal(r, basis):
    """A fixed linear map with kernel the span of the basis rows."""
    for j, b in basis:
        r = tuple(sub(mul(x, b[j]), mul(a, r[j])) for x, a in zip(r, b))
    return r


def extend(basis, rows):
    for r in rows:
        if len(basis) == 4:
            return basis
        r = normal(r, basis)
        for j, c in enumerate(r):
            if c != O:
                basis = basis + ((j, canon(r)),)
                break
    return basis


def expansions(h, mirror=None):
    """Rotation pair for None. Mirror pair with direct phase Z^mirror otherwise."""
    rows = []
    # The frames of a block have the form S^i R^j.
    for i in range(2):
        s = 1 - 2 * i
        for j in range(5):
            a = 5 * i + j
            b = 5 * i + (j - s) % 5
            c = 5 * (1 - i) + j
            d = 5 * (1 - i) + (j - s * h) % 5
            if mirror is not None:
                b = 5 * (1 - i) + j
                c = 5 * i + (j - s * mirror) % 5
            # The two ten-bit masks mark the rows contributing b and c.
            rows.append(
                ((a, 0), (b, 0), (c, 1 << (5 * i + j)), (d, 1 << (5 * i + j + 10)))
            )
    counts = Counter()

    def extend(i, cols, e, parity):
        if i == 10:
            counts[e] += parity
            return
        for k, x in rows[i]:
            if cols >> k & 1 == 0:
                extend(
                    i + 1,
                    cols | (1 << k),
                    e | x,
                    (-parity if (cols >> k).bit_count() % 2 else parity),
                )

    extend(0, 0, 0, 1)

    def read(v):
        # Bit j contributes Z^(-j), with Z^4=-1-Z-Z^2-Z^3.
        return tuple((v >> (-j % 5) & 1) - (v >> 1 & 1) for j in range(4))

    terms = Counter()
    for bits, s in counts.items():
        powers = tuple(read(bits >> (5 * j)) for j in range(4))
        terms[powers] += s
    return {r: w for r, w in terms.items() if w}


def points():
    # Representatives of nonzero vectors up to a common nonzero scalar.
    for j in range(4):
        for t in product(range(P), repeat=3 - j):
            yield (0,) * j + (1,) + t


def inv(c):
    a, b, d, e = c
    return a - b, -b, e - b, d - b


def star(r):
    return tuple(inv(r[j ^ 1]) for j in range(4))


@lru_cache(None)
def reduce(c):
    a, b, d, e = c
    return (a + Z * (b + Z * (d + Z * e))) % P


def row_mod(r):
    return tuple(map(reduce, r))


def at(v, r):
    return sum(j * k for j, k in zip(v, r)) % P


def screens(d):
    # Sum integer coefficients by the pair of residues of a row and its star.
    table = [(*row_mod(r), *row_mod(star(r)), s) for r, s in d.items()]
    for v in points():
        x, y, z, t = v
        groups = [0] * (P * P)
        for a, b, c, f, g, h, j, k, w in table:
            groups[
                (a * x + b * y + c * z + f * t) % P * P
                + (g * x + h * y + j * z + k * t) % P
            ] += w
        if not any(groups):
            yield v


def buckets(d, v):
    t = defaultdict(list)
    for r, w in d.items():
        t[at(v, row_mod(r)), at(v, row_mod(star(r)))].append((r, w))
    return t.values()


def gradients(groups):
    """Each group is a union of complete cancellations. Sum signed exponents."""
    for group in groups:
        assert sum(w for r, w in group) == 0
        r = tuple(
            tuple(sum(w * r[j][k] for r, w in group) for k in range(4))
            for j in range(4)
        )
        if any(any(c) for c in r):
            yield r
            yield star(r)


def targets(h, mirror=None):
    if mirror is not None:
        # BA^{-1} is a reflection, or both AS and B are reflections.
        t = z[(h + mirror) % 5]
        yield ((U, t, minus(U), minus(t)),)
        yield (U, z[mirror], O, O), (O, O, U, z[h])
    else:
        # F and GR^{-1}, or FR^{-1} and G, are reflections.
        yield (U, U, O, O), (O, O, U, z[(h + 1) % 5])
        yield (U, z[1], O, O), (O, O, U, z[h])
        if h == 1:
            yield (O, minus(z[1]), U, O), (minus(z[-1]), O, O, U)


def prove(groups, basis, goals, calls):
    # The zero test after reduction is linear, so the same normal
    # form on two exponent rows means equality on this subspace.
    calls[len(basis)] += 1
    if any(len(extend(basis, pair)) == len(basis) for pair in goals):
        return
    for group in groups:
        left = Counter()
        for r, w in group:
            left[normal(r, basis)] += w
        if any(left.values()):
            pivot = next(r for r in left if left[r])
            # One of these opposite signs must have exactly the same exponent.
            assert any(left[r] * left[pivot] < 0 for r in left)
            for r in left:
                if left[r] * left[pivot] < 0:
                    eq = diff(r, pivot)
                    new = extend(basis, (eq, star(eq)))
                    assert len(new) > len(basis)
                    prove(groups, new, goals, calls)
            return
    raise AssertionError(("exception", basis))


def run(h, mirror, expected):
    d = expansions(h, mirror)
    assert sum(d.values()) == 0
    vlist = list(screens(d))
    assert (len(d), len(vlist)) == expected
    goals = list(targets(h, mirror))
    nodes = Counter()
    for v in vlist:
        groups = sorted(buckets(d, v), key=len)
        base = extend((), gradients(groups))
        prove(groups, base, goals, nodes)
    label = f"mirror {mirror}" if mirror is not None else "rotation"
    print(
        f"{label}, h={h}: {len(d)} exponents, {len(vlist)} residues, {sum(nodes.values())} nodes",
        flush=True,
    )


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    for i, u in enumerate(z):
        assert inv(u) == z[-i] and reduce(u) == pow(Z, i, P)
        for j, v in enumerate(z):
            assert mul(u, v) == z[(i + j) % 5]
    assert len(set(points())) == 1464
    for h, expected in enumerate([(6660, 24), (1080, 27), (800, 24)]):
        run(h, None, expected)
    for a, h, count in [(0, 1, 1360), (1, 1, 410), (1, 2, 320), (1, 4, 410)]:
        run(h, a, (count, 144))


if __name__ == "__main__":
    main()
