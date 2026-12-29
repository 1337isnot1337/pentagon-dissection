"""Exact, exhaustive check of nonalternating boundary contacts in a half-pentagon."""
from functools import cache, cmp_to_key
from itertools import product
from pathlib import Path
import json

from rays import D, L, P, R, S, U, cross, inverse, sign, sub
from verify import require

# f maps a component to its partner. Capital letters are inverse maps.
# The pair of components a0,A0 is distinct from a1,A1, and so on.
MAPS = {"a": (R,), "b": (S, R), "c": (R, S), "d": (S, R, S)}
H = (*P[:3], L)
EDGES = [(a, sub(b, a), d) for a, b, d in zip(H, H[1:]+H[:1], (7, 11, 15, 0))]


@cache
def image(site, name):
    """Apply f to both coefficients of the perturbation as well as its base."""
    p, k, s = site
    steps = MAPS[name.lower()]
    if name.isupper():
        steps = tuple(inverse if f is R else S for f in reversed(steps))
    for f in steps:
        p, k = f((p, k))
        if f is S:
            s = 1-s
    return p, k, s


@cache
def violations(site):
    """Bits for sides of the open half-pentagon violated strictly."""
    p, k, s = site
    bits = 0
    for i, (a, edge, _) in enumerate(EDGES):
        value = (sign(cross(edge, sub(p, a))) or sign(cross(edge, U[k])) or
                 (-1)**s * sign(cross(edge, U[(k+5) % 20])))
        require(value != 0, "degenerate test")
        if value < 0:
            bits |= 1 << i
    return bits


@cache
def contact(site):
    """Sort key on the boundary after cutting out small disks at the bases."""
    p, k, s = site
    for i, (a, edge, d) in enumerate(EDGES):
        if p == H[(i+1) % 4]:  # Put a vertex on its outgoing side only.
            continue
        if sign(cross(edge, sub(p, a))) == 0:
            along = cross(p, U[(d+5) % 20])
            angle = (k-d) % 20
            require(angle <= 10, "ray points away from the half-pentagon")
            # At a fixed base we travel clockwise around the removed disk.
            return i, along, -angle, s
    return None


def compare(u, v):
    i, x, *a = contact(u)
    j, y, *b = contact(v)
    return i-j or sign(sub(x, y)) or (a > b)-(a < b)


def alternate(x, y):
    """Do these two disjoint bitsets contain four alternating positions?"""
    if not x or not y:
        return False
    require(x & y == 0, "a common boundary position")
    if (x & -x) > (y & -y):
        x, y = y, x
    # Start with the first X and the first Y. Find the next X, then a Y.
    rest = x & -(y & -y)
    return bool(rest and y > (rest & -rest))


class Arrangement:
    def __init__(self, sites, multiplicity):
        self.choices = {}
        self.multiplicity = dict(zip(MAPS, multiplicity))
        names = [tag for c, n in self.multiplicity.items() if n for tag in (c, c.upper())]
        probes = set(sites)
        for p in sites:
            require(not violations(p), "site outside the half-pentagon")
            choices = []
            for name in names:
                q = image(p, name)
                if not violations(q):
                    require(q != p and image(q, name.swapcase()) == p, "bad pairing")
                    probes.add(q)
                    choices.append((name, q))
            self.choices[p] = choices
        self.order = sorted((p for p in probes if contact(p) is not None),
                            key=cmp_to_key(compare))
        for a, b in zip(self.order, self.order[1:]):
            require(compare(a, b) < 0, "indistinguishable contacts")
        self.real = {p: 1 << i for i, p in enumerate(self.order)}
        self.view = {}
        for name in names:
            # Each of the four open half-planes is disjoint from a component
            # with this name. A different component can extend through any
            # such half-plane it meets, while staying clear of the first.
            fail = {p: violations(image(p, name)) for p in probes}
            caps = [sum(self.real[p] for p in self.order if fail[p] & (1 << j))
                    for j in range(4)]
            for p in probes:
                positions = self.real.get(p, 0)
                for j, cap in enumerate(caps):
                    if fail[p] & (1 << j):
                        positions |= cap
                self.view[p, name] = positions
        self.nodes = 0

    def legal(self, occupied):
        for label in set(occupied.values()):
            first = sum(self.real.get(u, 0) for u, tag in occupied.items() if tag == label)
            if first.bit_count() < 2:
                continue
            second = {}
            for u, tag in occupied.items():
                if tag != label:
                    second[tag] = second.get(tag, 0) | self.view[u, label[0]]
            if any(alternate(first, bits) for bits in second.values()):
                return False
        return True

    def search(self, occupied):
        """Enumerate all pairings. Return one surviving assignment if there is one."""
        self.nodes += 1
        remaining = [p for p in self.choices if p not in occupied]
        if not remaining:
            return occupied.copy()
        p = min(remaining, key=lambda u: sum(v not in occupied for _, v in self.choices[u]))
        for name, q in self.choices[p]:
            if q in occupied:
                continue
            for i in range(self.multiplicity[name.lower()]):
                occupied[p] = (name, i)
                occupied[q] = (name.swapcase(), i)
                if self.legal(occupied):
                    result = self.search(occupied)
                    if result is not None:
                        return result
                del occupied[p], occupied[q]
        return None


def read_probes(data):
    require(D % 4 == 0, "cannot represent quarters")
    probes = []
    for a, b, c, d, k, s in data:
        require(k in range(20) and s in (0, 1), "bad probe")
        probes.append(((a*(D//4), b*(D//4), c*(D//4), d*(D//4)), k, s))
    return probes


def six_sites(case):
    """Verify the data used in the short proof, numbering positions from 1."""
    positions = dict(enumerate(case.order, 1))
    allowed = {i: "".join(f for f, _ in case.choices[p])
               for i, p in positions.items() if p in case.choices}
    require(allowed == {1: "B", 3: "aBC", 5: "Bc", 6: "Bc", 7: "c", 9: "c"},
            "wrong six-site options")
    for i, role, j in [(1, "B", 8), (3, "C", 8), (7, "c", 4), (9, "c", 2)]:
        require(image(positions[i], role) == positions[j], "wrong contact pair")
    require(image(positions[3], "a") == image(positions[5], "c"), "no collision")
    for role, against, slot in [("B", "c", 1), ("c", "B", 7)]:
        q = image(positions[6], role)
        require(violations(image(q, against)) & violations(image(positions[slot], against)),
                "missing common exterior half-plane")


def main():
    data = json.loads((Path(__file__).resolve().parent / "Proofs" / "contacts.json").read_text())
    required = {v for v in product(range(5), repeat=4) if all(v[:3]) and sum(v) == 4}
    cases = {tuple(map(int, k)): v for k, v in data.items()}
    require(cases.keys() == required, "missing multiplicity")
    for pattern, rows in sorted(cases.items()):
        instance = Arrangement(read_probes(rows), pattern)
        if pattern == (2, 1, 1, 0):
            six_sites(instance)
        require(instance.search({}) is None, f"surviving assignment for {pattern}")
        print(pattern, len(rows), "sites,", len(instance.order), "boundary positions,",
              instance.nodes, "partial assignments. Impossible.")
    print("Together with the three mandatory signs, this forces at least five interior components.")


if __name__ == "__main__":
    main()
