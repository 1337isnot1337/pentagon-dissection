"""Necessary tests for four direct placements of a polygonal tile.

Use Q = common order of the relative rotations. See Endpoints.md.
The printed representatives are angle data, not feasible drawings.
"""
from argparse import ArgumentParser
from collections import Counter
from itertools import combinations_with_replacement
from math import gcd

from verify import require


def representatives(q):
    """Set the unique minority entry to zero, then change cyclic generator."""
    require(q > 0 and q % 10 == 0, "order must be a positive multiple of ten")
    units = [k for k in range(1, q) if gcd(k, q) == 1]
    for t in combinations_with_replacement(range(1, q, 2), 3):
        if gcd(q, *t) == 1 and all(tuple(sorted(k*a % q for a in t)) >= t for k in units):
            yield (0, *t)


def paired(q, turns):
    """Can both pairs have relative rotation order prime to five?"""
    power = 1
    while q % (power*5) == 0:
        power *= 5
    return all(count % 2 == 0 for count in Counter(t % power for t in turns).values())


def eliminate(rows):
    """Bareiss elimination. Return |det|, then the reduced denominator
    of the solution if there is one right-hand column.
    """
    n = len(rows)
    rows = [row[:] for row in rows]
    width = len(rows[0])
    require(width in (n, n+1) and all(len(r) == width for r in rows), "bad matrix")
    prev = 1
    for i in range(n):
        if rows[i][i] == 0:
            j = next(j for j in range(i+1, n) if rows[j][i])
            rows[i], rows[j] = rows[j], rows[i]
        row = rows[i]
        pivot = row[i]
        for lower in rows[i+1:]:
            v = lower[i]
            if not v and pivot == prev:
                continue
            for j in range(i+1, width):
                lower[j], rem = divmod(pivot*lower[j]-v*row[j], prev)
                require(rem == 0, "inexact elimination")
        prev = pivot
    require(prev != 0, "singular matrix")
    if width == n:
        return abs(prev), None
    # Solve for the last column times the signed determinant of the
    # row-permuted matrix. Only its absolute value matters.
    v = [0]*n
    for i in range(n-1, -1, -1):
        row = rows[i]
        y = prev*row[-1]-sum(v[j]*row[j] for j in range(i+1, n))
        v[i], rem = divmod(y, row[i])
        require(rem == 0, "inexact substitution")
    return abs(prev), abs(prev)//gcd(prev, *v)


def circulant(q, turns):
    weights = Counter(turns)
    return [[weights[(j-k) % q] for k in range(q)] for j in range(q)]


def reduced(q, turns):
    """Multiplication by the rotation polynomial modulo X^m + 1."""
    m = q//10
    mat = [[0]*(m+1) for _ in range(m)]
    mat[0][-1] = 1
    for j in range(m):
        for a in turns:
            times, index = divmod(j+a, m)
            mat[index][j] += (-1)**times
    return mat


def test(q):
    total = after = 0
    keep = []
    for turns in representatives(q):
        total += 1
        if paired(q, turns):
            continue
        after += 1
        _, h = eliminate(reduced(q, turns))
        require(h % 2 == 0, "expected even denominator")
        # Hadamard is strict. Two shifted rows share a positive entry.
        if h >= sum(k*k for k in Counter(turns).values()):
            continue
        det, _ = eliminate(circulant(q, turns))
        if det % h**(q//2) == 0:
            keep.append((turns, h, det))
    return total, after, keep


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("orders", type=int, nargs="*", default=[10, 20, 30, 40, 50])
    args = parser.parse_args()
    for q in args.orders:
        if q < 10 or q % 10:
            parser.error("orders must be positive multiples of ten")
        total, after, kept = test(q)
        print(f"Q={q}   {total} representatives   {after} after pairing   {len(kept)} remaining")
        for turns, h, det in kept:
            print("  ", turns, "denominator", h, "absolute determinant", det)


if __name__ == "__main__":
    main()
