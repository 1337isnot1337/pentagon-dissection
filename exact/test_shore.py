"""Independent rational-coordinate checks of the 144-degree sector tests."""
from itertools import combinations_with_replacement, combinations, product
from unittest import TestCase, main

import axial
import coast as c
import shore as sh
import support144 as s
from test_support144 import C, F, h, s2, u, real, center, scale, turn, invert
from verify import K, O, ONE, T, add, sub, rotate, mirror


def value(t):
    return K(t[0])+F*K(t[1])


def point(p):
    return tuple(value(t)/K(4) for t in p)


def direct(p, a, line):
    side, j, x, y = line
    level = K(x)+F*K(y)
    if side:
        return K(8)*(real(rotate(sub(p, C), -j))+h*a+real(C)+s2*level)
    return (K(3)-F)*(K(2)*center(p, j)-level)


def multiply(v, w):
    return add(scale(v[0], w), scale(v[1], rotate(w, 1)))


class Samples(TestCase):
    def setUp(self):
        self.lines, self.src, _ = sh.catalogue(list(sh.graphs(14)), 13, 14)

    def test_placements(self):
        self.assertEqual(point(c.CENTER), C)
        self.assertEqual(point(c.IS), u)
        self.assertEqual(point(c.MID), (-h, O))
        lines = self.lines
        for site, pair in zip(c.sites(3)[::47], [(0, 2), (-4, 4), (8, -2), (0, 1), (6, 0)]):
            p, q = site
            a = value(pair)
            x = add(point(p), scale(a, point(q)))
            table = c.formulas(site, c.offsets(lines))
            for line, (g, b) in zip(lines, table):
                actual = direct(x, a, line)
                self.assertEqual(value(g)+value(b)*a, actual)
                self.assertEqual(direct(turn(x), a, c.turn_line(line)), actual)
                other = direct(mirror(x), a, c.mirror_line(line))
                self.assertEqual(other, actual if line[0] else -actual)
                self.assertEqual(c.mirror_line(c.mirror_line(line)), line)

    def test_angles(self):
        # 10+z points into the first sector. i*s/z advances by 18 degrees.
        v = K(10), ONE
        step = rotate(u, -1)
        for n in range(20):
            for j in range(5):
                local = rotate(v, -j)
                for side, proj in enumerate([local[1], real(local)]):
                    self.assertNotEqual(proj, O)
                    self.assertEqual(c.epsilon((side, j, 0, 0), n), proj > O)
            v = multiply(v, step)

    def test_original_graphs(self):
        self.assertEqual(set(sh.graphs(14)), {(n, p | s.OUT) for n, p in s.candidates(14)})
        self.assertEqual(set(axial.configurations(13)), {
            (9, axial.base), (11, axial.base | {(axial.D, 0, 1)}),
            (13, axial.base | {(axial.V, 0, 0), (axial.V, 1, 0)})})

    def test_words(self):
        a = K(4)
        samples = c.Samples(self.lines, self.src, depth=0)
        rows, outside = samples.system((4, 0), (4, 0))
        for p, q in c.sites(0):
            w = add(point(p), scale(a, point(q)))
            images = (w, mirror(w), invert(w), invert(mirror(w)))
            offsets = [[direct(x, a, line) for line in self.src] for x in images]
            border = [direct(w, a, line) for line in self.lines[:5]]
            for k in range(20):
                directions = (k, -1-k, k-8, -9-k)
                def above(value, line, direction):
                    return value > O or (value == O and c.epsilon(line, direction))
                words = [sum(1 << (i*samples.width) for i, t in enumerate(dist)
                             if above(t, self.src[i], d)) for dist, d in zip(offsets, directions)]
                if all(above(t, l, k) for l, t in zip(self.lines, border)):
                    self.assertIn(tuple(sorted(words)), rows)
                else:
                    self.assertTrue(set(words) <= outside)

    def test_no_false_rejection(self):
        rows = list(combinations_with_replacement(range(4), 4))
        for v in product(range(2), repeat=4):
            compatible = [q for q in rows if sum(v[i] for i in q) == 1]
            zeros = {i for i, b in enumerate(v) if not b}
            self.assertFalse(sh.contradiction(compatible, zeros, 3))
            for pair in combinations(compatible, 2):
                self.assertFalse(sh.contradiction(pair, set(), 3))


if __name__ == '__main__':
    main()
