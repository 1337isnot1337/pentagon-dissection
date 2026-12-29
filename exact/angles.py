"""Small exact checks for the angle restrictions. No drawing is an input."""
from itertools import permutations, product
from collections import Counter

from rays import P, L, U, cross, sign, sub
from verify import require


def directions(vertices):
    # Unoriented line angle in units of 18 degrees.
    result = []
    for x, y in zip(vertices, vertices[1:]+vertices[:1]):
        k, = (k for k in range(10) if not sign(cross(sub(y, x), U[k])))
        result.append(k)
    return result


def determinant(rows):
    result = 0
    for perm in permutations(range(len(rows))):
        term = 1
        for i, j in enumerate(perm):
            if sum(k > j for k in perm[:i]) % 2:
                term = -term
            term *= rows[i][j]
        result += term
    return result


def differences():
    # Project the five coordinates along (1,1,1,1,1).
    powers = [[int(i == j) for j in range(4)] for i in range(4)]+[[-1]*4]
    stats = Counter()
    for signs in product((-1, 1), repeat=5):
        rows = [[x-s*y for x, y in zip(powers[(i+1) % 5], powers[i])]
                for i, s in enumerate(signs)]
        minors = [abs(determinant(rows[:i]+rows[i+1:])) for i in range(5)]
        require(max(minors) > 0, "rank below four")
        stats[max(minors)] += 1
    return stats


def turns():
    full = directions(P)
    half = directions((*P[:3], L))
    require(full == [7, 1, 5, 9, 3] and half == [7, 1, 5, 0],
            "wrong pentagon directions")
    require((full[-1]-full[0]) % 10 == 6, "wrong corner turn")
    # Multiple of 90 degrees, with or without reflection.
    for d in half[:2]:
        hits = [(s, j, (s*d+j) % 10) for s in (-1, 1) for j in (0, 5)
                if (s*d+j) % 10 in half]
        require(hits == [(1, 0, d)], "unexpected edge match")
    return half


if __name__ == "__main__":
    print("Half-pentagon directions in units of 18 degrees", turns())
    stats = differences()
    print("Largest absolute four-row determinant and frequency", sorted(stats.items()))
    print("PASS. All 32 sign choices have rank four.")
