"""List the side-support graphs at cost at most 12. Pure integer arithmetic."""
from collections import Counter
from functools import cache

# D(x,y), H(x,y), V(x,y) use label x + y*phi.
D, H, V = range(3)
OUT = frozenset({(D,0,0), (H,0,0), (V,-1,1)})
X, Y, Z = (V,-1,0), (H,-1,0), (D,-1,0)


def positive(x, y):
    """Compare 2*x+y with -y*sqrt(5), using integer operations."""
    a = 2*x+y
    if y > 0:
        return a >= 0 or a*a < 5*y*y
    return a > 0 and a*a > 5*y*y


def cost(p):
    return 1 if p[0] == D else 2


@cache
def neighbors(p):
    j, x, y = p
    if j == D:
        options = [(H,x,y), (H,x+1,y)]
    elif j == H:
        options = [(D,x,y), (D,x-1,y), (V,x,y+1), (V,x-1,y)]
    else:
        options = [(H,x,y-1), (H,x+1,y), (V,x,y-1), (V,x,y+1)]
    return frozenset((t,a,b) for t,a,b in options if not positive(a+(t == V), b-(t == V)))


def charges(nodes):
    # A triple (a,b,c) represents a*s+b*t+c, in units of half a side.
    loads = {X:(1,1,0), Y:(-1,0,2), Z:(0,-1,1)}
    for p, row in loads.items():
        if p not in nodes:
            yield row
    seen = set()
    for seed in nodes-seen:
        if seed in seen:
            continue
        colors = {seed:1}
        queue = [seed]
        bipartite = True
        for p in queue:
            seen.add(p)
            for q in neighbors(p) & nodes:
                if q not in colors:
                    colors[q] = -colors[p]
                    queue.append(q)
                elif colors[p] == colors[q]:
                    bipartite = False
        if bipartite:
            yield tuple(sum(row[i]*colors.get(p,0) for p,row in loads.items()) for i in range(3))


def possible(group):
    interior = group - OUT
    if Y not in group:
        return False
    if any(len(neighbors(p) & group) < cost(p) for p in interior):
        return False
    # Intersect the equations with 0<s<=2, 0<=t<=1, s+t<=5/2.
    # Include all five boundary lines when looking for vertices.
    eq = list(charges(interior))
    lines = eq + [(1,0,0), (1,0,-2), (0,1,0), (0,1,-1), (2,2,-5)]
    for a,b,c in lines:
        for d,e,f in lines:
            n = a*e-b*d
            if n <= 0:
                continue
            s,t = b*f-c*e, c*d-a*f
            if (0 < s <= 2*n and 0 <= t <= n and 2*(s+t) <= 5*n
                    and all(u*s+v*t+w*n == 0 for u,v,w in eq)):
                return True
    return False


def candidates(limit):
    layers = [set() for _ in range(limit+1)]
    layers[2].add(OUT | {X})
    for size in range(2, limit+1):
        for g in sorted(layers[size], key=sorted):
            if possible(g):
                yield size, g-OUT
            for p in set().union(*(neighbors(u) for u in g))-g:
                if size+cost(p) <= limit:
                    layers[size+cost(p)].add(g | {p})


def main():
    first = frozenset({(D,-1,-1), Z, (H,-1,-1), (H,0,-1), Y, (V,-1,-1), X})
    last = frozenset({(D,-2,-1), (H,-2,-1), (H,-1,-1), Y, (V,-2,0), X})
    expected = {first, last}
    expected.update(last|{p} for p in ((D,-3,-1), (D,-1,-1), (D,-2,0), Z))
    result = list(candidates(12))
    if {g for _,g in result} != expected or len(result) != len(expected):
        raise ValueError('unexpected support list')
    for n,g in result:
        print(n, ' '.join(f'{"DHV"[j]}({x},{y})' for j,x,y in sorted(g)))
    print('PASS. Graphs by cost', dict(Counter(n for n,_ in result)))


if __name__ == '__main__':
    main()
