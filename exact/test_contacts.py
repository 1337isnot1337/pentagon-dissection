"""Check the order test on known valid dissections and on weakened obstructions."""
from collections import defaultdict
from itertools import groupby, product
import json
from pathlib import Path

from contacts import Arrangement, alternate, image, read_probes
from rays import S, U, cross, sign, sub
from test_rays import read_cells
from topology import Components
from verify import key, point, require, sides


def regions(table):
    """Join the cells along positive-length interfaces."""
    cells = table["convex_cells"]
    groups = Components(len(cells))
    lines = defaultdict(list)
    for i, cell in enumerate(cells):
        for a, b in sides(list(map(point, cell))):
            line, lo, hi = key(a, b)
            lo, hi = sorted((lo, hi))
            for j, u, v in lines[line]:
                if max(lo, u) < min(hi, v):
                    groups.join(i, j)
            lines[line].append((i, lo, hi))
    require(groups.count == table["metrics"]["regions_per_color"], "bad component count")
    return [groups.root(i) for i in range(len(cells))]


def actual(filename, sites):
    table = json.loads(Path(__file__).with_name(filename).read_text())
    labels = regions(table)
    cells = list(read_cells(filename))

    def locate(site):
        p, k, s = site
        for label, cell in zip(labels, cells):
            if all((sign(cross(v, sub(p, a))) or sign(cross(v, U[k])) or
                    (-1)**s * sign(cross(v, U[(k+5) % 20]))) > 0 for a, v in cell):
                return label
        return None

    case = Arrangement(sites, [len(labels)]*4)
    seen, used = {}, {}
    for p, options in case.choices.items():
        found = 0
        for name, q in options:
            t, k, s = p if name.islower() else q
            if name.lower() in "bd":
                (t, k), s = S((t, k)), 1-s
            i = locate((t, k, s))
            if i is None:
                continue
            found += 1
            require(used.setdefault(i, name.lower()) == name.lower(), "changed sign pair")
            for site, label in [(p, name), (q, name.swapcase())]:
                require(seen.setdefault(site, (label, i)) == (label, i), "conflicting partners")
                require(image(site, label) in (p, q), "bad transport")
        require(found == 1, "expected one pairing")
    require(case.legal(seen), "invalid alternation on a known solution")
    print(filename, "passed at", len(sites), "sites and their partners.")
    return seen


def main():
    for word in product((0, 1, 2), repeat=8):
        x, y = (sum(1 << i for i, v in enumerate(word) if v == j) for j in (1, 2))
        expected = len(list(groupby(v for v in word if v))) >= 4
        require(alternate(x, y) == expected, "wrong alternation test")
    data = json.loads((Path(__file__).resolve().parent / "Proofs" / "contacts.json").read_text())
    sites = set()
    for pattern, rows in data.items():
        probes = read_probes(rows)
        sites.update(probes)
        for i in range(len(probes)):
            reduced = probes[:i]+probes[i+1:]
            case = Arrangement(reduced, tuple(map(int, pattern)))
            require(case.search({}) is not None, "a test site can be dropped")
    print("All 6,561 short words passed. Dropping any single site makes its test feasible.")
    for filename in ("168.json", "182.json"):
        actual(filename, sorted(sites))


if __name__ == "__main__":
    main()
