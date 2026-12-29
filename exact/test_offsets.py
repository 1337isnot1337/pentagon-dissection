"""Checks of the counting and linear algebra in Offsets.md."""
from itertools import product

from offsets import O, ONE, T, K, Fraction, coefficients, coordinates, signature, sine, vectors
from verify import require


def partitions(labels):
    if len(labels) == 6:
        yield labels
    else:
        for v in range(max(labels, default=-1)+2):
            yield from partitions(labels+[v])


def components():
    # Mirror blocks of normals in the order +0,+1,+2,-0,-1,-2.
    weights = (1, 2, 2, -1, -2, -2)
    total = passed = 0
    for blocks in partitions([]):
        total += 1
        if any(sum(w for i, w in zip(blocks, weights) if i == k)
               for k in set(blocks)):
            continue
        require(blocks[0] == blocks[3], "unpaired real-axis normal")
        require(blocks[1] in blocks[4:], "missing oblique partner")
        passed += 1
    require(total == 203, "partition count")
    print(f"PASS {passed} balanced partitions among all {total} partitions of six blocks.")


def check(q):
    half = K(Fraction(1, 2))
    for j in range(q):
        require(sine(q, -j) == -sine(q, j), "oddness")
        require(sine(q, q//2-j) == sine(q, j), "reflected angles")
        require(abs(sine(q, j)) <= q//4, "index too large")
    for k in (1, 2):
        c, d = coefficients(q, k)
        require(c == (T*half if k == 1 else K(Fraction(-1, 4))), "coefficient c")
        for j, a in enumerate(d, start=1):
            value = O
            if k == 2 and j == q//5:
                value = half
            if k == 2 and j == q//10:
                value = -half
            require(a == value, "coefficient d")
        w0 = signature(q, [0, q//4, 2, -3, 5, q-2])
        w1 = signature(q, [-1, 1, q//2, -q//4, 3, 9, 9])
        u, v = coordinates(q, k, w0, w1)
        for i in range(q//4):
            require(u[i]+v[i] == K(Fraction(w0[i])), "first equation")
            require(u[i]+c*v[i]+d[i] == K(Fraction(w1[i])), "second equation")


if __name__ == "__main__":
    components()
    for q in range(20, 341, 20):
        check(q)
    for b in range(5):
        for d in range(1, 6):
            n = sum(sum(map(abs, w)) <= b for w in product(range(-b, b+1), repeat=d))
            require(n == vectors(d, b), "vector count")
    print("PASS both path systems through order 340 and all 25 small vector counts.")
