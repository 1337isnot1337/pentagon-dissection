"""Check line labels, sample real tilings and reject malformed point coordinates."""
from collections import defaultdict
from functools import cmp_to_key
from itertools import groupby
from rays import D, R, S, U, add, compare, inverse, location, status
from residues import TESTS, extra_sites, level, problem, quarter, residue, separation
from test_rays import geometry
from verify import require


def labels():
    # Four additive generators for the points and all twenty directed rays.
    for i in range(5):
        p = tuple(D//4 if j == i else 0 for j in range(4))
        for k in range(20):
            u = p, k
            far = add(p, tuple(v*(D//4) for v in U[k])), k
            if k % 2:
                require(all(residue(v[0]) == residue(p) for v in (R(u), S(u), far)),
                        "side residue")
            else:
                require(level(far) == level(R(u)) == level(u), "axis level")
                require(level(S(u)) == -level(u) % 5, "reflected level")
    try:
        quarter((0, 0, 0, 1))
    except ValueError:
        return
    raise ValueError("accepted an invalid point")


def extended(p, label, truth, count):
    """Check the conditional step without assuming an example attains 29."""
    rows = defaultdict(list)
    for v in p.sites:
        if status(v) == 3:
            line, pos = location(v)
            rows[line].append((pos, truth[p.names["cut", min(v, S(v))]]))
    missing = set()
    extra = set()
    for _, v, a, b, near in extra_sites(p):
        line, pos = location(v)
        cut = label(v, 0) != label(v, 1)
        if truth[a] != truth[b]:
            require(cut, "a source transition must give a cut")
            if not any(truth[x] for x in near):
                missing.add(v)
        if v not in extra:
            extra.add(v)
            rows[line].append((pos, cut))
    augmented = sum(bit for row in rows.values()
                    for bit, _ in groupby(t for _, t in sorted(row, key=cmp_to_key(compare))))
    require(augmented >= count + bool(missing), "missed run")
    return augmented


def measure(filename):
    inside, label, _ = geometry(filename)
    for case in ("center", "sides"):
        lower = TESTS[case][0]
        p = problem(case)
        truth = {p.off: False}
        for u in p.sites:
            for v in (u, S(u), inverse(u), inverse(S(u))):
                for bank in (0, 1):
                    key = p.member_key(v, bank)
                    b = inside(v, bank)
                    if b:
                        require(key in p.names, "missing variable")
                    if key in p.names:
                        require(truth.setdefault(p.names[key], b) == b, "merged different sectors")
            if status(u) == 3:
                cut = label(u, 0) != label(u, 1)
                x = p.names["cut", min(u, S(u))]
                require(truth.setdefault(x, cut) == cut, "mirror inconsistency")
        count = sum(v for w in p.runs for v, _ in groupby(truth[x] for x in w))
        weights, divisor = p.weights()
        for key, x in p.names.items():
            if key and key[0] == "start":
                truth[x] = not truth[key[1]] and truth[key[2]]
        require(all(any(truth[abs(x)] == (x > 0) for x in row) for row in p.clauses),
                "failed a geometric constraint")
        require(lower <= count == divisor*sum(w*truth[x] for x, w in weights.items()),
                "invalid count")
        print(filename, case, count)
        if case == "center":
            total = extended(p, label, truth, count)
            require(total >= TESTS["extended"][0], "insufficient augmented count")
            print(filename, "extended", total)


if __name__ == "__main__":
    labels()
    separation()
    for name in ("168.json", "182.json"):
        measure(name)
    print("PASS. Both drawings satisfy the line and sector tests.")
