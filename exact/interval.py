"""Verify a continuous family of four congruent parts of a regular pentagon."""
from collections import Counter
from pathlib import Path
import json
import sys


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def integers(row, n):
    require(len(row) == n and all(type(v) is int for v in row), 'integer row')
    return tuple(row)


def sign(a, b):
    """Sign of a+b*phi."""
    c = 2*a+b
    if b == 0:
        return (a > 0)-(a < 0)
    if b < 0:
        return -sign(-a, -b)
    return 1 if c >= 0 or 5*b*b > c*c else -1


def at(f, t):
    """Sign of a+b*phi+(c+d*phi)*x at x=(u+v*phi)/n."""
    a, b, c, d = f
    u, v, n = t
    return sign(a*n+c*u+d*v, b*n+c*v+d*u+d*v)


# A point is (A+B*z)/D. Each real coordinate uses the four integers above.
ZERO = (0,)*4


def add(a, b):
    return tuple(x+y for x, y in zip(a, b))


def neg(a):
    return tuple(-x for x in a)


def tau(f):
    a, b, c, d = f
    return b-a, a, d-c, c


def shift(p, q):
    return add(p[0], q[0]), add(p[1], q[1])


def minus(p):
    return neg(p[0]), neg(p[1])


def turn(p):
    # z^2 = (phi-1)*z - 1
    a, b = p
    return neg(b), add(a, tau(b))


def mirror(p):
    a, b = p
    return add(a, tau(b)), neg(b)


def direction(p, q, left, right):
    """The fixed edge angle in units of 18 degrees on the open interval."""
    a, b = shift(q, minus(p))
    for j in range(5):
        if b == ZERO or add(add(a, a), tau(b)) == ZERO:
            # The rotated vector is real or purely imaginary.
            k, f = (0, a) if b == ZERO else (5, b)
            s, t = at(f, left), at(f, right)
            require(s*t >= 0 and s+t != 0, 'vanishing or reversing edge')
            return (k-4*j+10*(s+t < 0)) % 20
        a, b = turn((a, b))
    raise ValueError('unsupported direction')


def verify(path):
    verify_data(json.loads(Path(path).read_text()))


def verify_data(data):
    """Check all four placements and return the first one's boundary jumps."""
    left, right = (integers(t, 3) for t in data['interval'])
    a, b, c = left
    d, e, f = right
    require(c > 0 and f > 0 and sign(c*d-f*a, c*e-f*b) > 0, 'interval order')
    m, n = integers(data['m'], 2)
    D = data['denominator']
    require(type(D) is int and D > 0 and sign(m, n) > 0, 'scale')
    vertices = []
    for row in data['vertices']:
        v = integers(row, 8)
        vertices.append((v[:4], v[4:]))

    # R(p) = z*p + C - z*C in a drawing scaled by m+n*phi.
    unit = (D, 0, 0, 0), ZERO
    variable = (0, 0, D, 0), ZERO
    C = minus(shift(turn(turn(turn(unit))), variable))
    offset = shift(C, minus(turn(C)))
    flags = Counter()
    template = Counter()

    def boundary(poly, outer=False):
        require(len(poly) >= 3, 'short cell')
        codes = [direction(p, q, left, right) for p, q in zip(poly, poly[1:]+poly[:1])]
        changes = [(j-i) % 20 for i, j in zip(codes[-1:]+codes[:-1], codes)]
        require(sum(changes) == 20 and 0 < min(changes) and max(changes) < 10,
                'cell is not strictly convex and counterclockwise')
        for p, before, after in zip(poly, codes[-1:]+codes[:-1], codes):
            if outer:
                images = [(p, 0, 1, -1)]
            else:
                template[p, before % 10] -= 1
                template[p, after % 10] += 1
                r = shift(turn(p), offset)
                images = [(p, 0, 1, 1), (mirror(p), 0, -1, -1),
                          (r, 4, 1, 1), (mirror(r), 4, -1, -1)]
            for point, angle, orientation, weight in images:
                flags[point, orientation*(before+angle) % 10] -= weight
                flags[point, orientation*(after+angle) % 10] += weight

    for row in data['cells']:
        require(all(type(i) is int and 0 <= i < len(vertices) for i in row), 'vertex index')
        boundary([vertices[i] for i in row])
    pentagon = [((D*m, D*n, 0, 0), ZERO)]
    for _ in range(4):
        pentagon.append(turn(pentagon[-1]))
    boundary(pentagon, outer=True)
    require(not any(flags.values()), 'uncancelled boundary')
    print('PASS.', len(data['cells']), 'convex cells,', len(vertices), 'vertices.')
    print('Scale coefficients', (m, n), 'closed interval', left, right)
    return {k: v for k, v in template.items() if v}


if __name__ == '__main__':
    for path in sys.argv[1:] or [Path(__file__).with_name('Interval.json')]:
        verify(path)
