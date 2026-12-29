"""Exercise the gap count on mirrored words and actual drawings."""
from itertools import groupby, product

from rays import L, P, R, S, U, Problem, cross, inverse, sign, status, sub
from returns import insertions, side_sample
from test_rays import geometry
from verify import require


def runs(rows, values):
    return sum(bit for row in rows for bit, _ in groupby(values[x] for x in row))


def gap_cost(p, values, extra):
    forced = set()
    for clause in p.clauses:
        y = clause[-1]
        require(y in extra, "unexpected variable")
        if not any(values[abs(v)] == (v > 0) for v in clause[:-1]):
            forced.add(y)
    return sum(extra[y] for y in forced)


def words():
    count = 0
    for d in (1, 3, 5):
        seq = [(tuple(x*j for x in U[d]), d) for j in range(1, 8)]
        for keep in product((False, True), repeat=7):
            p = Problem.__new__(Problem)
            p.build(seq + list(map(S, seq)))
            p.clauses.clear()
            rows = p.runs
            old = [u for u, keep_it in zip(seq, keep) if keep_it]
            extra = insertions(p, old + list(map(S, old)))
            for word in product((False, True), repeat=7):
                values = {p.off: False}
                for u, bit in zip(seq, word):
                    values[p.names["cut", min(u, S(u))]] = bit
                before = runs(p.runs, values)
                after = runs(rows, values)
                require(before + gap_cost(p, values, extra) == after, "wrong gap cost")
                count += 1
    print(f"PASS {count} mirrored words and masks.")


def mirror():
    # Positive orientation of P. A strictly negative cross product excludes
    # even the closed pentagon, including an endpoint of a template stroke.
    for x in (R((P[0], 10))[0], inverse((L, 0))[0]):
        require(any(sign(cross(sub(b, a), sub(x, a))) < 0
                    for a, b in zip(P, P[1:]+P[:1])), "endpoint still inside P")
    print("PASS neither direct placement can draw the whole mirror in one stroke.")


def sample(name):
    _, label, _ = geometry(name)
    p, old = side_sample(6)
    values = {p.off: False}
    for u in p.sites:
        if status(u) == 3:
            x = p.names["cut", min(u, S(u))]
            bit = label(u, 0) != label(u, 1)
            require(values.setdefault(x, bit) == bit, "inconsistent mirror")
    after = runs(p.runs, values)
    p.clauses.clear()
    extra = insertions(p, old)
    before = runs(p.runs, values)
    require(before + gap_cost(p, values, extra) == after, "side sample cost")
    require(before >= 26 and after >= 29, "too few side runs")
    print(f"PASS {name}, side runs {before} to {after}.")


if __name__ == "__main__":
    mirror()
    words()
    sample("168.json")
    sample("182.json")
