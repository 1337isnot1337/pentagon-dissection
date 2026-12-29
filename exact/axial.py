"""Enumerate small axial graphs in the 144-degree problem."""
from functools import cache

D,H,V = range(3)
# k = x + y*phi^2
def node(j,x,y):
    if j == 0:
        return (D,)+max((x,y),(-x,-y))
    if j == -1:
        return V,1-x,-y
    if j == -2:
        return H,-x,1-y
    return (V if j==1 else H),x,y


def labels(p):
    n,x,y=p
    if n==D:
        return {(0,x,y),(0,-x,-y)}
    if n==H:
        return {(2,x,y),(-2,-x,1-y)}
    return {(1,x,y),(-1,1-x,-y)}


@cache
def contacts(p):
    return tuple(node((j+2+k)%5-2,x,y) for j,x,y in labels(p) for k in (-2,2))


axis = D,0,0
seed = frozenset([axis, (H,0,0),(H,0,1),(V,1,-1)])
base = seed|{(V,0,1)}


def configurations(limit):
    groups={seed}
    for n in range(3,(limit-1)//2+1):
        for g in groups:
            if all(sum(q in g for q in contacts(p))>=2 for p in g):
                yield n*2+1,g
        groups={g|{q} for g in groups for p in g for q in contacts(p) if q not in g}


if __name__=='__main__':
    for n,g in configurations(13):
        print(n,'removed',sorted(base-g),'added',sorted(g-base))
