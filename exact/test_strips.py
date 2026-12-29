"""Exact checks of the polynomial step, counts and parallel lines in Strips.md."""
from collections import defaultdict
from fractions import Fraction
from math import gcd
from pathlib import Path
import json

from strips import bound, candidates, doubled, phi
from verify import O, ONE, add, cross, mirror, point, require, rotate, sub


def quotient(a, b):
    """Monic exact division in ascending powers."""
    a = list(a)
    c = [0]*(len(a)-len(b)+1)
    for i in range(len(c)-1, -1, -1):
        c[i] = a[i+len(b)-1]
        for j, u in enumerate(b):
            a[i+j] -= c[i]*u
    require(not any(a), "nonzero remainder")
    return c


def degrees():
    known = {}
    for q in range(1, 171):
        poly = [-1]+[0]*(q-1)+[1]
        for d, factor in known.items():
            if q % d == 0:
                poly = quotient(poly, factor)
        known[q] = poly
        degree = sum(gcd(q, i) == 1 for i in range(1, q+1))
        require(len(poly)-1 == degree == phi(q), "wrong degree")
        if q % 10 != 5:
            continue
        m = q//2
        expected = set()
        for a in range(1, m+1):
            if 2*(m-a) < degree:
                expected.update((a, q-a))
        require(set(doubled(q)) == expected and len(expected) == degree, "wrong strip")
        for k in range(m+1):
            # The coefficients of sin(k theta)-sin((k+1) theta) are
            # represented by differences of formal powers X^k - X^(-k).
            def diff(i):
                d = defaultdict(int)
                for exponent, c in ((i, 1), (-i, -1), (i+1, -1), (-i-1, 1)):
                    d[exponent % q] += c
                return d
            h = m-k
            c = diff(m)
            left = diff(k)
            right = diff(q-1-k)
            for i in range(q):
                require(2*left[i] == c[(i+h) % q]+c[(i-h) % q] == 2*right[i],
                        "wrong polynomial identity")
    print("PASS cyclotomic degrees, doubled indices and symmetric differences through order 170.")


def sample(filename):
    table = json.loads(Path(__file__).with_name(filename).read_text())
    c = point(table["center"])
    steps = table["rotation_steps"]
    # For order five the five original sides account for offset zero
    # after translation by the first endpoint of each corresponding side.
    vertex = (ONE, O)
    t = sub(rotate(vertex, 3), rotate(vertex, 2))
    lines = [{O} for _ in range(5)]
    frame = [(rotate(t, j*steps), rotate(vertex, 2+j*steps)) for j in range(5)]
    for row in table["strokes"]:
        u, v = map(point, row)
        for move in (False, True):
            for reflect in (False, True):
                a, b = u, v
                if move:
                    a, b = (add(c, rotate(sub(p, c), steps)) for p in (a, b))
                if reflect:
                    a, b = mirror(a), mirror(b)
                for j, (w, anchor) in enumerate(frame):
                    if cross(sub(b, a), w) == O:
                        lines[j].add(cross(sub(a, anchor), w))
    sizes = [len(s) for s in lines]
    require(all(sizes[j] >= 2 for j in doubled(5)), "missing parallel support")
    print(f"PASS {filename} has {sizes} lines, including sides, in the five normal directions.")


if __name__ == "__main__":
    degrees()
    for budget, odd, even in ((58, 23, 58), (167, 158, 423)):
        data = candidates(budget)
        require(len(data) == odd+even and sum(q % 2 for p, q in data) == odd,
                "bad turn count")
        require(all(bound(q) <= budget and 0 < Fraction(p, q) <= Fraction(2, 5)
                    for p, q in data), "bad turn")
    print("PASS both tables of angles.")
    for name in ("168.json", "182.json"):
        sample(name)
