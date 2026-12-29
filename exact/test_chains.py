"""Independent finite checks for Chains.md."""
from collections import Counter
from itertools import combinations, product

from verify import K, ONE, mirror, require, rotate, sub


def operator_check():
    # Integer point coordinates and a rotation with denominator five.
    # C is a four-point orbit invariant under H and S. For each of its
    # two opposite pairs choose one preimage in T'. The check is an
    # identity of translation and rotation operators on point masses.
    def move(p, sign):
        x, y = p
        a, b = 3*x-4*sign*y, 4*sign*x+3*y
        require(a % 5 == b % 5 == 0, "denominator")
        return a//5, b//5

    def H(p):
        return -p[0], -p[1]

    def S(p):
        return p[0], -p[1]

    def add(p, q):
        return p[0]+q[0], p[1]+q[1]

    checked = 0
    for x, y, eps, eps2, b, a in product(range(1, 4), range(1, 4),
                                         (-1, 1), (-1, 1), range(-2, 3), range(-1, 2)):
        first = (5*x, 5*y)
        second = S(first)
        C = [first, second, H(first), H(second)]
        src = [move(first if eps > 0 else H(first), -1),
               move(second if eps2 > 0 else H(second), -1)]
        delta, step = (a, -b), (0, -2*b)
        base = src + [add(step, S(p)) for p in src] + [add(delta, p) for p in C]
        lhs = Counter(base + [H(p) for p in base])
        rhs = Counter(add(d, p) for p in C for d in (delta, H(delta)))
        rhs.update(move(p, -1) for p in C)
        rhs.update(add(step, move(p, 1)) for p in C)
        rhs.update(add(H(step), S(H(p))) for p in src)
        rhs.subtract(add(step, S(H(p))) for p in src)
        require(lhs == rhs, "translated operator identity")
        checked += 1
    print(f"PASS {checked} signed translations of four-point orbits.")


def gaps():
    total = 0
    for m in range(13):
        for bits in product((0, 1), repeat=m+2):
            if 2*sum(bits) > m:
                continue
            require(any(x == y == 0 for x, y in zip(bits, bits[1:])), "missing gap")
            total += 1
    # An upper estimate on the number of translated differences after
    # eliminating from both ends. Each leaf represents one full Z_k.
    a, b = 0, 0
    for n in range(1, 251):
        a, b = 2*a + b + 1, a
        require(2*a + 2*b + 1 <= 4**(n+2), "expansion bound")
    print(f"PASS {total} occupancy lists and 250 recurrence bounds.")


def families():
    # The three left-hand sides in units of z-z^-1 have coordinates in
    # (1,tau). Any two nonzero ones must be linearly independent over Q.
    counts = 0
    for a, b in product((1, -1), repeat=2):
        values = [(1, 0), (-a, 1), (0, -1-b)]
        for (p, q), (u, v) in combinations(values, 2):
            require(p*v != q*u or ((u, v) == (0, 0) and b == -1), "rational ratio")
            counts += 1
    require(4*(167//4) == 164, "example")
    for t in product(range(12), repeat=3):
        for parity in range(2):
            m = 2*sum(t)+parity
            require(sorted(t)[1] <= m//4, "family bound")
    print(f"PASS {counts} ratios and {2*12**3} cut allocations.")


def signs():
    # Formal point coefficients on Q, conjugate Q and e_j, with e_-j
    # the conjugate of e_j. A path and its mirror use the same sign.
    def plus(*vectors):
        return tuple(map(sum, zip(*vectors)))

    def scale(c, p):
        return tuple(c*x for x in p)

    u, v, q, qb, one = [tuple(int(j == i) for i in range(5)) for j in range(5)]
    w = plus(scale(2, q), scale(-2, qb))
    for s in (1, -1):
        wf = plus(u, scale(-1, q), scale(-s, one), scale(s, q))
        wfc = plus(scale(-1, v), qb, scale(s, one), scale(-s, qb))
        require(plus(wf, wfc, scale((1-s)//2, w)) == plus(u, scale(-1, v)),
                "conjugate displacement")
    pts = [rotate((ONE, K()), j) for j in range(5)]
    for a, b, c in combinations(range(5), 3):
        for i in (a, c):
            d = sub(pts[i], pts[b])
            require(rotate(mirror(d), (i+b) % 5) == tuple(-x for x in d), "chord phase")
        require((a-c) % 5 != 0, "lost primitive root")
    print("PASS both signs and all ten choices of three vertices.")


if __name__ == "__main__":
    operator_check()
    gaps()
    signs()
    families()
