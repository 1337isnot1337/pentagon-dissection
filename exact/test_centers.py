"""Check the support inequalities and partner lists against direct coordinates."""
from itertools import chain
from unittest import TestCase, main

from centers import FORMS, capacity, cost, floor_half, rows
from partners import CASES, PHI, check, margins, neighbors, q, threshold
from verify import O, ONE, T, add, mirror, rotate, sub

U = (ONE, O)
IS = tuple(x*q(1, 2) for x in sub(rotate(U, 2), rotate(U, 3)))
H = PHI*q(1, 2)
S2 = ONE-H*H


def real(p):
    return p[0] + T*p[1]*q(1, 2)


def vector(m, p):
    for i, x in enumerate(m):
        p = add(p, tuple(v*q(x) for v in rotate(IS, i)))
    return rotate(p, -2*sum(m))


def partners(p):
    r = rotate(sub(p, IS), 2)
    ri = add(rotate(p, -2), IS)
    return r, mirror(add(rotate(mirror(p), -2), IS)), mirror(rotate(sub(mirror(p), IS), 2)), ri


class Centers(TestCase):
    def test_coefficients(self):
        for a in range(-9, 10):
            for b in range(-9, 10):
                self.assertEqual(cost(a, b)+1, max(u*a+v*b for u, v in FORMS))
                self.assertGreaterEqual(cost(a, b)+1, 12*abs(b))
                n = q(a-b)+q(b)*PHI
                self.assertTrue(q(floor_half(2*a-b, b)) <= n < q(floor_half(2*a-b, b)+1))

    def test_small_counts(self):
        for m in range(1, 9):
            got = {(a, b) for b, lo, hi in rows(m) for a in range(lo, hi+1, 2)}
            upper = q(5) + q(m-1)*(q(2)*PHI-ONE)
            want = {(a, b) for b in range(-6, 7, 2) for a in range(-18, 19, 2)
                    if PHI <= q(a)+q(b)*PHI <= upper and cost(a, b) <= capacity(m)}
            self.assertEqual(got, want)

    def test_partner_geometry(self):
        # Check each of the four operations directly in the basis (1,z).
        p = (q(3, 7), q(-2, 9))
        for words, center, *ends in CASES:
            selected = check(words, center, *ends)
            self.assertEqual(len(selected), len(words)-1)
            for m in words:
                self.assertEqual(tuple(vector(n, p) for n in neighbors(m)), partners(vector(m, p)))
            # Compare margin inequalities with the five actual side normals.
            for m in set(chain(words, *map(neighbors, words))):
                v = vector(m, p)
                j = -2*sum(m)
                for i, shift in enumerate(threshold(m)):
                    actual = real(rotate(v, -j-i))
                    self.assertEqual(actual, real(rotate(p, -i)) - shift*S2)
            for a, d0, d1 in (center, *ends):
                # Solve the two projections for the initial point in (1,z).
                c = T*q(1, 2)
                x, y = d0*S2-H*a, d1*S2-H*a
                origin = ((x-c*y)/(ONE-c*c), (y-c*x)/(ONE-c*c))
                self.assertEqual(margins(a, d0, d1),
                                 tuple((a*H+real(rotate(origin, -i)))/S2 for i in range(5)))

    def test_invalid_witness(self):
        words, center, *ends = CASES[0]
        for bad in (words + words, words[:1], ((100, 0, 0, 0),)):
            with self.assertRaises(ValueError):
                check(bad, center, *ends)


if __name__ == "__main__":
    main()
