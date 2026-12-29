"""Small exact checks of the direct-placement restrictions."""
from fractions import Fraction
from itertools import combinations_with_replacement, permutations, product
from math import gcd
from moments import bounds, split_ok
from verify import require


def det_int(rows):
    if len(rows) == 1:
        return rows[0][0]
    return sum((-1)**i*b*det_int([r[:i]+r[i+1:] for r in rows[1:]])
               for i,b in enumerate(rows[0]))


def incidence():
    for d in (2, 3, 4):
        points = [tuple(int(j == i) for j in range(1, d)) for i in range(d)]
        steps = [tuple(a-b for a, b in zip(p, q)) for p, q in permutations(points, 2)]
        values = {det_int(rows) for rows in product(steps, repeat=d-1)}
        require(values == ({-1, 1} if d == 2 else {-1, 0, 1}), "incidence determinant")


def zero(exponents, q):
    if q % 2:
        return False
    pair = (exponents[0]+q//2) % q
    if pair not in exponents[1:]:
        return False
    rest = exponents[1:]
    rest.remove(pair)
    return (rest[0]-rest[1]) % q == q//2


def repeated():
    # Faddeev–LeVerrier, with one column per circulant matrix.
    total = 0
    for m in range(1, 26):
        for a, b in combinations_with_replacement(range(m), 2):
            if gcd(m, a, b) != 1:
                continue
            def mul(w):
                return [2*w[j]+w[j-a]+w[j-b] for j in range(m)]
            w = [1]+[0]*(m-1)
            for k in range(1,m):
                w = mul(w)
                c, rem = divmod(m*w[0], k)
                require(rem == 0, "nonintegral characteristic coefficient")
                w[0] -= c
            product = mul(w)
            require(not any(product[1:]), "off-diagonal coefficient")
            bad = m % 2 == 0 and a % 2 == b % 2 == 1
            require(bool(product[0]) != bad, "wrong singularity test")
            if not bad:
                require(all(w), "missing moment direction")
                total += 1
    print("PASS full support for", total, "invertible repeated cases through order 25.")


def angles():
    total = 0
    for q in range(1, 26):
        for a in combinations_with_replacement(range(q), 3):
            if gcd(q, *a) != 1:
                continue
            t = [Fraction(b,q) for b in (0,*a)]
            good = all(not zero([5*k*b % q for b in (0,*a)], q) for k in range(q))
            require(good == split_ok(t), "bad split")
            total += 1
    print("PASS all", total, "unordered triples with common order through 25.")


if __name__ == "__main__":
    angles()
    incidence()
    repeated()
    require(bounds(167) == [1, 84, 84, 2662], "wrong order bounds")
    require(bounds(58) == [1, 30, 30, 98], "wrong 58-cut bounds")
    print("PASS incidence determinants and the 58- and 167-cut tables.")
