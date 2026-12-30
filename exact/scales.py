"""Necessary scale tests for a 72-degree turn with a common mirror."""
from argparse import ArgumentParser

from centers import floor_half
from pentagram import positive
from seventy import directions


def floor(a, b, d=1):
    """The floor of (a+b*phi)/d for d a positive integer."""
    return floor_half(2*a+b, b)//d


def box(M):
    """Enumerate m=4(A+B*phi)>0 in the two width bounds."""
    n = (M+3)//2
    x, y = 6*n-2, 2-2*n     # 2*tau + 2*(3-phi)*n
    u, v = 8*n+8, 16*n+12   # 8*phi^3*(n+h)
    radius = floor(x+u, y+v, 8)
    for B in range(-radius, radius+1):
        lo = max(1+floor(0, -B), -floor(u+4*B, v-4*B, 4))
        hi = min(floor(x, y-4*B, 4), floor(u-4*B, v+4*B, 4))
        for A in range(lo, hi+1):
            yield A, B


def band(A, B):
    """Check j*(3-phi) <= m < j*(3-phi)+2*phi-3 for some j >= 2."""
    j = floor(4*(2*A+B), 4*(A+3*B), 5)
    return j >= 2 and positive(3*j-3-4*A, 2-j-4*B)


def possible(M, A, B, offsets):
    """Return the surviving branches for a scale already in the box."""
    n = (M+3)//2
    # The conjugate m' is nonzero. Represent its absolute value as u+v*phi.
    sign = 1 if positive(A+B, -B) else -1
    u, v = sign*4*(A+B), -sign*4*B
    a, b = 4*n+4, 8*n+6     # B0 = 4*phi^3*(n+h)
    isolated = band(A, B) and not positive(u-a-int(sign < 0), v-b)
    # The ordinary width estimate in the sector uses 12-7*phi instead of 2*tau.
    sector = not positive(4*A-6*n-12, 4*B+2*n+7)
    exceptional = (A+3*B) % 5 == 0
    outside = (sector and exceptional and
               not positive(u-2*(M+5), v-4*(M+5)))
    if sector and not exceptional:
        # Solve the sharper conjugate inequality for each permitted x.
        sector = False
        for r, s in offsets:
            if r == s == 0:
                continue
            # (p+x')/p = 1 - 2s + 2r*phi
            w, z = -sign*(1-2*s), -sign*2*r
            if not positive(w, z):
                w, z = 0, 0
            if not positive(u-a-w, v-b-z):
                sector = True
                break
    return isolated, sector, outside


def counts(M):
    offsets = list(directions(M))
    total = isolated = sector = either = outside = 0
    for A, B in box(M):
        i, s, o = possible(M, A, B, offsets)
        total += 1
        isolated += i
        sector += s
        either += i or s
        outside += o
    return total, isolated, sector, either, outside


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("cuts", type=int, nargs="*", default=[27, 52, 167])
    print("cuts   box   isolated   sector   union   x outside Q(sqrt5)")
    for m in parser.parse_args().cuts:
        print(m, *counts(m))
