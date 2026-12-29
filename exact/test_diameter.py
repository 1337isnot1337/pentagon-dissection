"""Independent check using individual points in a fifth-root basis."""

import diameter as p
from itertools import combinations, product
from functools import cache

# Store the affine function x -> a(x) + b, where a(x) is
# +/- z^i x or +/- z^i conjugate(x). The 5-tuple represents 10*b.
T = (0, 10, 0, 0, 10)
X = (1, 0, False, (0, 0, 0, 0, 0))


def normalize(c):
    return tuple(x - c[4] for x in c)


def d(g, y):
    a, r = g
    sign, i, h, c = y
    t = -1 if r else 1
    return sign, (a + t * i) % 5, h ^ r, normalize([c[(t * (k - a)) % 5] for k in range(5)])


def j(y):
    s, i, h, c = y
    return -s, i, h, normalize([a - b for a, b in zip(T, c)])


def pos(word):
    y = X
    for a in word:
        y = j(d((int(a), False), y))
    return y


@cache
def inside(y):
    s, i, h, c = y
    w = list(c)
    w[i] += s * 9
    for k in range(5):
        a, b = 10, 10
        for t, q in enumerate(w):
            # 2*cos(2 pi (t-k)/5) in {2,tau,-1-tau}
            m = (t - k) % 5
            if m == 0:
                a += 2 * q
            elif m in (1, 4):
                b += q
            else:
                a -= q
                b -= q
        # Rational bounds on tau verified below.
        lo = min(a * 1000000 + b * v for v in (618033, 618034))
        hi = max(a * 1000000 + b * v for v in (618033, 618034))
        assert hi < 0 or lo > 0
        if hi < 0:
            return False
    return True


D = tuple(product(range(5), (False, True)))


@cache
def entry(g, y):
    # g = d or d J
    k, r, flip = g
    a = d((k if r else -k, r), y)
    b = j(a)
    return (b if flip else a) if inside(a) and inside(b) else None


def positions():
    for a, (word, _) in p.SITES.items():
        y = pos(word)
        assert inside(y)
        available = tuple(k for k in range(5) if inside(j(d((k, False), y))))
        assert available == p.PORTS[a]
        for g in D:
            yield d(g, y)
    for a, u, b, v in p.LINKS:
        assert j(d((u, False), pos(p.SITES[a][0]))) == d((v, False), pos(p.SITES[b][0]))


def place():
    a = [(k, r, False) for k, r in D]
    b = [(k, r, True) for k, r in D]
    for triple in combinations(a, 3):
        yield triple + (b[0],)
    for k in a[1:]:
        for pair in combinations(b, 2):
            yield (a[0], k) + pair


def fails(rows):
    # A site must have exactly one covering copy.
    known = {}
    while True:
        size = len(known)
        rest = []
        for row in rows:
            chosen = sum(known.get(g, False) for g in row)
            unset = [g for g in row if g not in known]
            if chosen > 1 or not chosen and not unset:
                return True
            if chosen:
                for g in unset:
                    known[g] = False
            elif len(unset) == 1:
                known[unset[0]] = True
            else:
                rest.append(unset)
        if len(known) == size:
            return False
        rows = rest


def inspect():
    assert 618033 * 1618033 < 10**12 < 618034 * 1618034
    points = list(positions())
    ids = {}
    table = {
        g: [
            ids.setdefault(t, len(ids)) if (t := entry(g, y)) is not None else -1
            for y in points
        ]
        for g in {(k, r, b) for k, r in D for b in [True, False]}
    }
    live = []
    n = 0
    for gs in place():
        rows = [[v for v in row if v >= 0] for row in zip(*(table[g] for g in gs))]
        n += 1
        if not fails(rows):
            live.append(gs)
    assert not live, live[:2]
    assert (n, len(points), len(ids)) == (525, 140, 100)
    print(
        f"All {n} placements fail on {len(points)} samples with {len(ids)} membership variables."
    )


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Please enable assertions")
    assert not fails([[0, 1], [1, 2], [2, 3]])
    assert fails([[0], [0, 1], [1]])
    assert fails([[]])
    inspect()
