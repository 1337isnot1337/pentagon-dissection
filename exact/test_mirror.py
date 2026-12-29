"""Small exact checks for OneMirror.md, including both reflection signs."""
from collections import Counter
from itertools import combinations_with_replacement
from math import gcd, lcm

from endpoints import eliminate
from verify import K, ONE, T, require, rotate


def matrix(m, a, b):
    # Rows and columns indexed by R^j and S R^j. Direct maps act by
    # left multiplication, so the shift changes sign on reflected rows.
    rows = [[0]*(2*m) for _ in range(2*m)]
    for i in range(2*m):
        side, j = divmod(i, m)
        for step in (0, a, b):
            rows[side*m + (j+(-1)**side*step) % m][i] += 1
        rows[(1-side)*m+j][i] -= 1
    return rows


def determinants():
    count = 0
    for m in range(1, 16, 2):
        for a, b in combinations_with_replacement(range(m), 2):
            if gcd(a, b, m) != 1:
                continue
            det, _ = eliminate(matrix(m, a, b))
            exp = sum(gcd(j, m) for j in (a, b, a-b))
            require(det == 2**exp, "wrong dihedral determinant")
            count += 1
    print("PASS", count, "determinants for odd orders through 15.")


def signs():
    # In the normalized endpoint frame X^p and X^q have coefficients +1
    # and -1 in E. Work in turns of 1/n with n divisible by 10m.
    total = 0
    for m in range(1, 32, 2):
        n = 2*lcm(5, m)
        for s in range(n):
            # S(z) = exp(2 pi i s/n) times conjugation. For S R^j the
            # angular shift is s-j*n/m. On reflection, p and q exchange.
            block = Counter()
            for reverse in (False, True):
                for j in range(m):
                    u = (s-j*(n//m)) % n if reverse else j*(n//m)
                    if (10*u) % n:
                        continue
                    negative = (5*u) % n != 0
                    # Recover the two pulled-back endpoint angles of the
                    # exterior edge in the g frame and account for negation.
                    shift = (u-int(negative)*(n//2)) % n
                    pts = [(shift+k*n//5) % n for k in (2, 3)]
                    inv = [((u-p if reverse else p-u)+int(negative)*(n//2)) % n for p in pts]
                    require(set(inv) == {2*n//5, 3*n//5}, "wrong endpoints")
                    block[reverse] += (-1)**negative * (1 if inv[0] == 2*n//5 else -1)
            eps = -1 if s % 2 == 0 else 1
            k = gcd(m, 5)
            require((block[False], block[True]) == (k, eps*k), "wrong block totals")
            total += 1
        # A shift outside both cosets never maps an exterior direction
        # to another one. Use the half-step 1/(2n).
        require(all((10*(1-2*j*(n//m))) % (2*n) for j in range(m)), "extra row")
    for eps, h in [(-1, 4), (1, 2), (0, 8)]:
        require(eliminate([[3, -1, 1], [-1, 3, eps]])[1] == h, "wrong denominator")
    print("PASS", total, "reflected shifts, the missing coset and all denominators.")


def projections():
    x = []
    for i in range(5):
        u, v = rotate((ONE, K()), i)
        x.append(u+v*T/K(2))
    c, b, a, left, lower = x
    require(a < b < c and a == left and b == lower, "wrong vertex order")
    require((b-a)/(c-b) == ONE+T, "wrong ratio")
    for i in range(5):
        require((x[i], x[(i+1) % 5]) == (x[-i], x[-i-1]), "mirror does not reverse edge")
    for t in range(1, 8):
        for d in range(-8, 9):
            def reduce(x):
                times, k = divmod(x, t)
                return k, (-1)**times
            for x in range(-18, 19):
                a0, s = reduce(x)
                require(reduce(x+t) == (a0, -s), "failed to alternate")
                require(reduce(d-x-t) == ((d-x) % t, -reduce(d-x)[1]), "wrong glide sign")
    print("PASS projected edges, golden ratio and alternating sums.")


if __name__ == "__main__":
    determinants()
    signs()
    projections()
