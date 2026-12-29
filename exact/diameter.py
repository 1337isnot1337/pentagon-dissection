"""A finite obstruction to having a pentagon diagonal in one tile's point set.

The endpoints need not belong to the same component. See Diameter.md.
"""

from itertools import combinations, product

# A point near 9/10 undergoes the operations J R^j for the successive digits j.
# The second string lists the indices i for which J R^i x is in the pentagon.
SITES = {
    "A": ("", "014"),
    "B": ("0", "01234"),
    "C": ("1", "01"),
    "D": ("4", "04"),
    "E": ("11", "01234"),
    "F": ("44", "01234"),
    "G": ("02", "014"),
    "H": ("021", "01"),
    "I": ("024", "04"),
    "J": ("111", "04"),
    "K": ("114", "01"),
    "L": ("441", "04"),
    "M": ("442", "04"),
    "N": ("444", "01"),
}
PORTS = {a: tuple(map(int, s)) for a, (_, s) in SITES.items()}

# Each (a,i,b,j) gives J R^i x_a = R^j x_b as functions of the initial point.
# T and JT exchange roles at these locations.
LINKS = (
    ("A", 0, "B", 0),
    ("A", 1, "C", 0),
    ("A", 4, "D", 0),
    ("B", 2, "G", 0),
    ("C", 1, "E", 0),
    ("D", 4, "F", 0),
    ("G", 1, "H", 0),
    ("G", 4, "I", 0),
    ("E", 1, "J", 0),
    ("E", 3, "I", 4),
    ("E", 4, "K", 0),
    ("F", 1, "L", 0),
    ("F", 2, "M", 0),
    ("F", 4, "N", 0),
)


# Write a+b*tau as (a,b), where tau = (sqrt(5)-1)/2.
def sign(pair):
    a, b = pair
    p = 2 * a - b
    if p * b >= 0:
        return (p + b > 0) - (p + b < 0)
    delta = p * p - 5 * b * b
    assert delta
    return 1 if p * delta > 0 else -1


COS = ((2, 0), (0, 1), (-1, -1), (-1, -1), (0, 1))


def coordinates(word, start=9):
    # Five numbers 20 Re(z^i x), evaluated at start/10. The second part
    # records the linear coefficient of the input point as +/- z^k.
    x = tuple((start * a, start * b) for a, b in COS)
    s, k = 1, 0
    for j in map(int, word):
        # tau*(a+b*tau) = b + (a-b)*tau.
        y = x[j:] + x[:j]
        x = tuple((10 * b - u, 10 * (a - b) - v) for (a, b), (u, v) in zip(COS, y))
        s, k = -s, (j + k) % 5
    return x, s, k


def rotate(data, j):
    x, s, k = data
    return x[j:] + x[:j], s, (j + k) % 5


def inside(x):
    # All samples must lie strictly off every supporting line.
    signs = [sign((a + 10, b + 10)) for a, b in x]
    assert 0 not in signs
    return min(signs) > 0


def check_geometry():
    for a, (word, _) in SITES.items():
        assert inside(coordinates(word)[0])
        got = tuple(j for j in range(5) if inside(coordinates(word + str(j))[0]))
        assert got == PORTS[a], (a, got)
    for a, i, b, j in LINKS:
        assert coordinates(SITES[a][0] + str(i)) == rotate(coordinates(SITES[b][0]), j)


def check_two():
    # One undirected integer weight 0..4 per edge, incident sum five at each node.
    # At a degree two node each weight is at least one. E and F each have four
    # distinct slots leading to degree two nodes.
    low = {(a, i): 0 for a, v in PORTS.items() for i in v}
    high = {p: 4 for p in low}
    for _ in range(10):
        for a, indices in PORTS.items():
            for i in indices:
                rest = [(a, j) for j in indices if j != i]
                u = a, i
                low[u] = max(low[u], 5 - sum(high[v] for v in rest))
                high[u] = min(high[u], 5 - sum(low[v] for v in rest))
                if low[u] > high[u]:
                    return
        for a, i, b, j in LINKS:
            low[a, i] = low[b, j] = max(low[a, i], low[b, j])
            high[a, i] = high[b, j] = min(high[a, i], high[b, j])
    raise ValueError("No contradiction in edge weights")


# Elements of D are written R^i S^e, with the reflection applied first.
GROUP = tuple(product(range(5), range(2)))


def multiply(g, h):
    i, e = g
    j, f = h
    return ((i + (-j if e else j)) % 5, e ^ f)


def slot(i):
    return ((i, 0), ((-i) % 5, 1))


def options(triple, ports):
    active = tuple(g for i in ports for g in slot(i))
    for count in range(4):
        if 3 * count + len(active) < 10:
            continue
        for x in combinations(active, count):
            covered = {multiply(g, h) for g in triple for h in x}
            if len(covered) != 3 * count:
                continue
            y = set(GROUP) - covered
            if not y.issubset(active):
                continue
            yield {
                i: (tuple(g in x for g in slot(i)), tuple(g in y for g in slot(i)))
                for i in ports
            }


def compatible(triple, letters):
    pool = {a: list(options(triple, PORTS[a])) for a in letters}
    if not all(pool.values()):
        return False
    changed = True
    while changed:
        changed = False
        for a, i, b, j in LINKS:
            if a not in pool or b not in pool:
                continue
            for u, p, v, q in [(a, i, b, j), (b, j, a, i)]:
                allowed = {row[q][::-1] for row in pool[v]}
                new = [row for row in pool[u] if row[p] in allowed]
                if not new:
                    return False
                if len(new) < len(pool[u]):
                    changed = True
                    pool[u] = new
    return True


def check_three():
    triples = list(combinations(GROUP, 3))
    assert len(triples) == 120
    for letters, expected in [("C", 24), ("AC", 4), ("ABCEGI", 2), ("ABCEGHIJ", 0)]:
        triples = [c for c in triples if compatible(c, letters)]
        print(letters, len(triples))
        assert len(triples) == expected


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Please enable assertions")
    check_geometry()
    print("Checked", len(SITES), "neighborhoods and", len(LINKS), "links.")
    check_two()
    print("Two placements in each class fail the degree bounds.")
    check_three()
