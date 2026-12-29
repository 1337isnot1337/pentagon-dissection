#!/usr/bin/env python3
"""Check 72-degree tilings and corner coordinates in Q(sqrt(5))."""
from fractions import Fraction
import json
from pathlib import Path

from verify import K, O, ONE, T, add, analyze, mirror, point, require, rotate, sub

F = ONE + T
TWO = K(Fraction(2))
FOUR = K(Fraction(4))
HALF = ONE/TWO
H = F*HALF
U = (ONE, O)
# (The normalized horizontal displacement x, the inverse scale m).
EXAMPLES = {517: (T, FOUR), 463: (TWO*T*T, FOUR*T),
            2235: (O, FOUR*(TWO-T))}


def scale(a, p):
    return tuple(a*v for v in p)


def pivot(x):
    # -z^3 - x in the coordinates of the drawing scaled by m.
    return sub(scale(-ONE, rotate(U, 3)), (x, O))


def chart(p, j, m):
    # e^(i*pi/5) = -z^3. Work with the two real dot products.
    local = rotate(p, -j)
    values = []
    for k in (2, 3):
        a, b = rotate(local, k)
        values.append((m*H + a + T*HALF*b)/(TWO*(ONE-H*H)))
    return tuple(values)


def moves(x):
    y, v, d = ONE-F*x, F*(ONE-x), F-x
    return (
        ((y, -ONE), (v, ONE), (ONE, v), (-ONE, y)),
        ((d, y), (-x, v), (-y, ONE), (-v, -ONE)),
        ((x, d), (-d, -x), (-d, -y), (x, -v)),
        ((-v, x), (-y, -d), (-x, -d), (d, x)),
        ((-ONE, -v), (ONE, -y), (v, -x), (y, d)),
    )


def check_charts():
    # These maps are affine. The two x values and three point values
    # suffice for identities in x and p. Five vertices check the domain.
    for j in range(5):
        corners = [chart(rotate(U, j+i), j, ONE) for i in range(5)]
        require(corners == [(O, O), (O, F), (F, F*F), (F*F, F), (F, O)],
                "incorrect pentagon in side coordinates")
        for x in (O, ONE):
            c = pivot(x)

            def move(p, k):
                return add(c, rotate(sub(p, c), k))

            for p in ((O, O), U, rotate(U, 1)):
                images = (move(p, 1), mirror(move(mirror(p), -1)),
                          move(p, -1), mirror(move(mirror(p), 1)))
                start = chart(p, j, ONE)
                for w, delta, k in zip(images, moves(x)[j], (1, 1, -1, -1)):
                    require(chart(w, j+k, ONE) == add(start, delta),
                            "incorrect partner coordinates")
    print("PASS. Five pentagon charts and all twenty partner moves.")


def check_example(cuts, x, m):
    data = json.loads((Path(__file__).with_name("Seventy") / f"{cuts}.json").read_text())
    center = point(data["center"])
    require(data["rotation_steps"] == 1, "not a 72-degree turn")
    require(scale(m, center) == pivot(x), "unexpected center")
    cells = [list(map(point, row)) for row in data["convex_cells"]]
    result = analyze(cells, center, 1)
    require(result == data["metrics"] and result["interior_segments"] == cuts,
            "incorrect counts")
    print("PASS.", cuts, "cuts,", result["regions_per_color"],
          "regions per color, exact coverage and disjoint interiors.")


def directions(cuts):
    """Return the lattice coordinates of the permitted x for nonexceptional m."""
    # A and B both occur in coordinate ranges containing 0.
    bound = cuts//2+2
    for b in range(-bound, bound+1):
        for a in range(-bound, bound+1):
            x = K(Fraction(a+b), Fraction(b))
            if x != O and not T <= x <= TWO*T*T:
                continue
            if (a+3*b+1) % 5 == 0:
                continue
            xs = (0, a, a+b, a+b-1)
            ys = (0, b, b-1, a+2*b-1)
            row = max(xs)-min(xs)
            col = max(ys)-min(ys)
            if row+col <= bound:
                yield a, b


if __name__ == "__main__":
    check_charts()
    for n, parameters in EXAMPLES.items():
        check_example(n, *parameters)
    positions = sorted(directions(167))
    print("Possible (A,B) at 167 cuts if m/4 is nonzero modulo sqrt(5):")
    print(positions)
