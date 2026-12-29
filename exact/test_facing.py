"""Exhaustive tests for charges at the ends and interiors of cuts."""
from itertools import groupby, product

from facing import Facing, runs
from gaps import between
from rays import S, U, add
from verify import require


def line(k, n=5):
    # Use one slanted line and read each point in backward, forward order.
    v = add(U[k], U[k+1])
    require(between(v, k) and between(S((v, 0))[0], 19-k), "wrong orientation")
    p = Facing.__new__(Facing)
    p.names, p.clauses = {}, []
    p.off = p.var(None)
    p.bases = [tuple(j*q for q in v) for j in range(n)]
    p.changes = {(x, j): p.var((x, j)) for x in p.bases for j in range(20)}
    probes = [p.changes[x, j] for x in p.bases for j in (k+10, k)]
    weights = p.charges()
    exact = count = 0
    for word in product((False, True), repeat=2*n):
        on = {j for j, value in zip(probes, word) if value}
        required = {p.names["cost", i, k] for i in range(n)
                    if (word[2*i] and not any(word[1:2*i:2])) or
                    (word[2*i+1] and not word[2*i])}
        row_costs = set()
        for clause in p.clauses:
            if not any((abs(lit) in on) == (lit > 0) for lit in clause if lit not in weights):
                row_costs.update(v for v in clause if v in weights)
        actual = sum(bit for bit, _ in groupby(word))
        require(required == row_costs and len(required) <= actual, "invalid charge")
        count += 1
        exact += (len(required) == actual)
    return count, exact


def sample():
    p = Facing(False)
    require(len(p.bases) == 73 and len(p.sites) == 2129, "wrong sample")
    require(all(p.changes[x, k] == p.changes[S((x, 0))[0], 19-k]
                for x, k in p.changes), "a wedge differs from its mirror")
    for parity in (0, 1):
        weights, g = runs(p, parity)
        print(f"PASS parity {parity}, {len(p.runs)} sampled lines, "
              f"{len(weights)} weights, common factor {g}.")


if __name__ == "__main__":
    counts, matches = zip(*(line(k) for k in range(0, 10, 2)))
    print(f"PASS {sum(counts)} words, including {sum(matches)} with equality.")
    sample()
