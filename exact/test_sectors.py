"""Exercise both sector formulas with exactly evaluated, feasible drawings."""
from itertools import groupby

from rays import S, hints, location, status
from sectors import BOUNDS, SectorTests, check_separation, side_sites
from test_rays import geometry
from verify import require


def invalid():
    # Substituting the same sites on both sides must break separation.
    same = side_sites("odd")
    for args in [(same, same, same), (side_sites("even"), same, side_sites("even"))]:
        try:
            check_separation(*args)
        except ValueError:
            continue
        raise ValueError("accepted overlapping counts")
    try:
        hints.check(2, [[1, 2], [-1, 2]], ["3 2 0 1 2 0"])
    except ValueError:
        return
    raise ValueError("accepted an unfinished proof")


def measure(name):
    inside, label, drawn = geometry(name)
    out = []
    for pen in (False, True):
        p = SectorTests()
        seen = {}
        truth = {p.off: False}
        for u in p.sites:
            a, b = label(u, 0), label(u, 1)
            for s, f in enumerate((a, b)):
                key = p.member_key(u, s)
                require(seen.setdefault(key, f) == f, "inconsistent angular sector")
            if status(u) == 3:
                x = p.names["cut", min(u, S(u))]
                require(truth.setdefault(x, a != b) == (a != b), "wrong mirror cut")
        if pen:
            p.template()
        for key, x in p.names.items():
            if key and key[0] == "sector":
                _, base, k = key
                a = inside((base, k), 0)
                b = inside((base, (k+1) % 20), 1)
                require(a == b, "opposite edges of a sector disagree")
                truth[x] = a
            elif key and key[0] == "pen":
                require(location(key[1])[0] in p.sources, "unknown template line")
                truth[x] = drawn(key[1])
        cost = sum(t for w in p.runs for t, _ in groupby(truth[x] for x in w))
        weights, scale = p.weights()
        for key, x in p.names.items():
            if key and key[0] == "start":
                truth[x] = not truth[key[1]] and truth[key[2]]
        require(all(any(truth[abs(v)] == (v > 0) for v in row) for row in p.clauses),
                "the drawing fails a sector clause")
        require(cost == scale*sum(w*truth[x] for x, w in weights.items()),
                "inconsistent run count")
        require(cost >= BOUNDS[pen][0], "feasible score below the claimed bound")
        out.append(cost)
    print(name, out[0], "cut runs and", out[1], "template runs on the second set.")


if __name__ == "__main__":
    invalid()
    for file in ("168.json", "182.json"):
        measure(file)
    print("PASS. Both drawings satisfy the sector and template tests.")
