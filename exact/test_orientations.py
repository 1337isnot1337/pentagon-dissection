"""Exact checks for the lifted frame equations and determinant bound."""
from itertools import product
from random import Random

from verify import require


def determinant(matrix):
    """Fraction-free elimination with zero for singular matrices."""
    d = 1
    n = len(matrix)
    a = [r[:] for r in matrix]
    for i in range(n):
        pivot = next((j for j in range(i, n) if a[j][i]), None)
        if pivot is None:
            return 0
        a[pivot], a[i] = a[i], a[pivot]
        p = a[i][i]
        for r in a[i+1:]:
            for j in range(i+1, n):
                r[j], rem = divmod(p*r[j]-r[i]*a[i][j], d)
                require(not rem, "Bareiss remainder")
        d = p
    return abs(d)


def frames():
    # Write the phase additively in turns modulo 60. The height coordinate
    # is an independent integer. Test the two possible orientations of each.
    n = 0
    for u, w, b, t, s, h in product(range(0, 60, 5), range(0, 60, 4),
                                   (-2, 0, 3), (-1, 2), (1, -1), (1, -1)):
        # Frame phase is h*w, and its assigned height is h*t.
        phase = u+s*h*w
        height = b+s*h*t
        # The output orientation is s*h, so an indirect frame is indexed
        # by its inverse phase and the negative of its assigned height.
        result = ((s*h*phase) % 60, s*h*height)
        expected = ((w+(s*h)*u) % 60, t+(s*h)*b)
        require(result == expected, "incorrect shift in one of the four blocks")
        n += 1
    print(f"PASS {n} lifted frame products.")


def minors():
    # Include a spanning tree and three more edges. Keep loops and repeated
    # edges, and allow a larger class of graphs than actual geometric ones.
    rng = Random(20261229)
    cases = regular = 0
    for m in range(1, 10):
        for signs in ((1, 1, -1), (1, -1, -1)):
            for _ in range(90):
                edges = [(rng.randrange(i), i) for i in range(1, m)]
                edges += [(rng.randrange(m), rng.randrange(m)) for _ in range(3)]
                rows = []
                for u, v in edges:
                    j = rng.randrange(3)
                    row = [0]*(m+2)
                    row[v] += 1
                    row[u] -= signs[j]
                    if j < 2:
                        row[m+j] = -1
                    rows.append(row)
                d = determinant(rows)
                require(d % 2 == 0 and d <= 2*(m+2)**2, "wrong determinant bound")
                cases += 1
                if not d:
                    continue
                regular += 1
                for j in (m, m+1):
                    for i in range(m+2):
                        minor = [r[:j]+r[j+1:] for k, r in enumerate(rows) if k != i]
                        require(determinant(minor) % 2 == 0, "odd phase cofactor")
    require(regular > 100, "insufficient nonsingular examples")
    print(f"PASS {cases} connected signed graphs, {regular} nonsingular.")


def contracted():
    rng = Random(182170168)
    kinds = [(1, 0), (0, 1), (1, -1)]
    cases = 0
    for n in range(1, 11):
        for _ in range(90):
            edges = [(rng.randrange(i), i) for i in range(1, n)]
            edges.extend((rng.randrange(n), rng.randrange(n)) for _ in range(2))
            count = [0]*3
            rows = []
            for u, v in edges:
                i = rng.randrange(3)
                count[i] += 1
                s = rng.choice((-1, 1))
                row = [0]*n + [s*x for x in kinds[i]]
                row[u] -= 1
                row[v] += 1
                rows.append(row[1:])  # ground the root
            a, b, c = count
            limit = a*b+a*c+b*c
            require(determinant(rows) <= limit, "incidence determinant")
            require(4*(2*a+2*b+3*c)**2-60*limit == 15*(a-b)**2+(a+b-6*c)**2,
                    "two-square identity")
            cases += 1
    require(10*(4*169**2//15) == 76160, "published denominator")
    print(f"PASS {cases} contracted graphs and two-square identities.")


if __name__ == "__main__":
    frames()
    minors()
    contracted()
