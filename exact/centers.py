#!/usr/bin/env python3
"""Count 144-degree center candidates using the inequalities in Centers.md.

Output counts are necessary tests. No tiling is assumed for a surviving center.
"""
from argparse import ArgumentParser
from itertools import product
from math import isqrt

from verify import require


def floor_half(x, y):
    """Floor of (x + y sqrt(5)) / 2, including negative and rational cases."""
    root = isqrt(5*y*y)
    return (x + (root if y >= 0 else -1-root)) // 2


def cost(A, B):
    """Lower bound on reflection edges used by the four trails."""
    axis = 2*abs(A+B) + 2*abs(A+2*B)
    sides = abs(4*A+2*B) + 2*abs(A-2*B) + 2*abs(A+3*B) - 1
    return axis + sides


def capacity(m):
    return (10 + 4*m + 9*m*m//10)//2


def forms():
    # The maximum of u*A + v*B is cost(A, B) + 1.
    terms = ((2, 2), (2, 4), (4, 2), (2, -4), (2, 6))
    for signs in product((-1, 1), repeat=len(terms)):
        yield tuple(sum(s*x for s, x in zip(signs, coeff)) for coeff in zip(*terms))


FORMS = tuple(forms())


def rows(m):
    """For each B, an inclusive interval of admissible values of A."""
    require(m >= 1, "at least the mirror cut is present")
    limit = 1 + capacity(m)
    radius = limit // 12
    for B in range(-radius, radius+1):
        # phi <= A + B*phi <= 5 + (m-1)*sqrt(5).
        low = -floor_half(B-1, B-1)
        high = floor_half(10-B, 2*(m-1)-B)
        for u, v in FORMS:
            r = limit - v*B
            if u < 0:
                low = max(low, -(r//(-u)))
            elif u > 0:
                high = min(high, r//u)
            elif r < 0:
                high = low - 1
                break
        if high >= low:
            yield B, low, high


def survivors(m):
    return sum(high-low+1 for B, low, high in rows(m))


def smallest():
    """Find every candidate costing at most 23, without a cut budget."""
    # 12 |B| <= 24 and 4 |A| - 2 |B| <= 24.
    return sorted((cost(A, B), A, B) for B in range(-2, 3) for A in range(-7, 8)
                  if cost(A, B) <= 23 and A >= -floor_half(B-1, B-1))


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("cuts", nargs="?", type=int, default=167)
    parser.add_argument("--rows", action="store_true", help="print B, minimum A, maximum A")
    args = parser.parse_args()
    require(smallest() == [(17, 0, 1), (23, 2, 0)], "first two candidates")
    if args.cuts == 167:
        require(survivors(167) == 584732, "167-cut reference count")
    if args.rows:
        for row in rows(args.cuts):
            print(*row)
    else:
        print("Fewest required reflection edges (cost, A, B):", smallest())
        print("Cut budget:", args.cuts)
        print("Reflection edge capacity:", capacity(args.cuts))
        print("Centers passing the necessary tests:", survivors(args.cuts))


if __name__ == "__main__":
    main()
