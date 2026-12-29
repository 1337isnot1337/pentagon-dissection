"""Exact finite checks of the geometry and coefficients in Reflections.md."""
from collections import Counter
from itertools import product

from verify import K, ONE, mirror, rotate, require, add, sub, cross


def neg(x):
    return -x[0], -x[1]


def powers(n):
    return [rotate((ONE, K()), j) for j in range(n)]


def segments():
    points = powers(5)
    return [(p, points[(k+1) % 5]) for k, p in enumerate(points)]


def frames():
    # Test every orthogonal map sending one pentagon edge direction to
    # another. For each sign use a rotation, with or without reflection.
    count = 0
    for j, sign, reflect in product(range(5), (1, -1), (0, 1)):
        def g(x):
            y = rotate(mirror(x) if reflect else x, j)
            return y if sign == 1 else neg(y)

        seen = set()
        for p, q in segments():
            a, b = g(p), g(q)
            seen.add((a, b))
            if sign < 0:
                a, b = neg(a), neg(b)
            if reflect:
                a, b = b, a
            require((a, b) in segments(), "endpoint sign")
            # Verify the normalized negative-frame binomial identity.
            if sign < 0:
                m = neg(add(p, q))
                require(add(q, m) == neg(p) and add(p, m) == neg(q), "negative frame")
            count += 1
        require(len(seen) == 5, "repeated side")
    print("PASS", count, "side and frame combinations.")


def directions():
    sides = segments()
    common = set(range(5))
    for j, (p, q) in enumerate(sides):
        u, v = sides[(j+1) % 5]
        vectors = (sub(p, q), sub(u, v), sub(add(p, q), add(u, v)))
        used = set()
        for w in vectors:
            idx, = [i for i, (a, b) in enumerate(sides) if cross(w, sub(a, b)) == K()]
            used.add(idx)
        require(len(used) == 3, "parallel factors")
        common &= used
    require(not common, "common divisor direction")
    print("PASS no direction occurs in all five adjacent products.")


def mixed():
    # The formal monomials record exponents of two independent rotations.
    def multiply(p, q):
        r = Counter()
        for (a,b), u in p.items():
            for (c,d), v in q.items():
                r[a+c,b+d] += u*v
        return {k: val for k, val in r.items() if val}

    def adj(p):
        return {(-a,-b): v for (a,b),v in p.items()}

    def difference(p, q):
        r = Counter(p)
        r.subtract(q)
        return {k: val for k, val in r.items() if val}

    one = {(0,0): 1}
    x = {**one, (1,0): 1}
    y = {**one, (0,1): 1}
    a = {**x, **y}
    result = difference(multiply(a, adj(a)), one)
    expected = multiply(multiply(x, adj(y)), {**one, (-1,1): 1})
    require(result == expected, "three-plus-one determinant")
    result = difference(multiply(x, adj(x)), multiply(y, adj(y)))
    expected = multiply({(1,0): 1, (0,1): -1}, {**one, (-1,-1): -1})
    require(result == expected, "two-plus-two determinant")
    print("PASS both Laurent polynomial factorizations.")


if __name__ == "__main__":
    frames()
    directions()
    mixed()
