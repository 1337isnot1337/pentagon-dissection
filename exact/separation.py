"""Exact coordinate checks for the separating arcs in Components.md.

The topological part is a written proof. This checks its affine functions,
supporting lines, strict signs at the special points and chord images.
"""
from fold import ORIGIN, PENTAGON, TOP, follow, turn
from verify import O, ONE, T, add, cross, mirror, require, sub

HALF = ONE / (ONE + ONE)
r = (ONE + T)*HALF
a = T  # Imaginary coordinates are in units of sin(72 degrees).


def x(p):
    return p[0] + p[1]*T*HALF


def y(p):
    return p[1]


def xy(u, v):
    return u-v*T*HALF, v


def average(p, q):
    u, v = add(p, q)
    return u*HALF, v*HALF


def alpha(p):
    return a*(x(p)+r*HALF) - r*y(p)


def beta(p):
    return a*(HALF-x(p)) + r*y(p)


def gamma(p):
    return a*(HALF-x(p)) - r*y(p)


def psi(p):
    return alpha(mirror(p))


def check():
    # Identities of affine maps need only be checked at three noncollinear sites.
    for w in (ORIGIN, TOP, PENTAGON[1]):
        require(alpha(w) == y(turn(w)), "alpha")
        require(beta(w) == y(turn(mirror(w), True)), "beta")
        require(gamma(w) == y(turn(w, True)), "gamma")
        require(psi(w) == y(follow(w, "b")), "psi")
    require(turn(ORIGIN, True) == xy(O, a*HALF), "inverse translation")
    require(x(turn(ORIGIN)) > O, "forward translation")
    require(PENTAGON[2:4] == [xy(-r, a), xy(-r, -a)], "opposite side")
    require(all(-r < x(p) for p in PENTAGON if p not in PENTAGON[2:4]), "minimum x")
    require(all(x(p) < ONE for p in PENTAGON[1:]), "maximum x")

    d = xy(-r, O)
    m = average(d, PENTAGON[2])
    q = average(TOP, PENTAGON[1])
    h = xy(-r*HALF, O)
    k = xy(HALF, O)
    require(follow(m, "b") == TOP and follow(h, "b") == k, "chord image")
    require(follow(m, "c") == q, "other arc midpoint")
    require(cross(sub(PENTAGON[1], TOP), sub(follow(d, "c"), TOP)) == O,
            "side does not map into the top supporting line")
    require(psi(d) < O < psi(PENTAGON[2]) and psi(m) == psi(h) == O, "chord signs")
    require(alpha(d) < O and alpha(PENTAGON[2]) < O, "arc side")
    require(alpha(q) > O and gamma(q) < O, "image cap")
    require(alpha(k) > O and alpha(TOP) > O, "axis alpha")
    require(beta(k) == gamma(k) == O and beta(TOP) < O and gamma(TOP) < O, "axis signs")
    print("PASS. Affine identities, boundary signs and separating chord verified.")


if __name__ == "__main__":
    check()
