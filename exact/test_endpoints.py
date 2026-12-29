"""Cross-check the rotation tests with full rational systems."""
from fractions import Fraction
from itertools import combinations_with_replacement
from math import gcd, lcm

from endpoints import circulant, eliminate, paired, reduced, representatives, test
from verify import require


def full(q, turns):
    # Do not use the signed compression or the integer elimination.
    m = q//10
    mat = [[Fraction(sum((j-k-a) % q == 0 for a in turns)) for k in range(q)]
           + [Fraction(0 if j % m else (-1)**(j//m))] for j in range(q)]
    det = Fraction(1)
    for i in range(q):
        k = next(k for k in range(i, q) if mat[k][i])
        mat[i], mat[k] = mat[k], mat[i]
        x = mat[i][i]
        det *= x
        row = [a/x for a in mat[i]]
        mat[i] = row
        for j in range(q):
            if i != j and mat[j][i]:
                c = mat[j][i]
                mat[j] = [b-c*a for a, b in zip(row, mat[j])]
    h = lcm(*(r[-1].denominator for r in mat))
    return abs(det), h


def orbit_check(q):
    # Begin with arbitrary triples after choosing a reference placement.
    found = set()
    for tri in combinations_with_replacement(range(q), 3):
        if gcd(q, *tri) != 1:
            continue
        turns = (0, *tri)
        k = sum(x % 2 for x in turns)
        if k == 2:
            continue
        a = next(x for x in turns if x % 2 == int(k == 1))
        triple = [x-a for x in turns if x != a]
        require(len(triple) == 3, "minority should be unique")
        t = min(tuple(sorted(s*x % q for x in triple)) for s in range(q) if gcd(s, q) == 1)
        found.add((0, *t))
        direct = any(all((q//gcd(q, u-v)) % 5 for u, v in
                         ((turns[0], turns[i]), tuple(turns[j] for j in range(1, 4) if j != i)))
                     for i in range(1, 4))
        require(direct == paired(q, (0, *t)), "pairing invariant")
    require(found == set(representatives(q)), "normalization lost a class")


def main():
    for q in (10, 20, 30):
        orbit_check(q)
    print("PASS reindexing and all pairings through order 30.")
    for q, turns in [(10, (0, 1, 1, 5)), (20, (0, 1, 3, 5)), (30, (0, 1, 3, 7)),
                     (30, (0, 3, 5, 27)), (40, (0, 1, 5, 11)), (50, (0, 1, 7, 19))]:
        d, h = full(q, turns)
        require(d == eliminate(circulant(q, turns))[0], "determinant mismatch")
        require(h == eliminate(reduced(q, turns))[1], "denominator mismatch")
    print("PASS six full systems over the rationals.")
    stats = [(9, 8), (28, 25), (85, 76), (97, 87), (145, 144)]
    for q, expected in zip(range(10, 51, 10), stats):
        n, a, keep = test(q)
        require((n, a) == expected, "wrong number of classes")
        ok = [((0, 1, 3, 7), 2, 5767168), ((0, 3, 5, 27), 2, 229376)] if q == 30 else []
        require(keep == ok, "wrong order table")
    print("PASS all 364 classes through order 50.")


if __name__ == "__main__":
    main()
