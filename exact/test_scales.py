"""Field checks for the 72-degree scale argument in Scales.md."""
from unittest import TestCase, main

from scales import band, box, counts, floor, possible
from seventy import directions, moves, pivot
from test_pentagram import (O, ONE, T, add, dot, h, mirror, normals, norm2, p,
                            phi, q, root, rotate, scalar, sub, unit)


class Scales(TestCase):
    def test_displacements(self):
        for k, step in [(1, q(3)-phi), (2, q(2)+phi)]:
            center = scalar(normals[3*k % 5], -ONE)
            u = sub(center, mirror(center))
            d = sub(u, rotate(u, -k))
            self.assertEqual(norm2(d), step*step)
        for x in (T, q(2)*T*T):
            self.assertEqual(-min(dot(n, pivot(x)) for n in normals), p*(ONE+x))
        self.assertEqual(p*(ONE+q(2)*T*T)/h, q(12)-q(7)*phi)
        eta = sub(normals[1], (p, O))
        cost = sum((max(dot(n, eta), -dot(n, eta)) for n in normals), O)
        self.assertEqual(cost, h*(q(2)+phi))
        self.assertEqual((q(2)+phi)/(p*(ONE-p)), q(4)*phi*phi*phi)

    def test_triangle_vertices(self):
        eta = sub(normals[1], (p, O))
        slope = scalar(eta, p/(ONE-p*p))
        for L in (O, p/q(2), p, q(2)*p, q(2)):
            H = (ONE-p)*min(ONE, L/(q(2)*p))
            d = H/(ONE+h)
            apex = sub(unit, scalar(normals[2], L))
            base = sub(apex, (H, O))
            center = sub(apex, (d, O))
            top = add(base, scalar(slope, H))
            low = sub(base, scalar(slope, H))
            for a in (apex, top, low):
                self.assertEqual(norm2(sub(a, center)), d*d)
                self.assertGreaterEqual(dot(a, unit), p+h*L)
                u, v = [p-dot(a, n) for n in (normals[1], normals[-1])]
                self.assertTrue(p*L <= u <= L)
                self.assertTrue(-h*L <= v <= p*L)
                self.assertLessEqual(norm2(sub(a, unit)), L*L)
            self.assertLessEqual(q(2)*d, (ONE-p)*(ONE+h*L-d))
            if L <= q(2)*p:
                self.assertEqual(low, sub(unit, scalar(normals[1], L)))
                self.assertEqual(sub(top, (ONE-p*L, O)),
                                 scalar(sub(normals[2], (-h, O)), -T*T*L))

    def test_four_points(self):
        m = q(28)-q(16)*phi
        b = phi*m
        u, v = q(3)/q(10), ONE/q(10)

        def inside(a, c):
            tests = a, c, b-a+T*c, b-c+T*a, phi*phi*b-a-c
            self.assertNotIn(O, tests)
            return min(tests) > O

        images = set()
        for j in (1, 3):
            for i in (0, 1):
                w = v+q(i)*root+q(int(j == 3))
                self.assertTrue(inside(u, w))
                for k, (du, dv) in enumerate(moves(O)[j]):
                    if inside(u+du, w+dv):
                        images.add((j+(1 if k < 2 else -1), u+du, w+dv))
        self.assertEqual(len(images), 3)
        self.assertFalse(band(7, -4))

    def test_scales(self):
        offsets = list(directions(167))
        grid = set(box(167))
        for a, b, branch in [(1, 0, 1), (-1, 1, 1), (3, -1, 0)]:
            self.assertIn((a, b), grid)
            self.assertTrue(possible(167, a, b, offsets)[branch])
        N = (27+3)//2
        u = q(2)*T+q(2*N)*(q(3)-phi)
        v = q(8)*phi*phi*phi*(q(N)+h)
        self.assertEqual(floor(2, -2), -2)
        radius = 80
        self.assertGreater(q(radius)*q(8), u+v)
        expected = set()
        for a in range(-150, 151):
            for b in range(-radius, radius+1):
                if O < q(4)*(q(a)+q(b)*phi) <= u and -v <= q(4)*(q(a)-q(b)*T) <= v:
                    expected.add((a, b))
        self.assertEqual(expected, set(box(27)))

    def test_counts(self):
        self.assertEqual(counts(27), (1280, 112, 777, 777, 128))
        self.assertEqual(counts(52), (3997, 339, 2477, 2477, 406))
        self.assertEqual(counts(167), (38393, 3255, 25077, 25077, 3839))


if __name__ == '__main__':
    main()
