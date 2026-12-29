"""Run the side census through 14, excluding both exceptional mirror switches."""
from collections import Counter
from support144 import D, V, H, candidates


# Each row gives (a, t, x_*), followed by the side graph vertices at x_*.
# The first three entries use tuples for 2 times the value.
ROWS = [
    ((-8,8), (4,0), (-6,4), {(D,0,-4),(V,-7,1),(H,-2,-2)}),
    ((0,4), (2,2), (-1,1), {(D,-2,-4),(V,-4,-2),(H,-2,-3)}),
]


def verify():
    counts = Counter()
    for size, graph in candidates(14):
        counts[size] += 1
        for a, _, _, switches in ROWS:
            if graph & switches:
                raise ValueError(('unresolved center', a, graph))
    if counts != {11:1, 12:5, 13:10, 14:12}:
        raise ValueError(('unexpected census', counts))
    print('PASS. No mirror switch on any list.', dict(counts))


if __name__ == '__main__':
    verify()
