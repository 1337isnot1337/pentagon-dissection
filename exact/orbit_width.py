"""Necessary tests for 144-degree turn centers. See Fivefold.md."""
from argparse import ArgumentParser
from functools import lru_cache

from centers import rows
from pentagram import ordinary, positive, star


def fits(A, B, U, V):
    """U,V are pairs x,y representing (x+y*phi)/16."""
    x, y = U
    # a <= 1 + sqrt(5) U
    if positive(16*(A-1)+x-2*y, 16*B-2*x-y):
        return False
    x, y = V
    # -6-7*phi-4*phi^2 V <= 2*a' <= 4+9*phi+4*phi^2 V
    a, b = 4*(x+y), 4*(x+2*y)
    return not (positive(32*(A+B)-64-a, -32*B-144-b) or
                positive(-32*(A+B)-96-a, 32*B-112-b))


@lru_cache(None)
def least(M, weight, outside):
    """Fewest interior lines in one direction carrying the required flags."""
    q = 0
    while q <= M and (q+outside)*(M-q+2) < weight:
        q += 1
    return q


def needs(A, B, M):
    k = 4*A+2*B
    d = least(M, 2*min(abs(k), abs(k-1)), 1)
    h = max(1, least(M, 2*abs(A+3*B), 1))
    v = max(1, least(M, 2*abs(A-2*B), 1))
    r = max(1, least(M, 2*abs(A+2*B), 0))
    t = max(2, least(M, 2*abs(A+B), 0))
    return d, h, v, max(3, r+t-1)


def widths(s, d, h, v, twice_l, other):
    """Return 16 times the ordinary and conjugate width allowances."""
    u = 4*(s-d)-16*h+8, 8*(h-1)
    w = 8*v, 4*(s-d)-8*v
    both = 8*(other-2) if other else 0
    return ((u[0]+4*twice_l-12+both, u[1]+2*twice_l+4),
            (w[0]+6*(twice_l-2)+both, w[1]+twice_l-2))


@lru_cache(None)
def allowances(M, d, h, v, low, standard):
    """Upper bounds for the possible widths at these minimum line counts."""
    result = []
    cases = [(max(13, d+2*h+2*v), d, h, v)]
    # The graphs of cost 11 and 12 in Support144.md.
    if h <= 3 and v <= 2:
        cases.extend((s, s-10, 3, 2) for s in (11, 12) if d <= s-10)
    for s, d0, h0, v0 in cases:
        free = M-s-3-2*low
        if free < 0:
            continue
        result.append(widths(s, d0, h0, v0, 2*low+free, 0))
        if not standard and free >= 4:
            result.append(widths(s, d0, h0, v0, 2*low, free))
    return result


def possible(A, B, M, standard=False):
    return any(fits(A, B, U, V)
               for U, V in allowances(M, *needs(A, B, M), standard))


def survivors(M):
    for B, lo, hi in rows(M):
        for A in range(lo, hi+1, 2):
            if ordinary(A, B, M) and star(A, B, M):
                yield A, B


def counts(M):
    earlier = symmetry = all_slopes = standard = 0
    u = (16*((M-2)//2), 0)
    for A, B in survivors(M):
        earlier += 1
        if fits(A, B, u, u):
            symmetry += 1
            all_slopes += possible(A, B, M)
            standard += possible(A, B, M, True)
    return earlier, symmetry, all_slopes, standard


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('cuts', nargs='*', type=int, default=[27, 52, 167])
    print('cuts   previous   symmetry   all slopes   ten directions')
    for m in parser.parse_args().cuts:
        print(m, *counts(m))
