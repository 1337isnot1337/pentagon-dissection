#!/usr/bin/env python3
"""Small contact examples, including a vertex in the middle of an edge."""
import unittest

from connected import contacts, longest_route
from verify import analyze, point

def p(x, y):
    return point([x, 0, y, 0, 1])


class ContactTests(unittest.TestCase):
    def test_gap(self):
        a = [p(0, 0), p(2, 0), p(1, 1)]
        b = [p(1, -1), p(0, -2), p(2, -2)]
        graph = contacts([a, b])
        with self.assertRaisesRegex(ValueError, "disconnected"):
            longest_route(graph)

    def test_mid_edge_and_shared_interval(self):
        a = [p(0, 0), p(4, 0), p(1, 1)]
        b = [p(1, 0), p(0, -1), p(2, -1)]
        c = [p(3, 0), p(2, -1), p(4, 0)]
        graph = contacts([a, b, c])
        self.assertEqual(graph[0][1], p(1, 0))
        self.assertEqual(graph[1][0], p(1, 0))
        self.assertEqual(graph[0][2], point([7, 0, 0, 0, 2]))
        self.assertEqual(graph[1][2], p(2, -1))

    def test_route(self):
        cells = [[p(i, 0), p(i+1, 0), p(i, 1)] for i in range(5)]
        graph = contacts(cells)
        self.assertEqual(longest_route(graph), [0, 1, 2, 3, 4])
        with self.assertRaises(ValueError):
            analyze(cells, p(0, 0), 2)


if __name__ == "__main__":
    unittest.main()
