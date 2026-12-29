"""Finite center tests for even-order turns, as derived in Offsets.md.

Index j=1,...,q/4 of a vector stands for sin(2*pi*j/q).
The vector is a formal expression, so different vectors may have equal values.
"""
from argparse import ArgumentParser
from fractions import Fraction
from math import comb

from verify import K, O, ONE, T, require


def vectors(d, b):
    """Number of integer d-tuples of l1 norm at most b."""
    return sum((1 << j)*comb(d, j)*comb(b, j) for j in range(min(d, b)+1))


def sine(q, j):
    """Return a signed index for sin(2*pi*j/q), with zero for a vanishing term."""
    j %= q
    s = 1
    if j > q//2:
        j = q-j
        s = -1
    return s * min(j, q//2-j)


def signature(q, reflections):
    # Each entry j is the starting normal -exp(2*pi*i*j/q) of a reflection step.
    require(q > 0 and q % 20 == 0, "need an order divisible by 20")
    values = [0]*(q//4)
    for j in reflections:
        idx = sine(q, j)
        if idx:
            values[abs(idx)-1] += 1 if idx > 0 else -1
    return tuple(values)


def coefficients(q, k):
    """Second equation u + c*v + d = w1. Terms of d use the sine basis."""
    require(k in (1, 2), "invalid partner")
    half = K(Fraction(1, 2))
    alpha1 = T*half
    alphak = alpha1 if k == 1 else -(ONE+T)*half
    c = half*(alpha1+alphak)
    d = tuple(K(Fraction(x, 2)) for x in signature(q, (q//5, -k*(q//5))))
    return c, d


def coordinates(q, k, w0, w1):
    """Exact expressions for u=h/y, v=x/y, given the two path signatures."""
    c, d = coefficients(q, k)
    require(len(w0) == len(w1) == len(d), "wrong dimension")
    u = tuple((K(Fraction(b))-e-c*K(Fraction(a)))/(ONE-c) for a, b, e in zip(w0, w1, d))
    v = tuple(K(Fraction(a))-x for a, x in zip(w0, u))
    return u, v


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("order", type=int)
    parser.add_argument("budget", type=int)
    args = parser.parse_args()
    q, m = args.order, args.budget
    if q <= 0 or q % 20 or m < 0:
        parser.error("need an order divisible by 20 and a nonnegative budget")
    n = vectors(q//4, m+4)
    print(f"Order {q}, at most {m} cuts")
    print(f"Each vector has {q//4} coefficients and norm at most {m+4}.")
    print(f"At most {n} formal vectors and {2*n*n} formal center descriptions.")
    print("The count permits repetitions and infeasible descriptions.")


if __name__ == "__main__":
    main()
