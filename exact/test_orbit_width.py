"""Check the width allowances by direct geometry and exact field arithmetic."""
from unittest import TestCase, main

from orbit_width import allowances, counts, fits, needs, possible, widths
from test_pentagram import (ONE, O, T, conjugated, dot, norm2, normals, p, phi,
                            q, root, usual)


def field(v):
    return (q(v[0])+q(v[1])*phi)/q(16)


def union(offsets, marked):
    pairs = [sorted((offsets[i], offsets[(i+1) % 5]))
             for i in marked if (i+1) % 5 in marked]
    ends = sorted(set(x for pair in pairs for x in pair))
    return sum((b-a for a, b in zip(ends, ends[1:])
                if any(x <= a and b <= y for x, y in pairs)), O)


c2 = (q(2)+phi)/q(4)
beta = (ONE+c2)/q(2)
delta = root/q(2)


class Widths(TestCase):
    def test_projections(self):
        for m, (u, _, _), side, axial in [
                (1, usual, (O, q(1)/q(2), p), (O, ONE, T*T, T*T, ONE)),
                (2, conjugated, (O, q(1)/q(2), phi/q(2)), (O, T, phi, phi, T))]:
            for j, value in enumerate(side):
                x = dot(u, normals[(j*m) % 5])/delta
                self.assertEqual(x*x, value*value)
            for i, value in enumerate(axial):
                x = ONE-dot(normals[0], normals[(2*i*m) % 5])
                self.assertEqual(x*x*norm2(u), value*value*c2*delta*delta)
            for mask in range(1, 32):
                marks = {j for j in range(5) if (mask >> j) & 1}
                loss = q(len(marks)-1)-union(axial, marks)
                self.assertGreaterEqual(loss, O)
                if {0, 1, 4} <= marks:
                    self.assertGreaterEqual(loss, ONE if m == 1 else ONE+T*T)
                if {1, 2, 4} <= marks:
                    self.assertGreaterEqual(loss, ONE+T*T if m == 1 else ONE)
        self.assertGreaterEqual(beta*beta, c2)
        self.assertEqual((ONE+q(2)*p+phi), q(2)*phi)

    def test_linear_forms(self):
        for d, h, v, l, o in [(1, 3, 2, 3, 0), (2, 6, 11, 4, 12),
                               (0, 2, 6, 25, 4), (4, 3, 3, 16, 0)]:
            U, V = widths(d+2*h+2*v, d, h, v, 2*l, o)
            other = q(max(0, o-2))/q(2)
            a = q(v)/q(2)+p*q(h-1)+c2*(q(l)-T*T)+other
            b = q(v)/q(2)+phi*q(h)/q(2)+beta*q(l-1)+other
            self.assertEqual(field(U), a)
            self.assertEqual(field(V), b)
            for A, B in ((2, 0), (-12, 34), (26, 2), (20, -8), (460, -262)):
                ordinary = q(A)+phi*q(B) <= ONE+root*a
                z = q(A)-q(B)*T
                t = q(2)*phi*phi*b
                star = -q(3)-q(7)*phi/q(2)-t <= z <= q(2)+q(9)*phi/q(2)+t
                self.assertEqual(fits(A, B, U, V), ordinary and star)

    def test_bounds(self):
        for M in (21, 27, 52, 167):
            for A, B in ((2, 0), (-10, 34), (16, 74), (120, -50)):
                args = needs(A, B, M)
                every = allowances(M, *args, False)
                for pair in allowances(M, *args, True):
                    self.assertIn(pair, every)
        self.assertTrue(possible(2, 0, 168, True))
        self.assertFalse(possible(2, 0, 19))

    def test_counts(self):
        self.assertEqual(counts(27), (347, 287, 112, 112))
        self.assertEqual(counts(52), (2396, 1730, 785, 774))
        self.assertEqual(counts(167), (24775, 17910, 14021, 12662))


if __name__ == '__main__':
    main()
