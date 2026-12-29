"""Check the Euler encoding on actual tiles and exercise the proof checker."""
from itertools import product
from pathlib import Path
import json

from euler import BOUND, DATA, Junctions, points, rup
from test_contacts import actual
from verify import require


def evaluate(rows, truth, inputs):
    # The counter clauses occur in dependency order. Set exactly the bits
    # implied by the inputs. Leave other bits false.
    for row in rows:
        if row[-1] not in inputs and row[-1] > 0:
            require(all(v < 0 for v in row[:-1]), "unexpected counter clause")
            if all(-v in truth for v in row[:-1]):
                truth.add(row[-1])


def positive(model, filename):
    table = json.loads(Path(__file__).with_name(filename).read_text())
    budget = 4*table["metrics"]["regions_per_color"]-2
    seen = actual(filename, list(model.choices))
    selected = {model.choices[u][seen[u][0]] for u in model.choices}
    changes = {x for (u, v), x in model.flags.items() if seen[u][0] != seen[v][0]}
    truth = selected | changes
    evaluate(model.clauses[:-1], truth, set(model.edges.values()) | set(model.flags.values()))
    for row in model.clauses[:-1]:
        require(any((abs(v) in truth) == (v > 0) for v in row), "clause failed")
    score = 0
    for p, ring in model.circles.items():
        count = sum(seen[u][0] != seen[v][0] for u, v in zip(ring, ring[1:]+ring[:1]))
        score += count if p is None else max(0, count-2)
    require(score == sum(x in truth for x in model.charges), "count differs")
    require(BOUND < score <= budget, "inconsistent Euler score")
    require(-model.clauses[-1][0] in truth, "should violate the small upper bound")
    print(filename, "has score", score, "within budget", budget)


def counters():
    for size in range(1, 9):
        for cap in range(1, size+1):
            obj = Junctions.__new__(Junctions)
            obj.n, obj.clauses = size, []
            inputs = list(range(1, size+1))
            outputs = obj.count(inputs, cap)
            for word in product((0, 1), repeat=size):
                truth = {u for u, x in zip(inputs, word) if x}
                evaluate(obj.clauses, truth, inputs)
                require([x in truth for x in outputs] == [sum(word) > j for j in range(cap)],
                        "counter failed")


def negative(model):
    first = (DATA / "junctions.rup").read_text().splitlines()[0]
    for trace in ([], ["0"], [first], [first, "0"], ["0 0"], [str(model.n+1)+" 0"]):
        try:
            rup.check(model.n, model.clauses, trace)
        except ValueError:
            continue
        raise AssertionError("bad proof accepted")


if __name__ == "__main__":
    counters()
    model = Junctions(points())
    negative(model)
    for filename in ("168.json", "182.json"):
        positive(model, filename)
    print("PASS. Counters, invalid proof tests and both example drawings.")
