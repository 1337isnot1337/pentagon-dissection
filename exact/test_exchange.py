"""Classify exchanges of at most four equal patches per template.

Compare actual isometries as maps on three affinely independent points.
The equality is between multisets of maps, independent of the patch shape.
"""
from collections import Counter
from itertools import product

from exchange import G, U, W, signature
from rays import D, P as VERTICES, R, S, inverse
from verify import require

FRAME = ((0, 0, 0, 0), VERTICES[0], VERTICES[1])
GEN = {"R": R, "S": S, "r": inverse}


def apply(word, frame=FRAME):
    for letter in reversed(word):
        f = GEN[letter]
        frame = tuple(f((p, 0))[0] for p in frame)
    return frame


def invert(word):
    return word[::-1].translate(str.maketrans("Rr", "rR"))


def pack(old, new):
    return frozenset(old), frozenset(new)


def exchange_at(old, new, first):
    shift = apply(invert(first))
    return pack([apply(w, shift) for w in old], [apply(w, shift) for w in new])


def cycles():
    """Normalize the first old edge to identity, entering its I end."""
    def walk(path, end):
        if len(path) % 2 == 0 and (end == FRAME or apply("S", end) == FRAME):
            yield pack(path[::2], path[1::2])
        if len(path) < 8:
            for flip, enter in product(("", "S"), (0, 1)):
                joint = apply(flip, end)
                nxt = apply("r", joint) if enter else joint
                if nxt not in path:
                    out = nxt if enter else apply("R", nxt)
                    yield from walk(path+[nxt], out)
    yield from walk([FRAME], apply("R"))


def main():
    for word in W:
        coords = tuple((x.a*D, x.b*D, y.a*D, y.b*D) for x, y in signature(word))
        require(coords == apply(word) and apply(word, apply(invert(word))) == FRAME,
                "inconsistent isometries")
    new = tuple(h+"S" for h in U)
    expected = {exchange_at(U, new, first) for first in U}
    require(expected == {exchange_at(new, U, first) for first in new}, "reverse not included")
    found = set(cycles())
    for old, alt in found:
        a, b = (Counter(apply(g, w) for g in G for w in half) for half in (old, alt))
        require(a == b, "bad cycle")
    print("Distinct normalized pairs by number of patches:",
          [sum(len(a) == n for a, b in found) for n in range(1, 5)])
    require(found == expected, "unexpected short exchange")
    print("PASS all short exchanges equivalent under common right composition.")


if __name__ == "__main__":
    main()
