"""Exercise both crossing rules and the full encoding on valid drawings.

The positive tests use the known components from the exact coordinates.
They do not call a SAT solver.
"""
from collections import defaultdict
from itertools import permutations
from pathlib import Path
import json

from contacts import image
from euler import points
from pinches import probes
from test_contacts import actual
from verify import require
from weave import Regions, crossings, obstruction, patterns, triples, witnesses


def toy():
    def ring(s, offset):
        return [(c, i+offset) for i, c in enumerate(s)]

    for s in permutations("abc"):
        found = list(triples({None: ring("abc", 1), (1,): ring(s, 4)}))
        require(bool(found) == ("".join(s) in "abcab"), "triple orientation")
    cases = [
        ("abab", "", "", True), ("abac", "bc", "", True),
        ("abcd", "ac", "bd", True), ("abcd", "acbd", "", False),
        ("abcd", "ad", "bc", False), ("abcb", "ab", "cb", False),
    ]
    for s, t, u, expected in cases:
        words = {None: ring(s, 1), (1,): ring(t, 5), (2,): ring(u, 9)}
        require(bool(list(crossings(words))) == expected, "chord test")
    require(len(patterns(7)) == 35 and sum(map(len, witnesses().values())) == 81,
            "coverage")
    print("PASS cyclic order, crossings and case counts.")


def complete(model, truth):
    """Forward-chain the one-positive-literal rules after fixing the inputs."""
    inputs = set(model.edges.values()) | set(model.pair)
    rules = []
    for row in model.clauses:
        pos = [x for x in row if x > 0 and x not in inputs]
        if len(pos) == 1 and not any(x in truth for x in row):
            premises = tuple(-x for x in row if x < 0)
            if all(x not in inputs or x in truth for x in premises):
                rules.append((pos[0], premises))
    while True:
        old = len(truth)
        for y, xs in rules:
            if y not in truth and all(x in truth for x in xs):
                truth.add(y)
        if len(truth) == old:
            break
    for row in model.clauses:
        require(any((abs(x) in truth) == (x > 0) for x in row), f"failed clause {row}")


def positive(filename):
    sites = list(probes(points()))
    seen = actual(filename, sites)
    ids = defaultdict(set)
    for f, i in seen.values():
        ids[f.lower()].add(i)
    counts = [len(ids[f]) for f in "abcd"]
    k = json.loads(Path(__file__).with_name(filename).read_text())["metrics"]["regions_per_color"]
    require(sum(counts) <= k, "too many observed components")
    # Allow every component, including any missed by the probes.
    counts[0] += k-sum(counts)
    model = Regions(counts)
    used = {model.choices[u][seen[u][0]] for u in sites}
    order = {v: i for i, v in enumerate(model.first_use)}
    numbers = defaultdict(dict)
    selected = set()
    for (u, f), x in sorted(model.edges.items(), key=lambda v: order.get(v[1], -1)):
        if x in used:
            letter, i = seen[u]
            require(letter == f and seen[image(u, f)] == (f.upper(), i), "wrong partner")
            j = numbers[f].setdefault(i, len(numbers[f]))
            selected.add(model.at[u][f, j])
    require(len(selected) == len(used), "bad indices")
    require(not any(obstruction(model.words(selected))), "impossible contact order")
    truth = used | selected
    complete(model, truth)
    score = sum(v in truth for v in model.charges)
    require(score <= 4*k-2, "bad score")
    print(f"PASS {filename}, {len(model.clauses)} clauses, score {score} of {4*k-2}.")


if __name__ == "__main__":
    toy()
    for file in ("182.json", "168.json"):
        positive(file)
