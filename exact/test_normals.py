"""Direct checks of the signed length recurrence, count and two polygonal examples."""
from collections import Counter, defaultdict
from fractions import Fraction
from math import gcd
from pathlib import Path
import json

from normals import lower, turns
from verify import K, O, ONE, T, add, cross, mirror, point, require, rotate, sides, sub


def recurrence(p, q):
    """Use angles measured in turns and lengths in half side lengths."""
    require(q % 5 == 0 and gcd(p, q) == 1, "need a primitive turn of order divisible by five")
    # Index t stands for the outward normal -exp(2 pi i t).
    t = Fraction()
    edge = {Fraction(j, 5) for j in range(5)}
    prev = 1
    values = {}
    for _ in range(q):
        t = (t+Fraction(p, q)) % 1
        opposite = (t+Fraction(1, 2)) % 1
        cur = 2*(int(t in edge)-int(opposite in edge))-prev
        values[t] = cur
        prev = cur
    require(len(values) == q, "short orbit")
    if values[0] != 1:
        return None
    for t, current in values.items():
        require(abs(current) == 1, "unexpected magnitude")
        opposite = (t+Fraction(1, 2)) % 1
        if opposite in values:
            require(current == -values[opposite], "wrong sign on the opposite normal")
        require(values[-t % 1] + current == 2*(int(t in edge)-int(opposite in edge)),
                "wrong reflected total")
    directions = {t % Fraction(1, 2) for t in values}
    directions.difference_update(t % Fraction(1, 2) for t in edge)
    directions.add(Fraction(1, 4))  # normal to the mirror
    return len(directions)


def check_orders():
    # For fixed q the primitive p permute the normals. Check a representative
    # through order 350, then all primitive choices through 60.
    for q in range(5, 351, 5):
        for p in range(1, q//2+1 if q <= 60 else 2):
            if gcd(p, q) == 1:
                require(recurrence(p, q) == lower(q), "wrong recurrence")
    expected = {58: (132, 107), 167: (1010, 810)}
    for budget, (n, filtered) in expected.items():
        enumerated = set(turns(budget, corners=False))
        require(len(enumerated) == n, "turn count")
        # Independent enumeration on all denominators, then reduction.
        candidates = set()
        for q in range(5, 2*(budget+5)+1, 5):
            cost = recurrence(1, q)
            if cost is not None and cost <= budget:
                candidates.update(Fraction(p, q) for p in range(1, q//2+1)
                                  if Fraction(p, q).denominator == q)
        require(enumerated == {(x.numerator, x.denominator) for x in candidates}, "list mismatch")
        kept = {x for x in candidates if 360*x <= 144}
        require(len(kept) == filtered and max(kept) == Fraction(2, 5), "angular cutoff")
        require(set(turns(budget)) == {(x.numerator, x.denominator) for x in kept}, "corner list")


def horizontal(data):
    """Cancel internal cell edges before computing the two bars in the figure."""
    center = point(data["center"])
    half = K(Fraction(1, 2))
    events = defaultdict(Counter)
    for cell in data["convex_cells"]:
        g = list(map(point, cell))
        turned = [add(center, rotate(sub(p, center), data["rotation_steps"])) for p in g]
        for poly in (g, [mirror(p) for p in reversed(turned)]):
            for a, b in sides(poly):
                y = a[0]+T*a[1]*half
                if y == b[0]+T*b[1]*half:
                    events[y][a[1]] += 1
                    events[y][b[1]] -= 1
    down = up = O
    for row in events.values():
        last, net = O, 0
        for x in sorted(row):
            if net == -1:
                down += x-last
            elif net == 1:
                up += x-last
            else:
                require(net == 0, "bad edge multiplicity")
            last, net = x, net+row[x]
        require(net == 0, "unbalanced endpoints")
    length = sub(rotate((ONE, O), 2), rotate((ONE, O), 3))[1]
    require(down/length == K(Fraction(2), Fraction(-1, 4)), "downward length")
    require(up/length == K(Fraction(3, 2), Fraction(-1, 4)), "upward length")
    print("PASS exact lengths for both bars in the figure.")


def sample(name):
    data = json.loads(Path(__file__).with_name(name).read_text())
    if name == "168.json":
        horizontal(data)
    steps = data["rotation_steps"]
    # Directed CCW side vector of length L with outward normal -1.
    side = sub(rotate((ONE, O), 3), rotate((ONE, O), 2))
    totals = [O]*5
    for raw in data["convex_cells"]:
        tile = list(map(point, raw))
        # Positions do not affect lengths. Reverse the reflected cell.
        image = [mirror(rotate(v, steps)) for v in reversed(tile)]
        for poly in (tile, image):
            for a, b in sides(poly):
                tangent = sub(b, a)
                for j in range(5):
                    w = rotate(tangent, -j)
                    if cross(w, side) == O:
                        totals[j] += w[1]/side[1]
                        break
    require(totals == [K(Fraction(1, 2))]*5, "wrong signed boundary")
    print("PASS", name, "has signed lengths L/2 in all five outward normal directions.")


if __name__ == "__main__":
    check_orders()
    print("PASS recurrence and lists of turn angles.")
    for filename in ("168.json", "182.json"):
        sample(filename)
