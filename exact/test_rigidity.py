"""Independent checks of boundary graphs, reflections and blocked nodes."""
from collections import defaultdict
from itertools import combinations
import unittest

from rigidity import (AXIS, O, ONE, PENTAGON, OUTER, exposed, images, interval,
                      key, lift, mirror, read, rigid_template, score, sides, graphs)


def pieces(cells):
    # Compute each interval separately before joining across cell vertices.
    groups = defaultdict(list)
    for p in cells:
        for a, b in sides(p):
            line, x, y = key(a, b)
            groups[line].append((x, y))
    for line, pairs in groups.items():
        events = sorted({q for pair in pairs for q in pair})
        for x, y in zip(events, events[1:]):
            if sum(min(a,b) <= x and y <= max(a,b) for a,b in pairs) == 1:
                yield lift(line, x), lift(line, y)


def check_blocked(g, whole):
    # Try every subset of at most two vertices, including impossible
    # selections, then enforce reflection closure and the split budget.
    roots = g.side | g.axis
    worst = [0]*3
    for size in range(3):
        for combo in combinations(g.nodes, size):
            stop = set(combo)
            cost = size + len(stop & g.axis)
            if cost > 2 or not whole and stop & g.side:
                continue
            if {g.flip[i] for i in stop} != stop:
                continue
            start = [roots]
            if g.axis & stop:
                start = [roots | {i} for i in g.reach(g.axis)-g.axis]
            for seen in start:
                while True:
                    new = seen.union(*(g.neighbors[i] for i in seen-stop))
                    if new == seen:
                        break
                    seen = new
                for k in range(cost, 3):
                    worst[k] = max(worst[k], len(g.nodes-seen))
    return tuple(worst)


class TestRigidity(unittest.TestCase):
    def test_symmetry_and_multiplicity(self):
        self.assertFalse(rigid_template([PENTAGON]))
        with self.assertRaises(ValueError):
            list(exposed([PENTAGON, PENTAGON]))

    def test_figures(self):
        counts = {
            '168': [(168, (119,49,0), (0,0,1), 3), (79, (54,25,0), (0,0,2), 3)],
            '182': [(182, (105,77,0), (0,0,12), 2), (84, (53,31,0), (0,0,7), 2)],
        }
        for name, expected in counts.items():
            raw = list(pieces(read(name)))
            for whole, g in enumerate(graphs(name)):
                self.assertEqual(score(g, whole), expected[whole])
                self.assertEqual(g.blocked(whole), check_blocked(g, whole))
                bins = defaultdict(list)
                for i, p in enumerate(g.parts):
                    line, x, y = (p, O, ONE) if whole else p
                    bins[line].append((x, y, i))
                    a, b = mirror(lift(line,x)), mirror(lift(line,y))
                    reflected = interval(a, b)
                    self.assertEqual(g.parts[g.flip[i]], reflected[0] if whole else reflected)
                    self.assertEqual(i in g.axis, line == AXIS)
                    self.assertEqual(i in g.side, line in OUTER)
                adj = [set() for _ in g.parts]
                for a, b in raw:
                    quartet = set()
                    for line, x, y in images(a, b):
                        i, = [j for u,v,j in bins[line] if whole or u <= x < y <= v]
                        quartet.add(i)
                    for i in quartet:
                        adj[i].update(quartet)
                self.assertEqual(adj, g.neighbors)


if __name__ == '__main__':
    unittest.main()
