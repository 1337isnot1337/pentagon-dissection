#!/usr/bin/env python3
"""Four finite sets of points with too few partners. See Centers.md.

After scaling, the pentagon is aP and R(w) = z^2 (w - i sin(36 degrees)).
A word is a tuple of four integer coefficients. All tests are exact.
"""
from fractions import Fraction
from functools import cache

from verify import K, O, ONE, T, require


def q(x, y=1):
    return K(Fraction(x, y))


PHI = ONE + T
SINES = (O, PHI, ONE, -ONE, -PHI)

# Each list contains distinct points for a generic initial point.
W6 = (
    (-1, -1,  0, -1), (-1, -1,  1, -1), (-1,  0,  0,  0),
    (-1,  0,  1,  0), ( 0,  0,  0, -1), ( 0,  1,  2,  0),
)
W8 = (
    (-1,  0,  0,  0), (-1,  1,  0, -1), ( 0,  0,  0, -1),
    ( 0,  1,  0,  0), ( 0,  2,  1,  0), ( 0,  2,  2,  1),
    ( 1,  2,  1,  1), ( 1,  2,  2,  0),
)
W22 = (
    (-5, -1,  0, -3), (-4, -1, -1, -3), (-4, -1, -1, -2),
    (-4, -1,  0, -2), (-4,  0, -1, -1), (-4,  0,  0, -3),
    (-4,  0,  0, -1), (-4,  1,  1, -3), (-3, -1, -1, -3),
    (-3, -1, -1, -2), (-3,  1, -1, -3), (-3,  1,  0, -3),
    (-3,  1,  1, -1), (-3,  2,  1, -2), (-2,  0, -1, -2),
    (-2,  0, -1, -1), (-2,  1, -1, -2), (-2,  2,  0, -2),
    (-2,  2,  1, -2), (-2,  2,  2, -1), (-1,  2,  0, -1),
    (-1,  2,  2, -1),
)
W26 = (
    (-4, -1, -1, -2), (-4, -1,  0, -2), (-4,  0, -1, -1),
    (-4,  0,  0, -1), (-3, -1, -1, -3), (-3, -1, -1, -2),
    (-3,  1, -1, -3), (-3,  1,  1,  0), (-3,  2,  1, -2),
    (-3,  2,  1,  0), (-2,  0, -1, -2), (-2,  0, -1, -1),
    (-2,  1, -1, -2), (-2,  1,  2,  0), (-2,  2,  0, -2),
    (-2,  2,  1, -2), (-2,  2,  2, -1), (-2,  2,  2,  0),
    (-1,  0,  0,  0), (-1,  1,  0, -1), (-1,  1,  1,  0),
    (-1,  1,  2,  1), (-1,  2,  0, -1), (-1,  2,  2, -1),
    (-1,  2,  2,  0), ( 0,  0,  0, -1),
)


def neighbors(m):
    """Apply R, S R^-1 S, S R S and R^-1, in that order."""
    j = -2 * sum(m)
    for index, delta in ((-j, -1), (-j-2, -1), (-j, 1), (-j+2, 1)):
        a = [*m, 0]
        a[index % 5] += delta
        yield tuple(v-a[4] for v in a[:4])


@cache
def threshold(m):
    return tuple(sum((q(x)*SINES[(j-i) % 5] for j, x in enumerate(m)), O)
                 for i in range(5))


def margins(a, d0, d1):
    d = [d0, d1]
    for _ in range(5):
        d.append(q(2)*PHI*a + T*d[-1] - d[-2])
    require(d[5:] == d[:2], "margins must be cyclic")
    return tuple(d[:5])


def check(words, center, *ends):
    """Strict membership at center, weak at ends for convex interpolation."""
    require(len(set(words)) == len(words), "duplicate point")
    mid = margins(*center)
    limits = [margins(*end) for end in ends]
    lower = [min(row[i] for row in [mid, *limits]) for i in range(5)]
    upper = [max(row[i] for row in [mid, *limits]) for i in range(5)]
    for m in words:
        require(all(v < mid[i] and v <= lower[i] for i, v in enumerate(threshold(m))),
                f"point may leave the pentagon {m}")
    possible = set()
    for m in words:
        for n in neighbors(m):
            # One fixed inequality keeps n outside throughout this interval.
            if not any(v > mid[i] and v >= upper[i] for i, v in enumerate(threshold(n))):
                possible.add(n)
    require(len(possible) < len(words), "too many partners")
    return possible


A = q(5, 4)
B = (ONE + PHI)*q(1, 2)
C = q(3, 2)
D = q(25, 16)
CASES = (
    (W6,  (ONE, q(77, 20), q(17, 5)), (B, q(2)+q(2)*PHI, ONE+q(2)*PHI)),
    (W8,  (A, q(11, 2), q(5)), (C, ONE+q(3)*PHI, ONE+q(3)*PHI)),
    (W22, (C, q(19, 3), q(19, 3))),
    (W26, (D, q(13, 2), q(13, 2)), (C, q(3)+q(2)*PHI, q(4)*PHI),
          (PHI, q(2)+q(3)*PHI, q(2)+q(3)*PHI)),
)


def main():
    scales = [[row[0] for row in case[1:]] for case in CASES]
    require(scales == [[ONE, B], [A, C], [C], [D, C, PHI]], "intervals")
    require(ONE < A < B < C < D < PHI, "interval order")
    for words, center, *ends in CASES:
        partners = check(words, center, *ends)
        print(f"PASS {len(words)} points, at most {len(partners)} partners")
    print("PASS excluded every 1 <= a < phi")


if __name__ == "__main__":
    main()
