#!/usr/bin/env python3
"""Check the three corner patterns with three copies related by D5.

The fourth column gives only the set of vertices in that tile. There is
no assumption that the fourth placement itself preserves the pentagon.
"""
from collections import Counter
from itertools import combinations

GROUP = [(s, i) for s in (1, -1) for i in range(5)]
ID = (1, 0)
POSSIBLE = [()] + [(i,) for i in range(5)] + [(i, (i + 1) % 5) for i in range(5)]


def act(g, x):
    return (g[0] * x + g[1]) % 5


def image(g, vertices):
    return tuple(act(g, x) for x in vertices)


def compose(g, h):
    return g[0] * h[0], act(g, h[1])


def inverse(g):
    s, i = g
    return s, -s * i % 5


def triple_images(triple, first, fourth):
    copies = [image(g, first) for g in triple]
    counts = Counter(x for vertices in copies + [fourth] for x in vertices)
    if len(counts) < 5:
        return False
    # Whether a mark fills its entire 108-degree angle cannot change.
    return all(len({counts[x] == 1 for x in three}) == 1 for three in zip(*copies))


def canonical(triple, first, fourth):
    """Relabel by a pentagon symmetry and take any triple member as reference."""
    codes = set()
    for g in GROUP:
        for a in triple:
            change = inverse(compose(g, a))
            maps = tuple(sorted(compose(compose(g, u), change) for u in triple))
            v = tuple(sorted(image(compose(g, a), first)))
            w = tuple(sorted(image(g, fourth)))
            codes.add((maps, v, w))
    return min(codes)


def normal_form(turn, mirror, first, fourth):
    return canonical([ID, (1, turn), (-1, mirror)], first, fourth)


def check():
    for g in GROUP:
        assert compose(g, inverse(g)) == compose(inverse(g), g) == ID
        for h in GROUP:
            for x in range(5):
                assert act(compose(g, h), x) == act(g, act(h, x))

    forms = Counter()
    tested = same_sign = 0
    for a, b in combinations(GROUP[1:], 2):
        triple = [ID, a, b]
        for first in POSSIBLE:
            for fourth in POSSIBLE:
                tested += 1
                if not triple_images(triple, first, fourth):
                    continue
                if a[0] == b[0] == 1:
                    same_sign += 1
                    continue
                forms[canonical(triple, first, fourth)] += 1

    expected = [normal_form(1, 2, (0,), (3, 4)),
                normal_form(2, 1, (0,), (3, 4)),
                normal_form(2, 4, (0, 1), (1,))]
    assert tested == 4356 and same_sign == 15
    assert len(forms) == len(set(expected)) == 3 and set(forms) == set(expected)
    assert sum(forms.values()) == 75
    print(tested, "tested,", same_sign, "excluded by orientation,", sum(forms.values()),
          "with the necessary vertex incidences")
    print("Numbers of descriptions of cases I, II and III:", *(forms[w] for w in expected))


if __name__ == "__main__":
    check()
