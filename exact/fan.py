"""Verify the full angular sector of 72-degree centers at m = 12 - 4 phi."""
import argparse
from collections import Counter
import json
from pathlib import Path

import fan_speed
import interval
import interval_counts as sweep


def specialize(flags, x):
    """Combine the template's signed boundary jumps at a shared endpoint."""
    jumps = Counter()
    for (point, angle), weight in flags.items():
        q = tuple(sweep.evalpoint(t, x) for t in point)
        jumps[q, angle] += weight
    return {k: v for k, v in jumps.items() if v}


def check(path, counts=True):
    fan = json.loads(Path(path).read_text())
    K, parts = fan['knots'], fan['parts']
    require = interval.require
    require(fan['m'] == [12, -4] and fan['denominator'] == 2, 'normalization')
    require(len(parts) > 0 and len(parts) + 1 == len(K), 'subinterval count')
    require(K[0] == [-1, 1, 1] and K[-1] == [4, -2, 1], 'sector endpoints')
    require(len(fan['counts']) == 2*len(parts)+1, 'count table size')
    previous = None
    for j, ids in enumerate(parts):
        a, b = K[j:j+2]
        require(all(type(i) is int and 0 <= i < len(fan['cells']) for i in ids),
                'cell index')
        data = dict(m=fan['m'], denominator=fan['denominator'], interval=[a, b],
                    vertices=fan['vertices'], cells=[fan['cells'][i] for i in ids])
        flags = interval.verify_data(data)
        if j:
            require(previous == specialize(flags, a), 'template mismatch at knot '+str(j))
        previous = specialize(flags, b)
        if counts:
            table = sweep.events(data)
            sweep.fixed_order(a, b, table)
            fan_speed.verify(flags, data)
            for k, x in enumerate((a, sweep.midpoint(a, b), b)):
                cuts, lines, _, regions = sweep.count(table, x)
                require(fan['counts'][2*j+k] == [cuts, lines, regions], 'wrong count')
    print('PASS.', len(parts), 'closed intervals and', len(parts)-1, 'matching joins.')
    if counts:
        cuts = [r[0] for r in fan['counts']]
        print('PASS. All cut, line and region counts. Cut range', min(cuts), 'to', max(cuts))
        print("PASS. Normalized area rates below 2.979 for the template and 5.776 for the coloring.")


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('file', nargs='?', type=Path, default=Path(__file__).with_name('Fan.json'))
    parser.add_argument('--geometry-only', action='store_true', help='skip seam counts')
    args = parser.parse_args()
    check(args.file, counts=not args.geometry_only)
