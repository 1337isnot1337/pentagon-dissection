#!/usr/bin/env python3
"""Exact tests for the remaining parallel mirror in Classes, case III.

P has vertices z^j where z = exp(2*pi*i/5). The four isometries are
x, z^2*x, z^3*conj(x), -A-conj(x). See Parallel.md.
"""

# A is between the first two numbers divided by 1000.
# Start near the third number divided by 100.
CASES = [
    (230, 273, 60, "2220 22245 2227 225 235 28 29"),
    (273, 359, 90, "3 40 4420 44245 4427 445 47"),
    (359, 403, 75, "0 45 450 4545 457 55 550 5545 557 6 7"),
    (403, 577, 90, "0 45 454 55 554 6 7"),
    (577, 751, 99, "2 3 40 445 4454 47 50 545 57"),
    (751, 925, 96, "0 42 424 45 52 524 55 6 7"),
    (925, 1272, 90, "422 4235 428"),
    (1272, 1620, 43, "0"),
]

# A point is sign*z^j times p or its conjugate, plus A*sum(m_i*z^i).
P = (1, 0, False, (0, 0, 0, 0, 0))


def symmetry(x, k, flip):
    """Apply z^k times the identity or conjugation."""
    s, j, conjugated, m = x
    d = -1 if flip else 1
    w = tuple(m[(d * (i - k)) % 5] for i in range(5))
    return s, (k + d * j) % 5, conjugated ^ flip, tuple(a - w[4] for a in w)


def mirror(x):
    s, j, conjugated, m = symmetry(x, 0, True)
    return -s, j, conjugated, (-1 - m[0], *(-a for a in m[1:]))


def site(word):
    x = P
    for i, digit in enumerate(word):
        if i:
            x = mirror(x)
        k, flip = divmod(int(digit), 2)
        x = symmetry(x, k, bool(flip))
    return x


def negative(a, b):
    """Test a+b*tau < 0, where tau = (sqrt(5)-1)/2."""
    c = 2 * a - b
    if b == 0:
        return c < 0
    if not c or c * b > 0:
        return b < 0
    return (c * c > 5 * b * b) == (c < 0)


# Pairs representing 2*Re(z^i) in the basis 1,tau.
COEFF = [(2, 0), (0, 1), (-1, -1), (-1, -1), (0, 1)]


def status(x, lo, hi, seed):
    """Return 1 if safely inside, -1 if safely outside, 0 if undecided."""
    s, j, _, m = x
    inside = True
    for k in range(5):
        # 1000 * (1+tau + 2*Re(z^k*x)) at the real seed.
        ends = []
        for h in (lo, hi):
            a, b = COEFF[(j + k) % 5]
            u, v = 1000 + 10 * s * seed * a, 1000 + 10 * s * seed * b
            for i, c in enumerate(m):
                r, t = COEFF[(i + k) % 5]
                u += h * c * r
                v += h * c * t
            ends.append((u, v))
        if all(negative(a, b) for a, b in ends):
            return -1
        if not all(negative(-a, -b) for a, b in ends):
            inside = False
    return int(inside)


def equations(lo, hi, seed, words):
    def where(y):
        return status(y, lo, hi, seed)

    for word in words.split():
        x = site(word)
        assert where(x) == 1
        options = (x, symmetry(x, 3, False), symmetry(x, 3, True), mirror(x))
        # T lies in P and in the image of P under the mirror.
        yield [y for y in options if where(y) >= 0 and where(mirror(y)) >= 0]


def conflict(rows):
    """Each row must contain exactly one true entry."""
    known = {}
    while True:
        old = len(known)
        for row in rows:
            ones = sum(known.get(y, 0) for y in row)
            unknown = [y for y in row if y not in known]
            if ones > 1 or (not ones and not unknown):
                return True
            if ones:
                for y in unknown:
                    known[y] = 0
            elif len(unknown) == 1:
                known[unknown[0]] = 1
        if len(known) == old:
            return False


def check():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    assert not conflict([[1, 2], [1], [2, 3]])
    assert conflict([[1, 2], [1], [2]])
    assert conflict([[]])
    assert not negative(0, 0) and negative(1, -2) and not negative(-1, 2)
    assert negative(123, -200) and negative(-62, 100)
    last = 230
    total = 0
    for lo, hi, seed, words in CASES:
        assert lo == last and hi > lo
        rows = list(equations(lo, hi, seed, words))
        assert conflict(rows)
        for word in words.split():
            x = site(word)
            assert mirror(mirror(x)) == x
            assert symmetry(symmetry(x, 3, True), 3, True) == x
        last = hi
        total += len(rows)
        print(lo, hi, "conflict in", len(rows), "equations")
    assert last == 1620
    print(len(CASES), "intervals,", total, "equations, no possible assignment")


if __name__ == "__main__":
    check()
