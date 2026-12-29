"""Exact checks for the three mode spacings in Triple.md.

Z is a primitive fifth root. The variables r and t stand for the new
orientation and b/conjugate(b), respectively. No floating-point inputs.
"""

from collections import Counter, defaultdict


class Poly(dict):
    """Z^j r^k t^m, allowing negative exponents of r. Reduce Phi_5(Z)."""

    def __init__(self, terms=()):
        # terms is an iterable of (j, k, m, coefficient).
        c = defaultdict(int)
        for j, k, m, a in terms:
            j %= 5
            if j == 4:
                for i in range(4):
                    c[i, k, m] -= a
            else:
                c[j, k, m] += a
        super().__init__((u, v) for u, v in c.items() if v)

    def __add__(self, b):
        return Poly((*ijk, a) for p in (self, b) for ijk, a in p.items())

    def __neg__(self):
        return Poly((*ijk, -a) for ijk, a in self.items())

    def __sub__(self, b):
        return self + (-b)

    def __mul__(self, b):
        return Poly(
            (j + i, k + l, m + n, a * c)
            for (j, k, m), a in self.items()
            for (i, l, n), c in b.items()
        )

    def inv(self):
        """Replace Z,r by their inverses."""
        return Poly((-j, -k, m, a) for (j, k, m), a in self.items())

    def leading(self):
        return Poly((j, k, 0, a) for (j, k, m), a in self.items() if m == 2)

    def at(self, s, h):
        """Substitute s Z^h for r, where s is 1 or -1."""
        return Poly(
            (j + h * k, 0, m, a * (s if k % 2 else 1)) for (j, k, m), a in self.items()
        )


def z(j):
    return Poly([(j, 0, 0, 1)])


O, I = Poly(), z(0)
Z, r, t = z(1), Poly([(0, 1, 0, 1)]), Poly([(0, 0, 1, 1)])


class Mat(tuple):
    """Two-by-two matrix in row order."""

    def __add__(self, b):
        return Mat(x + y for x, y in zip(self, b))

    def __sub__(self, b):
        return Mat(x - y for x, y in zip(self, b))

    def __matmul__(self, mat):
        a, b, c, d = self
        e, f, g, h = mat
        return Mat((a * e + b * g, a * f + b * h, c * e + d * g, c * f + d * h))

    def scale(self, u):
        return Mat(x * u for x in self)

    def det(self):
        a, b, c, d = self
        return a * d - b * c

    def adj(self):
        a, b, c, d = self
        return Mat((d, -b, -c, a))

    def trace(self):
        return self[0] + self[3]


def block(x, y, flip):
    k = Mat((I + x, I, I, I + x.inv()))
    g = Mat((O, y, y.inv(), O) if flip else (y, O, O, y.inv()))
    return k + g, g


B = Mat((t, O, O, I))
C = Mat((I, O, O, t))


def factor(flip, phase):
    left, right = (I, Z) if flip else (Z, Z.inv())
    return (t + phase * left) * (t + phase * right)


def isolated(x, y, flip):
    """Clear the determinants in the central trace and check its roots."""
    a, g = block(x, y, flip)
    assert not a.det() and any(a)
    p, u = block(x * Z, y * r, flip)
    m, v = block(x * Z.inv(), y * r.inv(), flip)
    H = (
        g.scale(t * p.det() * m.det())
        - (C @ u @ p.adj() @ B @ g).scale(m.det())
        - (B @ v @ m.adj() @ C @ g).scale(p.det())
    )
    poly = (a.adj() @ H).trace()
    coeff = poly.leading()
    assert coeff and poly == coeff * factor(flip, r)
    keys = [k for j, k, m in coeff]
    roots = [(s, h) for s in (1, -1) for h in range(5) if not coeff.at(s, h)]
    # r^2 times the coefficient is quadratic, with a root in Q(Z).
    # Any other root is therefore in Q(Z) too. Check all ten units
    # of finite multiplicative order there.
    assert min(keys) == -2 and max(keys) == 0
    allowed = {(1, 1), (1, 4)} if flip else {(1, 0), (1, 1)}
    assert roots and set(roots) <= allowed
    return tuple(roots)


def gap_two(power, j):
    """Map the kernel at k two steps ahead, with r=-Z^power and k even."""
    R = -z(power)
    a, g = block(z(j), z(j * power), True)
    p, u = block(z(j + 1), -z((j + 1) * power), True)
    m, v = block(z(j + 2), z((j + 2) * power), True)
    assert not a.det() and p.det() and not m.det()
    H = (B @ B @ g).scale(p.det()) - (B @ u @ p.adj() @ B @ g).scale(I + I)
    product = m.adj() @ H @ a.adj()
    assert any(product)
    assert all(q == q.leading() * factor(True, R) for q in product)


def five(power):
    """Expand the ten by ten determinant in the original frame basis."""
    rows = []
    for j in range(5):
        rows.append([j, (j - 1) % 5, 5 + j, 5 + (j - power) % 5])
    for j in range(5):
        rows.append([5 + j, 5 + (j + 1) % 5, j, (j + power) % 5])

    # For (A,B), the monomial represents X^(A*b+B*conjugate(b)).
    terms = Counter()

    def visit(i, mask, parity, shifts):
        if i == 10:
            terms[shifts] += parity
            return
        for col in rows[i]:
            bit = 1 << col
            if not mask & bit:
                sign = (-1) ** ((mask >> col).bit_count())
                tag = 1 << i if col == rows[i][-1] else 0
                visit(i + 1, mask + bit, parity * sign, shifts + tag)

    def read(mask):
        p = sum((z(-j) for j in range(5) if mask >> j & 1), O)
        return tuple(p.get((j, 0, 0), 0) for j in range(4))

    visit(0, 0, 1, 0)
    coeff = Counter()
    for mask, v in terms.items():
        coeff[read(mask), read(mask >> 5)] += v

    def unpack(x):
        return Poly((j, 0, 0, n) for j, n in enumerate(x))

    group = [(unpack(a), unpack(b), v) for (a, b), v in coeff.items() if v]
    assert len(group) == 240
    # At least one term of the opposite sign must cancel this one.
    a, b, v = max(group, key=lambda q: abs(q[2]))
    accepted = set()
    tried = 0
    for c, d, w in group:
        if v * w >= 0 or a == c:
            continue
        num, den = d - b, a - c
        if num * num.inv() != den * den.inv():
            continue
        tried += 1
        reduced = Counter()
        for p, q, u in group:
            reduced[tuple(sorted((p * num + q * den).items()))] += u
        if not any(reduced.values()):
            found = [j for j in (power, power + 1) if num == -z(j) * den]
            assert len(found) == 1, (num, den)
            accepted.update(found)
    assert accepted == {power, power + 1}
    print(
        f"Order 5, r=Z^{power}: {len(group)} terms, {tried} comparisons, both factors confirmed"
    )


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    assert (I + Z + z(2) + z(3) + z(4)) == O
    assert Z * Z.inv() == I and r.inv() * r == I
    assert (t - r) * (t + r) == t * t - r * r
    for flip in (False, True):
        results = Counter()
        for k in range(5):
            x = z(k)
            for y in ((x, x.inv()) if flip else (-I, -x)):
                roots = isolated(x, y, flip)
                results[tuple(h for s, h in roots)] += 1
        a, b = (1, 4) if flip else (0, 1)
        assert results == {(a,): 4, (b,): 4, (a, b): 2}
        print("Separated modes,", "indirect" if flip else "direct", dict(results))
    for power in (1, -1):
        for j in range(5):
            gap_two(power, j)
    print("Order 10: all ten two-step products confirmed")
    for power in (1, -1):
        five(power)


if __name__ == "__main__":
    main()
