"""Controls for small.py, including an actual five-color pentagon dissection."""

from itertools import islice, permutations
import small as s


def congruences():
    # Real directions may be fractional. Eliminate 6x+5 and 4x modulo 10.
    rows = [(6, 5), (4, 0)]
    for p in permutations(rows):
        basis = s.add_rows((None,), p)
        assert basis is not None
        assert s.add_rows(basis, [(2, -5)]) is not None
        assert s.add_rows(basis, [(2, -4)]) is None
    for p in permutations([(1, -1, 0), (1, 1, 0), (2, 0, 1)]):
        assert s.add_rows((None, None), p) is None
    for p in permutations([(2, 1, 4), (1, -2, 7), (5, 0, -5)]):
        assert s.add_rows((None, None), p) is not None


def fan():
    # All five cuts end at the center. Put one tip at each corner.
    m = 5
    spec = (((), tuple(range(m))),)
    count = 0
    for ext, nxt, after, tips in s.rotations_on_graph(m, spec):
        (order,) = s.outsides(ext)
        graph = s.layout(order, nxt, after, tips)
        ids = tuple(abs(tips[v]) - 1 for v in order)
        for inside, groups in s.borders(spec, order, graph, ids, copies=5):
            if any(inside):
                continue
            cells = s.expand(m, spec, graph, inside, groups)
            assert cells and len(cells) == 5
            assert all(c.kind == (3, 0) for c in cells)
            (tiles,) = s.colorings(cells, 5)
            assert s.possible(tiles, m)
            count += 1
    assert count == 24


def rings():
    # Join the center to each vertex. Add a concentric half-size pentagon.
    # Tile i consists of inner triangle i and outer trapezoid i+2.
    # Each edge direction is known up to reversal.
    m = 10
    inner = []
    outer = []
    labels = {6 + i: i for i in range(5)}
    for i in range(5):
        j = (i + 1) % 5
        inner.append(
            s.Cell([(0, 1 + i, 1 + i), (1 + i, 1 + j, 6 + i), (1 + j, 0, -1 - j)], labels)
        )
        outer.append(
            s.Cell(
                [
                    (1 + i, 6 + i, 1 + i),
                    (6 + i, 6 + j, 11 + i),
                    (6 + j, 1 + j, -1 - j),
                    (1 + j, 1 + i, -6 - i),
                ],
                labels,
            )
        )
    # First five variables are the spokes. The rest follow the sides.
    # Units here are 18 degrees, so multiply a constant term by two.
    x = [-7 + 4 * i for i in range(5)] + [4 * i for i in range(5)] + [2]
    direct = tuple((u, outer[(i + 2) % 5]) for i, u in enumerate(inner))
    assert direct in s.colorings(tuple(inner + outer), 5)
    assert s.possible(direct, m)
    for sign in (1, -1):
        for i in range(5):
            dst = inner[i], outer[(i + 2 * sign) % 5]
            # There are 3*4 shifts of the two polygons for each sign.
            start = 0 if sign == 1 else 12
            systems = islice(s.equations(direct[0], dst, m), start, start + 12)
            assert any(
                all(sum(a * b for a, b in zip(row, x)) % 20 == 0 for row in rows)
                for rows in systems
            )


def gaps():
    # In a three-way coincidence each pair must be new.
    ids = (0, 1, 2, 3, 4)
    choices = set(s.real_gaps(5, ids, {(0, 2)}))
    assert (2, 3, 4) not in choices and (1, 2, 3) in choices
    assert (0, 1, 2, 3, 4) in choices


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Please enable assertions")
    congruences()
    gaps()
    fan()
    rings()
    assert s.check(2, 4) == (8, 8, 8)
    print(
        "Checked modular elimination, multiple boundary hits, 24 fans and two-component motions."
    )
