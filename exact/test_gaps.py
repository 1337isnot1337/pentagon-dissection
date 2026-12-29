"""Check ordered gaps exhaustively on seven bits and sample two exact drawings."""
from itertools import groupby, product

from gaps import Wedges, between, ordered_gaps, sides
from rays import Problem, S, U, add, location, sign, status, sub, cross
from residues import CenterTests, SideTests
from test_rays import geometry
from verify import require


def runs(word):
    return sum(x for x, _ in groupby(word))


def gap_words():
    # Take points in increasing order on the axis. Isolate the new clauses.
    seq = [((24*j, 0, 0, 0), 0) for j in range(-3, 4)]
    for keep in product([False, True], repeat=7):
        p = Problem.__new__(Problem)
        p.build(seq)
        p.clauses.clear()
        ordered_gaps(p, [u for u, yes in zip(seq, keep) if yes])
        for word in product([False, True], repeat=7):
            vals = {p.off: False}
            vals.update({p.names["cut", u]: b for u, b in zip(seq, word)})
            ok = all(any(vals[abs(v)] == (v > 0) for v in row) for row in p.clauses)
            before = sum(runs(vals[v] for v in row) for row in p.runs)
            require(before == runs(b for b, yes in zip(word, keep) if yes), "old count")
            require(ok == (before == runs(word)), "wrong monotonicity test")


def first_points():
    for j in range(20):
        w = add(U[j], U[(j+1) % 20])
        require([k for k in range(20) if between(w, k)] == [j], "wrong wedge")
        require(not any(between(U[j], k) for k in range(20)), "accepted a boundary")
        require(between(S((w, 0))[0], 19-j), "wrong reflected wedge")
    p = Wedges()
    p.clauses.clear()
    firsts = p.firsts()
    # Simulate a single slanted line joining two test points and its mirror.
    # The represented half of this pair must contribute just one start.
    count = 0
    for x, k in p.changes:
        if k % 2 or k >= 10:
            continue
        for q in p.bases:
            v = sub(x, q)
            if not between(v, k):
                continue
            require(not any(sign(cross(v, U[j])) == 0 for j in range(10)), "grid direction")
            yes = {p.changes[x, k+10], p.changes[q, k]}
            forced = {row[1] for row in p.clauses if -row[0] in yes and not yes.intersection(row[2:])}
            require(forced == {p.names["first", q, k]} <= firsts.keys(), "wrong first point")
            count += 1
    require(count > 0, "no slanted tests")
    print(f"PASS {count} pairs of points across open wedges.")


def sample(name):
    _, label, _ = geometry(name)

    def score(p):
        values = {}
        for u in p.sites:
            if status(u) == 3:
                x = p.names["cut", min(u, S(u))]
                bit = label(u, 0) != label(u, 1)
                require(values.setdefault(x, bit) == bit, "mirror mismatch")
        keys = dict.fromkeys(location(u)[0] for u in p.sites if status(u) == 3)
        require(len(keys) == len(p.runs), "incomplete run list")
        return tuple(sum(runs(values[v] for v in row) for (d, _), row in zip(keys, p.runs)
                         if d % 2 == j) for j in (0, 1))

    center = score(CenterTests())
    side = SideTests()
    before = score(side)
    side.build(sides().sites)
    after = score(side)
    free = Wedges()
    for x, k in free.changes:
        require(label((x, k), 0) == label((x, (k+1) % 20), 1), "unexpected off-grid change")
    base = Problem(0, 1, 9)
    axis = score(base)
    free.build(free.sites + base.sites)
    combined = score(free)
    require(center[0] >= 31 and center[1] == 0, "incorrect center count")
    require(after[1] >= before[1] >= 26 and after[1] >= 27, "incorrect side count")
    require(combined[0] >= axis[0] >= 17, "incorrect axis count")
    print(f"PASS {name}, center {center}, sides {before[1]} to {after[1]}, "
          f"axis lines {axis[0]} to {combined[0]}.")


if __name__ == "__main__":
    gap_words()
    print("PASS all 16,384 seven-bit tests.")
    first_points()
    for example in ("168.json", "182.json"):
        sample(example)
