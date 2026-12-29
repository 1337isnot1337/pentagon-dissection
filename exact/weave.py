"""Test polygon interiors by their boundary contacts and their junctions."""
from collections import Counter, defaultdict
from functools import cache, cmp_to_key
from itertools import combinations, groupby, product
import gzip
import sys

from contacts import EDGES, compare, contact, image, violations
from euler import DATA, Matching, points
from pinches import color, probes
from rays import cross, sign, sub
from verify import require
import hints

LETTERS = "aAbBcCdD"


def patterns(k):
    """The first three sign types must occur, the fourth can be absent."""
    return ["".join(map(str, p)) for p in product(range(k+1), repeat=4)
            if sum(p) == k and all(p[:3])]


@cache
def excluded(p, f):
    """Half-planes disjoint from the open region and containing an interior base."""
    q = image((p, 0, 0), f)[0]
    return tuple(i for i, (a, e, _) in enumerate(EDGES)
                 if sign(cross(e, sub(q, a))) <= 0)


def order_at(u):
    return u[1], 1-u[2]


def sort_ring(sites, base):
    # On the sphere the exterior point sees the boundary in clockwise order.
    if base is None:
        return sorted(sites, key=cmp_to_key(compare), reverse=True)
    return sorted(sites, key=order_at)


class Regions(Matching):
    def __init__(self, pattern, bases=None):
        if bases is None:
            bases = points()
        super().__init__(probes(bases))
        self.k = tuple(map(int, pattern))
        require(len(self.k) == 4 and all(v >= 0 for v in self.k), "bad multiplicities")
        self.names = [(f, i) for f in LETTERS for i in range(self.k[LETTERS.index(f)//2])]
        self.at = defaultdict(dict)
        self.pair = {}
        self.indices()
        self.tally()
        self.spans()
        self.clauses = list(dict.fromkeys(self.clauses))

    def indices(self):
        # Pick one index for both ends of every selected pair.
        slots = {}
        degree = Counter()
        for (u, f), x in self.edges.items():
            v = image(u, f)
            n = self.k[LETTERS.index(f)//2]
            ids = (x,) if n == 1 else tuple(self.new() for i in range(n))
            if n != 1:
                self.add(-x, *ids)
                for y in ids:
                    self.add(-y, x)
                for y, z in combinations(ids, 2):
                    self.add(-y, -z)
            slots[x] = (f, u, v, ids)
            for i, y in enumerate(ids):
                self.pair[y] = (u, v, f, i)
                self.at[u][f, i] = y
                self.at[v][f.upper(), i] = y
            degree[u] += n
            degree[v] += n

        self.contacts = sorted((u for u in self.at if contact(u) is not None),
                               key=cmp_to_key(compare))
        require(all(compare(u, v) < 0 for u, v in zip(self.contacts, self.contacts[1:])),
                "coincident boundary probes")

        # Give the components of one sign type their indices in order of first use.
        pos = {u: i for i, u in enumerate(self.contacts)}
        last = len(pos)
        uses = defaultdict(list)
        for x, (f, u, v, ids) in slots.items():
            if len(ids) > 1:
                b = min(pos.get(u, last), pos.get(v, last))
                uses[f].append((b == last, min(degree[u], degree[v]), b, x))
        self.first_use = []
        for entries in uses.values():
            prefix = {}
            for *_, x in sorted(entries):
                self.first_use.append(x)
                ids = slots[x][-1]
                for i, y in enumerate(ids[1:]):
                    self.add(-y, *([prefix[i]] if i in prefix else []))
                for i, y in enumerate(ids[:-1]):
                    prefix[i] = self.either(prefix.get(i), y)

    def either(self, a, b):
        if not a:
            return b
        q = self.new()
        self.add(-q, a, b)
        self.add(-a, q)
        self.add(-b, q)
        return q

    def tally(self):
        charges = []
        for base, sites in self.circles.items():
            ring = sort_ring(sites, base)
            if len(ring) < 2:
                continue
            changes = []
            for u, v in zip(ring, ring[1:]+ring[:1]):
                x, y = self.at[u], self.at[v]
                jump = self.new()
                changes.append(jump)
                for a, b in ((x, y), (y, x)):
                    for l, w in a.items():
                        self.add(-w, jump, *([b[l]] if l in b else []))
                for l, w in x.items():
                    if l in y:
                        self.add(-w, -y[l], -jump)
                # Different interior components of the same color need two changes.
                extra = [(r, s) for l, r in x.items() for h, s in y.items()
                         if l != h and color(l[0]) == color(h[0])]
                if extra:
                    bump = self.new()
                    for r, s in extra:
                        self.add(-r, -s, bump)
                    self.add(-bump, jump)
                    changes.append(bump)
                for a, b in ((self.choices[u], self.choices[v]),
                             (self.choices[v], self.choices[u])):
                    for f, w in a.items():
                        self.add(-w, jump, *([b[f]] if f in b else []))
            charges.extend(changes if base is None else self.count(changes, len(changes))[2:])
        self.charges = charges
        cap = 4*sum(self.k)-2
        self.add(-self.count(charges, cap+1)[cap])

    def scan(self, seq, name):
        seen = {}
        q = None
        for u in seq:
            seen[u] = q
            if name in self.at[u]:
                q = self.either(q, self.at[u][name])
        return seen

    def same(self, u, v, given=None):
        """A missing bit means false."""
        if u == v:
            return
        gate = () if given is None else (-given,)
        if not u or not v:
            self.add(*gate, -(u or v))
        else:
            self.add(*gate, u, -v)
            self.add(*gate, v, -u)

    def spans(self):
        # One flag for the presence of a named region at an interior point.
        fans = defaultdict(lambda: defaultdict(set))
        for u, row in self.at.items():
            if contact(u) is None:
                for name, x in row.items():
                    fans[u[0]][name].add(x)
        at_base = {}
        for p, fan in fans.items():
            row = at_base[p] = {}
            for name, bits in fan.items():
                if len(bits) == 1:
                    row[name] = next(iter(bits))
                else:
                    flag = row[name] = self.new()
                    for x in sorted(bits):
                        self.add(-x, flag)

        # For each region C, join its first and last observed boundary contacts.
        # Every other region stays on one side of that arc.
        sides = {}
        for C in self.names:
            if sum(C in self.at[u] for u in self.contacts) < 2:
                continue
            left = self.scan(self.contacts, C)
            right = self.scan(reversed(self.contacts), C)
            caps = [self.new() for _ in EDGES]
            side = {D: self.new() for D in self.names if D != C}
            for D, y in side.items():
                if (D, C) in sides:
                    self.add(-y, -sides[D, C])
                sides[C, D] = y
            both = {}
            for u in self.contacts:
                a, b = left[u], right[u]
                if not (a and b):
                    q = None
                elif (a, b) in both:
                    q = both[a, b]
                else:
                    q = both[a, b] = self.new()
                    self.add(-q, a)
                    self.add(-q, b)
                    self.add(-a, -b, q)
                bad = violations(image(u, C[0]))
                for i, z in enumerate(caps):
                    if bad >> i & 1:
                        self.same(q, z)
                for D, x in self.at[u].items():
                    if C != D:
                        self.same(q, side[D], x)
            for p, row in at_base.items():
                bad = excluded(p, C[0])
                if bad:
                    q = caps[bad[0]]
                    for i in bad[1:]:
                        self.same(q, caps[i])
                elif len(row) - int(C in row) < 2:
                    continue
                else:
                    q = self.new()
                for D, x in row.items():
                    if C != D:
                        self.same(q, side[D], x)

    def words(self, chosen):
        # Include the mates. They can be observed even outside the original list.
        by_base = defaultdict(dict)
        for x in chosen:
            u, v, f, i = self.pair[x]
            for w, name in ((u, (f, i)), (v, (f.upper(), i))):
                base = w[0] if contact(w) is None else None
                require(w not in by_base[base], "two mates for one sample")
                by_base[base][w] = (name, x)
        result = {}
        for base, row in by_base.items():
            sites = sort_ring(row, base)
            seq = [(l, row[next(it)][1]) for l, it in groupby(sites, key=lambda u: row[u][0])]
            if len(seq) > 1 and seq[0][0] == seq[-1][0]:
                seq.pop()
            if len(seq) > 1:
                result[base] = seq
        return result


def triples(words):
    """Three disjoint paths cannot have the same cyclic order at both ends."""
    seen = {}
    for p, row in words.items():
        for a, b, c in combinations(row, 3):
            names = (a[0], b[0], c[0])
            if len(set(names)) < 3:
                continue
            key = min(names, names[1:]+names[:1], names[2:]+names[:2])
            ids = {a[1], b[1], c[1]}
            if key not in seen:
                seen[key] = p, ids
            elif seen[key][0] != p:
                yield ids | seen[key][1]


def crossings(words):
    """Two disjoint paths cannot connect alternating points on a circle."""
    for p, row in words.items():
        if len(row) < 4:
            continue
        ways = defaultdict(dict)
        for q, fan in words.items():
            if p == q:
                continue
            for a, b in combinations(fan, 2):
                if a[0] != b[0]:
                    ways[a[0], b[0]][q] = ways[b[0], a[0]][q] = {a[1], b[1]}
        for a, b, c, d in combinations(row, 4):
            if {a[0], c[0]} & {b[0], d[0]}:
                continue
            ac = ways.get((a[0], c[0]), {}) if a[0] != c[0] else {0: set()}
            bd = ways.get((b[0], d[0]), {}) if b[0] != d[0] else {1: set()}
            for i, first in list(ac.items())[:2]:
                for j, second in list(bd.items())[:2]:
                    if i != j:
                        yield {a[1], b[1], c[1], d[1]} | first | second


def obstruction(rows):
    for kind in (triples, crossings):
        yield from kind(rows)


def extra_clauses(model, records):
    for row in records:
        xs = tuple(map(int, row.split()))
        require(0 < len(xs) <= 8 and all(x in model.pair for x in xs), "unknown pair")
        require(any(obstruction(model.words(xs))), "no planar obstruction")
        model.add(*(-x for x in xs))


ROOT = DATA / "regions"


def witnesses():
    by_pattern = defaultdict(list)
    for line in (ROOT / "planar.txt").read_text().splitlines():
        pat, row = line.split(" ", 1)
        require(pat in patterns(7), "unknown case")
        by_pattern[pat].append(row)
    return by_pattern


def instance(pattern):
    require(pattern in patterns(7), "invalid case")
    model = Regions(pattern)
    rows = witnesses()[pattern]
    extra_clauses(model, rows)
    return model, len(rows)


def replay(pat):
    model, planar = instance(pat)
    with gzip.open(ROOT / f"case-{pat}.lrat.gz", "rt", encoding="ascii") as src:
        n = hints.check(model.n, model.clauses, src)
    print(f"{pat}  {model.n:6} variables  {len(model.clauses):6} clauses  "
          f"{planar:2} planar tests  {n:5} steps  PASS", flush=True)
    return n, planar


def main():
    if len(sys.argv) == 3 and sys.argv[1] == "--cnf":
        model, _ = instance(sys.argv[2])
        print("p cnf", model.n, len(model.clauses))
        for row in model.clauses:
            print(*row, 0)
        return
    if len(sys.argv) == 2:
        replay(sys.argv[1])
        return
    require(len(sys.argv) == 1, "usage: weave.py [PATTERN | --cnf PATTERN]")
    cases = patterns(7)
    require(len(cases) == 35, "incomplete pattern list")
    total = planar = 0
    for pat in cases:
        n, k = replay(pat)
        total += n
        planar += k
    print(f"All {len(cases)} cases passed, {planar} planar tests and {total} proof steps.")
    print("Each color needs at least eight interior components for these motions.")


if __name__ == "__main__":
    main()
