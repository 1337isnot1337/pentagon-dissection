"""Exact checks on the geometry and arithmetic of the two plank bounds."""
from itertools import combinations
from unittest import TestCase, main

from pentagram import counts, ordinary, star
from verify import K, O, ONE, T, rotate, sub, add, mirror


def q(x, y=0):
    return K(x) + T*K(y)


def scalar(v, x):
    return tuple(y*x for y in v)


def norm2(v):
    x, y = v
    return x*x + T*x*y + y*y


def dot(x, y):
    return (norm2(add(x, y))-norm2(x)-norm2(y))/q(2)


phi = ONE+T
root = ONE+q(2)*T
h = phi/q(2)
p = T/q(2)
unit = ONE, O
normals = [rotate(unit, j) for j in range(5)]


def offsets(k):
    C = scalar(add(unit, rotate(unit, k)), ONE/q(2))
    u = sub(C, mirror(C))
    shifts = [C] + [sub(C, rotate(u, k*i)) for i in (0, 1, -1)]
    levels = [dot(n, v) for v in shifts for n in normals]
    return u, -min(levels), max(levels)


usual = offsets(2)
conjugated = offsets(4)


def direct(A, B, M, conjugate):
    # Evaluate the widths in the two drawings before simplification.
    u, low, high = conjugated if conjugate else usual
    delta = sub(u, rotate(u, -4 if conjugate else -2))
    scale = q(A)+q(B)*(ONE-phi if conjugate else phi)
    if conjugate:
        if scale < O:
            scale, low, high = -scale, high, low
        width = q(2)*p*(scale-high/p-(p*scale+low))
        overlap = q(2)
    else:
        width = (ONE+h)*(scale-low/h)
        overlap = q(5)
    n = q((M-2)//2)
    return width <= O or width*width <= overlap*overlap*norm2(delta)*n*n


class Planks(TestCase):
    def test_candidates(self):
        for A, B, M in [(2, 0, 2), (2, 0, 168), (-206, 260, 167),
                        (344, -96, 126), (-310, 44, 52), (24, 34, 38),
                        (500, -86, 117), (0, -52, 30), (-186, 40, 56)]:
            self.assertEqual(ordinary(A, B, M), direct(A, B, M, False))
            self.assertEqual(star(A, B, M), direct(A, B, M, True))
        self.assertEqual(counts(52), (4065, 2978, 3456, 2396))
        self.assertEqual(counts(167), (146171, 98903, 36714, 24775))

    def test_widths(self):
        self.assertEqual(usual[1], h)
        self.assertEqual(conjugated[1:], (phi-ONE/q(4), (q(3)+q(2)*phi)/q(4)))
        self.assertEqual(q(5)*root/(q(2)*(ONE+h)), q(5)*T)
        a, b = conjugated[1:]
        d = p*(ONE-p)
        self.assertEqual((p*a+b)/d, q(2)+q(9)*phi/q(2))
        self.assertEqual((p*b+a)/d, q(3)+q(7)*phi/q(2))
        self.assertEqual(root/(q(2)*d), q(2)*phi*phi)
        for n in normals:
            vals = [dot(n, v) for v in normals]
            self.assertEqual(max(vals)-min(vals), ONE+h)

    def test_tip(self):
        # The unit tip has base x=p and sloping sides normal to z and z^(-1).
        v = scalar(add(unit, normals[1]), p/(ONE+p))
        corners = (unit, v, mirror(v))
        widths = []
        for j, n in enumerate(normals):
            values = [dot(n, w) for w in corners]
            if j == 0:
                self.assertEqual(min(values), p)
            else:
                self.assertLessEqual(max(values), p)
            if j in (0, 1, 4):
                widths.append(max(values)-min(values))
        self.assertEqual(widths, [ONE-p, q(2)*p*(ONE-p), q(2)*p*(ONE-p)])
        self.assertEqual(dot(unit, v), p)
        self.assertEqual(dot(normals[1], v), p)

    def test_offsets(self):
        for k, (u, _, _) in ((2, usual), (4, conjugated)):
            self.assertEqual(norm2(sub(u, rotate(u, -k))), q(5)/q(4))
            for j in range(5):
                n = rotate(unit, j*k)
                w = rotate(sub(unit, u), j*k)
                image = sub(mirror(w), u)
                self.assertEqual(dot(mirror(n), image), dot(n, w)+dot(n, u))
            for m in range(1, 5):
                for v in combinations(range(5), m):
                    self.assertLessEqual(sum((i+1)%5 in v for i in v), m-1)


if __name__ == '__main__':
    main()
