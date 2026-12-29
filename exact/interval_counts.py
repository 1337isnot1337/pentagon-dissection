"""Check line and segment counts including both ends of an affine family."""
from collections import defaultdict, Counter
from functools import cmp_to_key
import json
from pathlib import Path
import sys

import interval as f


def project(p, k):
    """Return normal and tangent coordinates for an unoriented direction."""
    while k not in (0, 5):
        p = f.turn(p)
        k = (k+4)%10
    a,b = p
    real = f.add(f.add(a,a),f.tau(b))
    return (b, real) if k == 0 else (real, b)


def events(data):
    m,n = data['m']
    D = data['denominator']
    unit = (D,0,0,0), f.ZERO
    C = f.minus(f.shift(f.turn(f.turn(f.turn(unit))),((0,0,D,0),f.ZERO)))
    offset = f.shift(C, f.minus(f.turn(C)))
    table = defaultdict(lambda: defaultdict(Counter))
    sites = [(tuple(row[:4]),tuple(row[4:])) for row in data['vertices']]
    for i,row in enumerate(data['cells']):
        poly = [sites[j] for j in row]
        codes = [f.direction(p,q,*data['interval']) for p,q in zip(poly,poly[1:]+poly[:1])]
        for p,k,j in zip(poly, codes[-1:]+codes[:-1], codes):
            r = f.shift(f.turn(p),offset)
            for c,q in enumerate((p,f.mirror(p),r,f.mirror(r))):
                sign = (-1)**c
                for angle,w in ((k,-sign),(j,sign)):
                    h = sign*(angle+4*(c//2))%10
                    b,t = project(q,h)
                    table[h,b][t][c,i] += w
    return table


def evalpoint(v, x):
    a,b,c,d = v
    u,w,n = x
    return a*n+c*u+d*w, b*n+c*w+d*u+d*w


def midpoint(r,s):
    a,b,c = r
    d,e,g = s
    return a*g+c*d,b*g+c*e,2*c*g


def compare(a,b):
    return f.sign(a[0]-b[0],a[1]-b[1])


def fixed_order(left,right,table):
    """For open-interval constancy, check consecutive differences at both endpoints."""
    center = midpoint(left,right)
    levels = defaultdict(set)
    for k,h in table:
        levels[k].add(h)
    def check(rows):
        middle = {v:evalpoint(v,center) for v in rows}
        order = sorted(rows,key=cmp_to_key(lambda a,b:compare(middle[a],middle[b])))
        for a,b in zip(order,order[1:]):
            for x in (left,right):
                f.require(compare(evalpoint(a,x),evalpoint(b,x))<=0, 'order change')
    for rows in levels.values():
        check(rows)
    for rows in table.values():
        check(rows)


def count(table,x):
    rows = defaultdict(lambda:defaultdict(Counter))
    for (k,b),line in table.items():
        group = rows[k,evalpoint(b,x)]
        for t,changes in line.items():
            group[evalpoint(t,x)].update(changes)
    parent = {}
    def find(i):
        parent.setdefault(i,i)
        while parent[i]!=i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i
    lines = cuts = 0
    for line in rows.values():
        active = Counter()
        used = prev = False
        for t in sorted(line,key=cmp_to_key(compare)):
            active.update(line[t])
            active = Counter({i:g for i,g in active.items() if g})
            f.require(len(active)<=2 and all(abs(g)==1 for g in active.values()),'edge overlap')
            cut = False
            for i in active:
                find(i)
            if len(active)==2:
                a,b = active
                f.require(active[a]+active[b]==0,'orientation mismatch')
                cut = a[0]!=b[0]
                if not cut:
                    parent[find(a)] = find(b)
            cuts += int(cut and not prev)
            prev = cut
            used |= cut
        f.require(not active,'unbalanced line')
        lines += int(used)
    cells = [sum(p[0]==c for p in parent) for c in range(4)]
    regions = [len({find(p) for p in parent if p[0]==c}) for c in range(4)]
    f.require(len(set(cells))==len(set(regions))==1,'different colors')
    return cuts,lines,cells[0],regions[0]


def verify(path):
    f.verify(path)
    data = json.loads(Path(path).read_text())
    table = events(data)
    left,right = data['interval']
    print('cuts, lines, nondegenerate cells per color, regions per color')
    for tag,x in zip(('left','interior','right'),(left,midpoint(left,right),right)):
        print(tag, count(table,x))
    fixed_order(left,right,table)
    print('PASS. Constant line and endpoint order throughout the open interval.')


if __name__=='__main__':
    for path in sys.argv[1:] or [Path(__file__).with_name('Interval.json')]:
        verify(path)
