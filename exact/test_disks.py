#!/usr/bin/env python3
"""Compare the disk identities in a second basis. Exercise rejection paths."""
import json

from disks import DATA, D, check, check_all, gap, preimages
from verify import require


# Store sum c[i] z^i with c[4] = 0, using sum z^i = 0.
def reduce5(c):
    return tuple(x-c[4] for x in c)


def rotate5(c, j):
    return tuple(c[(i-j) % 5] for i in range(5))


def sign5(a, b):
    """Sign of a + b sqrt(5) by comparing squares."""
    if a*a > 5*b*b:
        return 1 if a > 0 else -1
    return (b > 0) - (b < 0)


def distance(c, k, r):
    a, b, f, g, j = rotate5(c, k)
    return sign5(4*a-b-j-f-g+D-4*r, b+j-f-g+D)


def expand(p):
    a, b, c, d = p
    return reduce5((a+d, b+c, d, 0, b))


def apply(b, row, delta):
    """Evaluate the maps on a displacement encoded in powers of z."""
    e, j, s, *n = row
    a, x, y = b
    seed = (x, s*y, 0, 0, -s*y)
    p = rotate5(tuple(e*(u+delta[(s*i) % 5]) for i, u in enumerate(seed)), j)
    q = tuple(u+2*a*k for u, k in zip(p, n+[0]))
    hq = tuple((2*a if i == 0 else 0)-v for i, v in enumerate(q))
    return q, tuple(q[-i] for i in range(5)), rotate5(q, -2), rotate5(hq, -2)


def audit(w):
    base, r = (w['left'], w['right']), w['radius']
    for row in w['rows']:
        terms = preimages(base, row[:7])
        for t, b in enumerate(base):
            for p, (pair, _, _, _) in zip(apply(b, row[:7], [0]*5), terms):
                require(reduce5(p) == expand(pair[t]), 'wrong center')
                for k in range(5):
                    for dr in (r, -r):
                        require(distance(p, k, dr) == gap(pair[t], k, dr), 'wrong side sign')
            if 'proof' in w:
                for j in (0, 1):  # Displacements 1 and z span the plane.
                    delta = [int(i == j) for i in range(5)]
                    for p, (pair, e, n, s) in zip(apply(b, row, delta), terms):
                        v = list(expand(pair[t]))
                        v[(n+j*s) % 5] += e
                        require(reduce5(p) == reduce5(v), 'wrong linear part')


def rejected(fn, arg, why):
    try:
        fn(arg)
    except ValueError as err:
        require(why in str(err), str(err))
        return
    raise ValueError(f'accepted corrupt data ({why})')


if __name__ == '__main__':
    data = json.loads(DATA.read_text())
    for block in data:
        audit(block)
    signed = [w for w in data if 'proof' not in w]
    boolean, = [w for w in data if 'proof' in w]
    rejected(check_all, signed, 'gap between intervals')
    rejected(check, dict(boolean, proof=boolean['proof'][:-1]), 'missing empty clause')
    w = signed[0]
    rejected(check, dict(w, radius=2*D), 'disk leaves P')
    rejected(check, dict(w, rows=[w['rows'][0][:7]+[1]]), 'no negative bound')
    rejected(check, dict(w, rows=[[1, 0, 0, 0, 0, 0, 0, -1]],
                        left=[0, 0, 0], right=[1, 0, 0]), 'unpaid negative')
    print('Verified', sum(len(w['rows']) for w in data),
          'rows in the power basis and rejected five corrupt certificates.')
