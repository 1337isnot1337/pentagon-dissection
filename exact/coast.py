"""Sector samples in a 144-degree pentagon. Exact arithmetic in Z[phi]."""
from functools import cmp_to_key

# (u, v) denotes u + v*phi.
O, ONE, PHI, TAU = (0, 0), (1, 0), (0, 1), (-1, 1)
SIGMA = 3, -1


def add(a, b):
    return a[0]+b[0], a[1]+b[1]


def sub(a, b):
    return a[0]-b[0], a[1]-b[1]


def times(n, a):
    return n*a[0], n*a[1]


def mul(a, b):
    x, y = a
    r, s = b
    return x*r+y*s, x*s+y*r+y*s


def sign(pair):
    a, b = pair
    t = 2*a+b
    if b == 0:
        return (a > 0)-(a < 0)
    if b > 0:
        return 1 if t >= 0 or t*t < 5*b*b else -1
    return -1 if t <= 0 or t*t < 5*b*b else 1


def ordered(pairs):
    return sorted(pairs, key=cmp_to_key(lambda a, b: sign(sub(a, b))))


# A point (A, B) represents (A+B*z)/4 with z=exp(2*pi*i/5).
ORIGIN = O, O
CENTER = O, (-2, 2)
IS = (-4, 2), (-4, 4)
VERTEX = (4, 0), O
MID = (0, -2), O


def spin(p, n):
    a, b = p
    for _ in range(n % 5):
        a, b = times(-1, b), add(a, mul(TAU, b))
    return a, b


def mirror(p):
    a, b = p
    return add(a, mul(TAU, b)), times(-1, b)


def sites(depth):
    """A site (p, q) represents p + a*q, where a is the pentagon's scale."""
    points = {(ORIGIN, spin(w, j)) for j in range(5) for w in (VERTEX, MID)}
    points.update((w, ORIGIN) for w in (ORIGIN, VERTEX, MID, CENTER))
    edge = points.copy()
    for _ in range(depth):
        new = set()
        for p, q in edge:
            f = spin((sub(p[0], IS[0]), sub(p[1], IS[1])), 2)
            v, w = spin(p, -2)
            b = add(v, IS[0]), add(w, IS[1])
            for r, t in ((f, spin(q, 2)), (b, spin(q, -2))):
                new.update(((r, t), (mirror(r), mirror(t))))
        edge = new-points
        points.update(edge)
    return sorted((p, q) for p, q in points if (p, q) <= (mirror(p), mirror(q)))


# A side line stores b. An axial line stores 2*k to allow half-integer labels.
def turn_line(line):
    side, j, x, y = line
    return side, (j+2) % 5, x, y


def mirror_line(line):
    side, j, x, y = line
    if side:
        u, v = add((O, (0, -1), (-1, 0), ONE, PHI)[j], (x, y))
    else:
        u, v = sub((O, (2, 0), (2, 2), (2, 2), (2, 0))[j], (x, y))
    return side, -j % 5, u, v


def coordinates(site):
    """Constant and linear terms before subtracting the line labels."""
    p, q = site
    centered = sub(p[0], CENTER[0]), sub(p[1], CENTER[1])
    axis, sides = [], []
    for j in range(5):
        u, v = spin(centered, -j)
        r, t = spin(q, -j)
        axis.append((add(mul(PHI, v), (2, 0)), mul(PHI, t)))
        sides.append((add(add(times(2, u), mul(TAU, v)), (4, -2)),
                      add(add(times(2, r), mul(TAU, t)), (0, 4))))
    return axis+sides


def offsets(lines):
    return [(5*side+j, times(2 if side else -1, mul(SIGMA, (x, y))))
            for side, j, x, y in lines]


def formulas(site, shifts):
    vals = coordinates(site)
    return [(add(vals[i][0], d), vals[i][1]) for i, d in shifts]


def epsilon(line, k):
    """Sign of the normal on angle (k+1/2)*18 degrees."""
    side, j, _, _ = line
    t = (k-4*j) % 20
    return not (5 <= t < 15) if side else t < 10


def states(f, low, high):
    x, y = f
    lo = sign(add(x, mul(y, low)))
    hi = sign(add(x, mul(y, high)))
    return lo if lo == hi else None


class Samples:
    """Make equations valid simultaneously for every scale in [low, high]."""
    def __init__(self, lines, sources, depth=3):
        self.lines = lines
        index = {line: j for j, line in enumerate(lines)}
        self.maps = [[] for _ in range(4)]
        for src in sources:
            r = turn_line(src)
            for j, line in enumerate((src, mirror_line(src), r, mirror_line(r))):
                self.maps[j].append((index[line], (not src[0]) and j % 2 == 1))
        shifts = offsets(lines)
        self.table = [formulas(p, shifts) for p in sites(depth)]
        # One field for each source line. Reserve a low bit for the sector.
        self.width = (2*len(lines)*len(self.table)+1).bit_length()+1
        self.field = (1 << self.width)-1
        self.dir = [[epsilon(line, k) for line in lines] for k in range(20)]

    def expand(self, mask):
        return sum(self.field << (self.width*i) for i in range(mask.bit_length())
                   if (mask >> i) & 1)

    def system(self, low, high):
        if sign(sub(high, low)) < 0:
            raise ValueError('reversed scale interval')
        tags = {}
        equations, zeros = set(), set()
        for table in self.table:
            signs = [states(f, low, high) for f in table]
            # Exterior lines are first and their normals point into the pentagon.
            outside = -1 in signs[:5]
            if not outside and None in signs[:5]:
                continue
            words = []
            for mapping in self.maps:
                value, marks = 0, []
                for j, (i, reverse) in enumerate(mapping):
                    bit = self.width*j
                    s = signs[i]
                    if s is None:
                        # A variable sign is identified only by its exact formula
                        # and the sign of the infinitesimal at a possible zero.
                        x, y = table[i]
                        key = (times(-1, x), times(-1, y)) if reverse else (x, y)
                        tag = tags.setdefault(key, len(tags)+1)
                        if 2*tag > self.field:
                            raise OverflowError('sign code')
                        value |= tag << (bit+1)
                    if not s:
                        marks.append((i, reverse, bit))
                    elif (s > 0) != reverse:
                        value |= 1 << bit
                words.append((value, marks))
            for eps in self.dir if not all(signs) else self.dir[:1]:
                row = tuple(v | sum(1 << b for i, rev, b in marks if eps[i] != rev)
                            for v, marks in words)
                if outside or any(s == 0 and not eps[i] for i, s in enumerate(signs[:5])):
                    zeros.update(row)
                else:
                    equations.add(tuple(sorted(row)))
        return equations, zeros
