"""Check the seven-frame exchange and the incidence data for arbitrary masks."""
from collections import Counter, defaultdict
from pathlib import Path
import json

from appearance import TINY, approx, measures
from connected import CENTER
from minimum import interval, lift, merge
from topology import Components, counts
from verify import (F, K, O, ONE, T, add, analyze, check_convex, cross, key, mirror,
                    point, read_table, require, rotate, sides, sub, verify)

ROOT = Path(__file__).resolve().parent
TWO = K(F(2))
FRAME = [point([*v,8]) for v in [(-8,8,-6,8), (-14,18,-8,12), (-2,-2,0,0), (-2,-2,-1,0)]]


def rotate_about_center(p, steps=2):
    return add(CENTER, rotate(sub(p, CENTER), steps))


def seven(p):
    """The seven maps on the reference tile, in the order used in the proof."""
    r, s = rotate_about_center, mirror

    def q(x):
        return rotate_about_center(x, -4)

    def w(x):
        return s(r(s(q(x))))

    return p, r(s(p)), s(q(s(p))), r(w(s(p))), r(r(w(p))), w(p), r(r(p))


def all_images(p):
    for a in seven(p):
        b = rotate_about_center(a)
        yield from (a, mirror(a), b, mirror(b))


def blend(a, b, t):
    return add(a, tuple(t*x for x in sub(b,a)))


def piece(x, y):
    require(O < x < ONE and O < y < ONE, 'use interior points of BC and DA')
    a,b,c,d = FRAME
    return [blend(c,b,x), c, d, blend(d,a,y)]


def oriented(row):
    a,b,c = row[:3]
    p = list(row)
    return p if cross(sub(b,a),sub(c,b)) > O else p[::-1]


def separated(a, b):
    return any(all(cross(sub(t,s),sub(q,s)) <= O for q in b) for s,t in sides(a))


def permutation():
    # A triple of noncollinear points uniquely identifies each affine map.
    basis = [(O,O), (ONE,O), (O,ONE)]
    maps = list(zip(*(all_images(p) for p in basis)))
    reflected = list(zip(*(all_images(mirror(p)) for p in basis)))
    require(len(set(maps)) == 28 and set(reflected) == set(maps), 'failed map identity')
    return [maps.index(t) for t in reflected]


def chain(cells):
    """Signed edge endpoints. Equality of these chains implies equal winding numbers."""
    events = Counter()
    for cell in cells:
        for a,b in sides(cell):
            line,x,y = key(a,b)
            events[line,x] += 1
            events[line,y] -= 1
    return {p:t for p,t in events.items() if t}


def check_windows(cells, perm):
    # Adjacency between old and new windows forces complementary masks.
    graph = Components(14)
    for i,j in enumerate(perm):
        graph.join(i//4,7+j//4)
    require(graph.count == 1, 'disconnected exchange graph')

    # Keep corner order when checking the physical sides, even for a reflection.
    frames = list(zip(*(all_images(x) for x in FRAME)))
    vertices = {v for row in frames for v in row}
    for line,x in chain(cells):
        a = lift(line,x)
        b = rotate_about_center(a)
        vertices.update((a,mirror(a),b,mirror(b)))
    edges = [(i,j,*interval(a,b)) for i,row in enumerate(frames)
             for j,(a,b) in enumerate(sides(row))]
    shared = set()
    for i,j,line,x,y in edges:
        if j not in (1,3):
            continue
        a,b = frames[i][j],frames[i][(j+1)%4]
        lo,hi = sorted((a,b))
        for v in vertices:
            if lo < v < hi:
                require(cross(sub(b,a),sub(v,a)) != O, 'vertex on open moving side')
        for k,t,l,u,v in edges:
            if i != k and l == line and x < v and u < y:
                require((x,y) == (u,v), 'partial overlap on moving side')
                shared.add((i+1,j,k+1,t))
    require(shared == {(11,1,12,1),(12,1,11,1)}, 'unexpected shared side')
    require(frames[10][1:3] == frames[11][1:3] and
            tuple(map(mirror,frames[10])) == frames[11], 'reflection at BC')
    owners = [{i%4,perm[i]%4} for i in range(28)]
    require(all(len(u) == 2 for u in owners), 'unchanged window')
    require(owners[10].isdisjoint(owners[11]), 'shared BC can disappear')

    # Twice the dot product in the (1,z) basis. Check the extreme endpoints.
    a,b,c,d = FRAME
    x,y = sub(b,c)
    for start in (b,c):
        for end in (a,d):
            u,v = sub(end,start)
            require(TWO*(x*u+y*v)+T*(x*v+y*u) > O, 'possible perpendicular chord')


def subtract(poly, mask):
    """Clip one convex polygon against the successive sides of a convex mask."""
    rest, active = [], poly
    for a,b in sides(mask):
        inner, outer = [], []
        for x,y in sides(active):
            u = cross(sub(b,a),sub(x,a))
            v = cross(sub(b,a),sub(y,a))
            if u >= O:
                inner.append(x)
            if u <= O:
                outer.append(x)
            if u < O < v or v < O < u:
                w = blend(x,y,u/(u-v))
                inner.append(w)
                outer.append(w)
        if len(inner) < 3:
            return [poly]
        if len(outer) >= 3:
            rest.append(outer)
        active = inner
    return rest


def regions(cells, frames):
    """Join cells along shared intervals, then attach the 14 retained or new pieces."""
    m = len(cells)
    groups = Components(m+14)
    spans = defaultdict(list)
    for i,poly in enumerate(cells):
        for a,b in sides(poly):
            line,x,y = interval(a,b)
            for j,u,v in spans[line]:
                if x < v and u < y:
                    groups.join(i,j)
            spans[line].append((i,x,y))
    require(groups.count-14 == 29, 'wrong number of exterior regions')
    contacts = defaultdict(list)
    ports = defaultdict(list)
    for i,frame in enumerate(frames):
        for edge,(a,b) in enumerate(sides(list(frame))):
            line,x,y = interval(a,b)
            for j,u,v in ports[line]:
                require(x >= v or y <= u, 'two frames share an edge')
            ports[line].append((i,x,y))
            for j,u,v in spans[line]:
                if x < v and u < y:
                    contacts[i,edge,groups.root(j)].append((max(x,u),min(y,v)))
    # Each letter stands for a distinct exterior region. Read sides AB,BC,CD,DA.
    table = ('a...', 'b..b', 'c..c', 'd...', 'e..e', '.f.g', 'cch.',
             '.ei.', '...j', '....', '..k.', '.lm.', '..m.', '.ch.')
    names = {}
    for (i,edge,j),parts in contacts.items():
        name = table[i][edge]
        require(name != '.' and names.setdefault(name,j) == j, 'wrong region at side')
        _,x,y = interval(frames[i][edge], frames[i][(edge+1)%4])
        require(merge(parts) == [(x,y)], 'partial edge contact')
    require(len(set(names.values())) == 13, 'missing or merged contact labels')
    require(len(contacts) == sum(4-row.count('.') for row in table), 'missing contact')
    # In the first seven frames keep the portion at AB. In the next seven insert
    # the portion at CD. Both pieces touch the relative interiors of BC and DA.
    merges = [0, 0]
    isolated = []
    for i in range(14):
        before = groups.count
        for k,edge,j in contacts:
            if k == i and edge != (2 if i < 7 else 0):
                groups.join(m+i, j)
        if groups.count == before:
            isolated.append(i)
        else:
            merges[i//7] += before - groups.count - 1
        if i == 6:
            require(groups.count-7 == 28, 'wrong count after first seven pieces')
    require(merges == [1, 3] and len(isolated) == 1 and isolated[0] >= 7, 'contacts')
    require(groups.count == 26, 'wrong number of regions after exchange')
    # Adding every other possible contact leaves this partition unchanged.
    for i,_,j in contacts:
        require(groups.root(m+i) == groups.root(j), 'additional exterior join')
    return groups


def area(p):
    return sum((cross(a,b) for a,b in sides(p)), O)/K(F(5))


def tiny_counts(cells, groups):
    """All region areas are affine in the area of the new piece."""
    base, slope = defaultdict(K), Counter()
    f = area(FRAME)
    for i,p in enumerate(cells):
        base[groups.root(i)] += area(p)
    for i in range(14):
        root = groups.root(len(cells)+i)
        if i < 7:
            base[root] += f
        slope[root] += -1 if i < 7 else 1
    roots = set(base) | set(slope)
    critical = {O, f}
    for i in roots:
        if slope[i]:
            a = (TINY-base[i])/K(F(slope[i]))
            if O < a < f:
                critical.add(a)
    cuts = sorted(critical)
    samples = cuts[1:-1] + [(l+r)/TWO for l,r in zip(cuts,cuts[1:])]
    return [(a,sum(base[i]+K(F(slope[i]))*a < TINY for i in roots)) for a in samples]


def check_family():
    check_convex(FRAME)
    perm = permutation()
    require(all(perm[j] == i and i != j for i,j in enumerate(perm)), 'pairing')
    frames = [oriented(p) for p in zip(*(all_images(x) for x in FRAME))]
    for i,f in enumerate(frames):
        check_convex(f)
        for g in frames[:i]:
            require(separated(f,g) or separated(g,f), 'overlap of frames')
    start = read_table(ROOT/'prototypes'/'208.txt')
    require(analyze(start, CENTER, 2)['regions_per_color'] == 27, 'starting layout')
    old = list(zip(*(seven(p) for p in FRAME)))
    new = list(zip(*(seven(mirror(p)) for p in FRAME)))
    cells = start
    for row in old:
        mask = oriented(row)
        cells = [p for c in cells for p in subtract(c,mask)]
    for p in cells:
        check_convex(p)
    require(chain(cells+[oriented(row) for row in old]) == chain(start), 'missing patch')
    check_windows(cells, perm)
    for row in (old,new):
        layout = cells+[oriented(p) for p in row]
        sizes,_,_ = measures(layout,4)
        require(len(sizes) == 27 and sum(v < TINY for v in sizes.values()) == 10,
                'full or empty exchange')
    groups = regions(cells, old+new)
    return tiny_counts(cells, groups)


def check_example(cert, x, y):
    require(point(cert['center']) == CENTER and cert['rotation_steps'] == 2, 'motions')
    cells = [[point(p) for p in row] for row in cert['convex_cells']]
    patch = piece(x,y)
    expected = read_table(ROOT/'prototypes'/'208.txt')
    expected += [oriented(row)[::-1] for row in zip(*(seven(p) for p in patch))]
    expected += [oriented(row) for row in zip(*(seven(mirror(p)) for p in patch))]
    require(chain(cells) == chain(expected), 'wrong exchange')
    info = verify(cert)
    require(info['regions_per_color'] == counts(cells)[0] == 26, 'region count')
    sizes,_,length = measures(cells,4)
    return info, sum(a < TINY for a in sizes.values()), length


if __name__ == '__main__':
    tests = check_family()
    print('PASS. Contact table, window pairings and moving endpoints checked.')
    print('All interior chords give 26 regions per color.')
    low = K(F(31,400),F(-1,8))
    high = K(F(183,800),F(-59,160))
    require(sorted(a for a,k in tests if k==8) == [low, (low+high)/TWO, high],
            'wrong range for eight tiny regions')
    require(all(k == (8 if low <= a <= high else 9) for a,k in tests), 'tiny count')
    print('Tiny regions per color range from 8 to 9.')
    print('Eight if the moved area is between', approx(low), 'and', approx(high))
    data = json.loads((ROOT/'Kite26.json').read_text())
    info, tiny, length = check_example(data, T, ONE-T)
    require(info['interior_segments'] == 255, 'reference cut count')
    require(tiny == 8 and low <= area(piece(T, ONE-T)) <= high, 'example area')
    print('Example:', info, tiny, 'tiny regions, seam length', length)
