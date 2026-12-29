"""Exercise tangent directions and both counters with exact sample colors."""
from itertools import groupby

from contacts import EDGES, H, compare, contact, violations
from euler import points
from pinches import DISTINCT, RAW, Pinches, color, probes, tangents
from test_contacts import actual
from verify import require


def geometry():
    for v in H:
        x, y = tangents(v)
        require(not violations(x) and not violations(y) and compare(x, y) < 0,
                "outward corner probe")
        i = H.index(v)
        require(x[1:] == ((EDGES[i-1][2]+10) % 20, 1), "bad incoming direction")
        require(y[1:] == (EDGES[i][2], 0), "bad outgoing direction")

    for p, sites in groupby(probes(points()), lambda u: u[0]):
        fan = list(sites)
        require(len(set(fan)) == len(fan), "repeated sample")
        if contact(fan[0]) is not None:
            require((fan[0], fan[-1]) == tangents(p), "tangent order")
    require(list(map(color, "acbdABCD")) == [0, 0, 1, 1, 2, 2, 3, 3], "copy labels")


def positive(model, name):
    seen = actual(name, list(model.choices))
    selected = {model.choices[v][seen[v][0]] for v in model.choices}
    truth = set(selected)
    for bit, events in model.events.items():
        if any(set(event) <= selected for event in events):
            truth.add(bit)
    for row in model.clauses[:-2]:
        if row[-1] > 0 and row[-1] not in model.events and row[-1] > len(model.edges):
            require(all(v < 0 for v in row[:-1]), "unexpected counter encoding")
            if all(-v in truth for v in row[:-1]):
                truth.add(row[-1])
    require(all(any((abs(x) in truth) == (x > 0) for x in row)
                for row in model.clauses[:-2]), "false clause in a valid example")
    a, b = [sum(x in truth for x in group) for group in (model.raw, model.distinct)]
    print(name, "ordinary score", a, "distinct score", b)
    require(a > RAW and b > DISTINCT, "expected both budgets to be exceeded")


if __name__ == "__main__":
    geometry()
    model = Pinches(points())
    for name in ("168.json", "182.json"):
        positive(model, name)
    print("PASS. Tangent directions and both scores on two known tilings.")
