"""Replay every line record for seven and eight interior cuts."""
from collections import Counter
import gzip
from pathlib import Path
import sys

from offset_check import test

ROOT = Path(__file__).resolve().parent


def require(ok, message):
    if not ok:
        raise ValueError(message)


def read(path):
    opener = gzip.open if path.suffix == '.gz' else open
    with opener(path, 'rt', encoding='ascii') as src:
        return Counter(tuple(map(int, row.split())) for row in src)


def replay(budget, regenerated=None):
    records = read(ROOT / {7: 'seven.gz', 8: 'eight.gz'}[budget])
    if regenerated is not None:
        require(records == read(Path(regenerated)), 'regenerated line records differ')
    count = sum(records.values())
    require(count == {7: 1974, 8: 5200}[budget], 'incomplete records')
    blocked = Counter()
    for row, n in records.items():
        reason = test(list(row))
        if reason == 'zero apothem':
            continue
        require(reason == 'survives', 'unexpected offset result')
        m, family, h, b, c, ns, nt = row[:7]
        # I and H are a mirror pair. The indirect map from B to C
        # has phase exp(2 pi i (b+c)/(10m)), which must equal -1 here.
        require(family == 3 and h == 0 and (b+c) % (10*m) == 5*m,
                'an arrangement survived')
        # An entire side with only one possible preimage forces that
        # source interval to have full side length in the common tile.
        directions, slots = row[7:7+nt], row[7+nt:]
        alone = {}
        for j in range(5):
            side = max(i for i, k in enumerate(directions) if k == j*m)
            if slots.count(side) == 1:
                placement, source = divmod(slots.index(side), ns)
                alone.setdefault(source, set()).add(placement)
        require(any(len(placements) >= 3 for placements in alone.values()),
                'expected a full side in three placements')
        blocked[row[:7]] += n
    expected = {(1, 3, 0, 1, 4, 6, 13): 4, (1, 3, 0, 2, 3, 6, 13): 4}
    require(blocked == (expected if budget == 8 else {}), 'unexpected phase counts')
    pairs = sum(blocked.values())
    print(f'{budget} cuts, {count} records, {count-pairs} zero apothem, '
          f'{pairs} perpendicular, 0 left')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O so that all arithmetic assertions are checked.')
    if len(sys.argv) not in (1, 3):
        raise SystemExit('usage: larger.py [REGENERATED_SEVEN REGENERATED_EIGHT]')
    for budget in (7, 8):
        replay(budget, sys.argv[budget-6] if len(sys.argv) == 3 else None)
