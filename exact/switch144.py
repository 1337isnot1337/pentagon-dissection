"""Finite switch test for a 144-degree drawing with at most 25 cuts."""
from collections import Counter, defaultdict
from functools import cmp_to_key
from itertools import product
from support144 import candidates, D, H, V, positive


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


# All positions and lengths are (x + y*tau)/10.
ZERO, ONE, TAU, PHI = (0,0), (10,0), (0,10), (10,10)


def add(p,q):
    return p[0]+q[0],p[1]+q[1]


def sub(p,q):
    return p[0]-q[0],p[1]-q[1]


def lt(x,y):
    a,b=sub(y,x)
    return positive(a-b,b)


def ordered(seq):
    def compare(x,y):
        return int(lt(y,x))-int(lt(x,y))
    return sorted(seq,key=cmp_to_key(compare))


def residue(p):
    return p[0]%10,p[1]


def contacts(W):
    x,y=W
    require(x%10==y%10==0,'invalid scale')
    u=((x+2*y-30)//5,(2*x-y-10)//5)
    return u,add(u,PHI)


def sidepos(W,p):
    j,x,y=p
    if j==D:
        return -5*y,-5*x
    if j==V:
        return sub((-10*(x+y),10*(1-y)),W)
    return add(W,(10*x,10*(y-x)))


def switches(W,g):
    """Solve the endpoint condition on the circle modulo one."""
    slots=defaultdict(set)
    for p in set(contacts(W))|{sidepos(W,z) for z in g}:
        if not lt(p,TAU) and not lt(sub(W,ONE),p):
            slots[residue(p)].add(p)
    j=W[1]//10
    desired={(0,10*i) for i in range(min(j,0),max(j,0))}^{ZERO}
    if not desired<=slots.keys():
        return
    options=[]
    for r,points in slots.items():
        points=ordered(points)
        valid=[]
        for mask in range(1<<len(points)):
            if mask.bit_count()%2 == (r in desired):
                valid.append([p for i,p in enumerate(points) if mask>>i&1])
        options.append(valid)
    for rows in product(*options):
        cuts=ordered(p for row in rows for p in row)
        require(len(cuts)%2==1,'switch count')
        if all(not lt(add(p,(90,10)),q) for p,q in zip([ZERO]+cuts,cuts+[W])):
            yield tuple(cuts)


def histories(graphs):
    for j in range(-12,13,2):
        for n in range(-8,34,2):
            W=10*n,10*j
            if not lt((20,10),W) or not lt(W,(240,0)) or W==(20,20):
                continue
            for g in graphs:
                for cuts in switches(W,g):
                    yield W,cuts,g


def link(W,cuts):
    """Finite endpoint sets of A, B and F, where F xor (F+1) = B xor (A+1)."""
    A={ZERO,*cuts}
    B={sub(p,TAU) for p in (*cuts,W)}
    classes=defaultdict(set)
    for p in B^{add(p,ONE) for p in A}:
        classes[residue(p)].add(p)
    F=set()
    for values in classes.values():
        v=ordered(values)
        require(len(v)%2==0,'bad switch parity')
        for p,q in zip(v[::2],v[1::2]):
            for x in range(p[0],q[0],10):
                F.add((x,p[1]))
    require(len(F)%2==0,'unbounded middle link')
    require(F^{add(p,ONE) for p in F} == B^{add(p,ONE) for p in A},'middle link')
    return A,B,F


def active(row,p,right):
    return sum(lt(v,p) or (right and p==v) for v in row)%2


def gap(row,p,right):
    a=ordered(row)
    return active([a[0],a[-1]],p,right) and not active(row,p,right)


# Colors 0,1,2,3 are T, ST, RT, SRT.
def mirror(row):
    return tuple(c^1 for c in row)


def pair(*flags):
    out=tuple(i for i,v in enumerate(flags) if v)
    require(len(out) in (0,2),'bank count')
    return out


def horizontal(a):
    return (0,1) if a else (2,3)


def possible(row):
    """Propagate the upper color across four intervening rays."""
    for initial in row[0]:
        c=initial
        for step in row[1:-1]:
            if not step:
                continue
            if c not in step:
                break
            c,=set(step)-{c}
        else:
            if c in row[-1]:
                return True
    return False


def compatible(W,cuts,nine):
    A,B,F=link(W,cuts)
    u,_=contacts(W)
    v=add(u,ONE)
    # Values of the horizontal extra pair at u-, u+, v-, v+.
    for x,y,w,z in product(range(2),repeat=4):
        word=(0,x,y,w,z,0)
        if sum(a!=b for a,b in zip(word,word[1:])) > (0 if nine else 2):
            continue
        if any(not d and any(gap(row,p,right) for row in (A,B))
               for d,(p,right) in zip(word[1:-1],((u,0),(u,1),(v,0),(v,1)))):
            continue
        left,right=[],[]
        for plus,d,e in ((False,x,w),(True,y,z)):
            a,b=active(A,u,plus),active(B,v,plus)
            f,g=active(F,u,plus),active(F,v,plus)
            left.append((horizontal(a),pair(b,b^e,0,e),pair(a^d,a^f,f^d,0)))
            right.append((horizontal(1-b),pair(0,d,a,a^d),pair(g^e,0,b^e,b^g)))
        (m,h,p),(n,j,r)=left
        L=[n,h,r,mirror(p),mirror(j),m]
        (m,h,p),(n,j,r)=right
        Q=[n,mirror(h),mirror(r),p,j,m]
        if possible(L) and possible(Q):
            return True
    return False


def check():
    lists=list(candidates(16))
    counts=Counter(n for n,g in lists)
    require(counts=={11:1,12:5,13:10,14:12,15:19,16:53},'support census')
    groups=[g for n,g in lists if n<=14]
    require(max(map(len,groups))<=9,'number of side nodes')
    for p in set().union(*groups):
        x=sidepos(ZERO,p)
        require(not lt(((20,0),ZERO,(50,0))[p[0]],x),'side upper limit')
        require(p[0]!=H or not lt(x,(-20,0)),'side lower limit')

    # For nine cuts we already know both candidate scales and their switches.
    short=[((40,0),(20,0)),((40,20),(20,10))]
    nine=[(W,(t,),g) for W,t in short for _,g in lists
          if any(sidepos(W,p)==t for p in g)]
    totals=[]
    for flag,rows in ((True,nine),(False,histories(groups))):
        distinct=set()
        for W,cuts,g in rows:
            require(not set(contacts(W))&{sidepos(W,p) for p in g},'side at a crossing')
            distinct.add((W,cuts))
        for W,cuts in sorted(distinct):
            require(not compatible(W,cuts,flag),('surviving sectors',W,cuts))
        totals.append(len(distinct))
    require(totals==[1,18],'unexpected history count')
    return counts,totals


if __name__=='__main__':
    counts,totals=check()
    print('PASS. Side graphs by cost',dict(counts))
    print('Mirror histories at 9 and 11 axial cuts',*totals)
