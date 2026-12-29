"""Bound the area changing color from the verified template's boundary jumps."""
from collections import Counter, defaultdict
from functools import cmp_to_key

import interval
import interval_counts as sweep


def add(p, q):
    return p[0]+q[0], p[1]+q[1]


def mul(p, q):
    a, b = p
    c, d = q
    return a*c+b*d, a*d+b*c+b*d


def times(k, p):
    return k*p[0], k*p[1]


def absolute(p):
    return times(-1, p) if interval.sign(*p) < 0 else p


def flux(flags, data):
    """Find one-sided boundary sweeps at both ends, keeping distinct affine lines."""
    D = data['denominator']
    # R_x(p) has velocity z * (p' + 1 - z^(-1)).
    shift = (0, 0, 2*D, -D), (0, 0, D, 0)
    drift = {k: sweep.project(shift, k)[0][2:] for k in range(10)}
    lines = defaultdict(Counter)
    for (p, k), w in flags.items():
        h, t = sweep.project(p, k)
        lines[k, h][t] += w
    for x in data['interval']:
        original = turned = (0, 0)
        for (k, h), line in lines.items():
            jumps = Counter()
            for t, w in line.items():
                jumps[sweep.evalpoint(t, x)] += w
            length, last, active = (0, 0), (0, 0), 0
            for t in sorted(jumps, key=cmp_to_key(sweep.compare)):
                if active:
                    interval.require(abs(active) == 1, 'overlapping exposed edges')
                    length = add(length, add(t, times(-1, last)))
                active += jumps[t]
                last = t
            interval.require(active == 0, 'unbalanced line')
            original = add(original, mul(length, absolute(h[2:])))
            turned = add(turned, mul(length, absolute(add(h[2:], drift[k]))))
        scale = times(5*D*D*x[2], mul(data['m'], data['m']))
        yield original, add(original, turned), scale


def verify(flags, data):
    """Use after the verification of the template and the fixed-order test."""
    for original, coloring, scale in flux(flags, data):
        for value, limit in ((original, 2979), (coloring, 5776)):
            gap = add(times(limit, scale), times(-1000, value))
            interval.require(interval.sign(*gap) > 0, 'area sweep too large')
