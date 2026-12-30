"""Exclude at most twelve interior supports with twentieth-root normals."""
from collections import defaultdict, Counter
from functools import lru_cache
from itertools import combinations, combinations_with_replacement


def transitions(n, m):
    """Either sign maps each offset to at most one neighbor, injectively."""
    out = []

    def choose(at, used_left, used_right, edges):
        if at == n*m:
            if edges:
                out.append(tuple(edges))
            return
        i, j = divmod(at, m)
        choose(at+1, used_left, used_right, edges)
        for k, sign in enumerate((1, -1)):
            a, b = 1 << (2*i+k), 1 << (2*j+k)
            if used_left & a or used_right & b:
                continue
            choose(at+1, used_left | a, used_right | b, edges+[(i,j,sign)])

    choose(0, 0, 0, [])
    return out


def ordered(j, n, i):
    # In columns 0 and 4 the canonical outside lines have the greatest
    # offsets, in 2 the least. At 5 choose ± offsets with the mirror at zero.
    if j in (0,4):
        return -i
    if j==5:
        return (i+1)//2 if i%2 else -i//2
    return i


@lru_cache(None)
def stage(j, n, m):
    cases=[]
    for edges in transitions(n,m):
        l=[0]*n
        r=[0]*m
        for a,b,s in edges:
            l[a]+=1
            r[b]+=1
        if j==3 and m==2 and not r[1]:
            continue
        if j==4:
            if not any(x and y==0 for x,y,s in edges):
                continue
            if any(r[t]+r[t+1]<2 for t in range(1,m,2)):
                continue
        orders=3
        for a,b,s in edges:
            for x,y,t in edges:
                u=ordered(j,n,a)-ordered(j,n,x)
                v=ordered(j+1,m,b)-ordered(j+1,m,y)
                if s==t:
                    if u*v<0:
                        orders=0
                elif u*v<=0:
                    # d(y)-d(x) is greater on sign s than sign t exactly
                    # when s times the shift is positive.
                    orders&=1 if (v-u)*s>0 else 2
        if orders:
            cases.append((edges,tuple(l),tuple(r),orders))
    return cases


def graphs(k):
    # At first allow the order of the shifts at different steps to be
    # independent. Each embedding is tested only after solving the offsets.
    @lru_cache(None)
    def options(j,prev):
        return [(edges,r) for edges,l,r,o in stage(j,k[j],k[j+1])
                if all(x+y>=(1 if j==0 or (j%2==0 and t==0) else 2)
                       for t,(x,y) in enumerate(zip(prev,l)))]
    def extend(j,seq,prev):
        if j==5:
            yield seq
            return
        for part,right in options(j,prev):
            yield from extend(j+1,seq+(part,),right)
    yield from extend(0,(),(0,)*k[0])


def cases():
    budget=12
    for extra in range(2,(budget-7)//2+1):
        for added in combinations_with_replacement(range(1,6),extra):
            for single in range(budget-7-2*extra+1):
                k=[1+single,1,1,1,2,1]
                for j in added:
                    k[j]+=1+(j==5)
                if k[2]==1 and k[4]==2:
                    continue
                if k[3]==k[5]==1 and k[4]>=3:
                    continue
                if k[1]==k[3]==1 and k[2]>=3:
                    continue
                yield k


# Basis 1,F,W,FW, where F=2 cos(2 theta), W=sin(2 theta)/sin(5 theta).
# F^2=1+F, 4 W^2=3-F.  All stored sines have been divided by sin(5 theta).
Z = (0,0,0,0)
ONE = (1,0,0,0)
F = (0,1,0,0)
W = (0,0,1,0)


def add(x,y):
    a,b,c,d=x
    e,f,g,h=y
    return a+e,b+f,c+g,d+h


def scale(k,x):
    a,b,c,d=x
    return k*a,k*b,k*c,k*d


def sub(x,y):
    a,b,c,d=x
    e,f,g,h=y
    return a-e,b-f,c-g,d-h


def by_f(x):
    a,b,c,d=x
    return b,a+b,d,c+d


def times4(x,y):
    """Return four times the product."""
    a,b,c,d=x
    e,f,g,h=y
    i,j=c*g+d*h,c*h+d*g+d*h
    return 4*(a*e+b*f)+3*i-j,4*(a*f+b*e+b*f)+2*j-i,4*(a*g+b*h+c*e+d*f),4*(a*h+b*g+b*h+c*f+d*e+d*f)


def trig(j):
    """Twice cosine at step j."""
    j %= 20
    if j>10:j=20-j
    if j>5:return scale(-1,trig(10-j))
    return (scale(2,ONE),scale(2,by_f(W)),F,scale(2,W),sub(F,ONE),Z)[j]


C = tuple(trig(j) for j in range(20))
S = tuple(trig(5-j) for j in range(20))
# Four times the displacement in U = (d + c_j x)/(sin(5 theta) y).
STEP = tuple(scale(2,sub(S[j],S[j+1])) for j in range(5))


def solve(path):
    """Eliminate signed incidences. Return fixed offsets, H,X and scale."""
    graph=defaultdict(list)
    for j,part in enumerate(path):
        for i,t,eps in part:
            x=(j,i)
            y=(5,(t+1)//2) if j==4 else (j+1,t)
            sign=-1 if j==4 and t and t%2==0 else 1
            graph[x].append((y,sign,scale(sign*eps,STEP[j])))
            graph[y].append((x,sign,scale(-eps,STEP[j])))
    labels={};fixed={(5,0):Z}
    for root in [(5,0),*graph]:
        if root in labels:continue
        labels[root]=(root,1,Z)
        todo=[root]
        for x in todo:
            _,sig,v=labels[x]
            for y,s,delta in graph[x]:
                t=sig*s
                w=add(scale(s,v),delta)
                if y not in labels:
                    labels[y]=root,t,w
                    todo.append(y)
                    continue
                _,u,z=labels[y]
                if t==u:
                    if z!=w:return 'cycle'
                else:
                    d=scale(t,sub(z,w))
                    assert all(a%2==0 for a in d)
                    val=tuple(a//2 for a in d)
                    if fixed.setdefault(root,val)!=val:return 'cycle'

    def value(node):
        root,s,v=labels[node]
        if root in fixed:return add(v,scale(s,fixed[root]))
        return None

    a,b,c=(value((i,0)) for i in (0,2,4))
    # Signed balance implies U0 is determined. U2 and U4 are either
    # determined as well, or share a free additive variable with equal sign.
    if a is None or ((b is None)!=(c is None)):return 'length'
    unit=20
    if b is None:
        unit*=5
        r,s,t=labels[2,0]
        u,v,w=labels[4,0]
        if (u,v)!=(r,s):return 'length'
        # F U0 = U2 + (1+F) U4 and 5/(2+F) = 3-F.
        p=sub(sub(by_f(a),t),add(w,by_f(w)))
        q=sub(scale(3,p),by_f(p))
        b,c=add(scale(5,t),q),add(scale(5,w),q)
        a=scale(5,a)
        fixed={i:scale(5,v) for i,v in fixed.items()}
        fixed[r]=scale(s,q)
        labels={k:(m,n,scale(5,v)) for k,(m,n,v) in labels.items()}
    if sub(by_f(a),b)!=add(c,by_f(c)):return 'height'
    # X=(2/(2+F)) (U0+U2). Multiply all offsets by 5.
    z=add(a,b)
    X=scale(2,sub(scale(3,z),by_f(z)))
    H=sub(scale(5,a),X)
    if H==Z:return 'zero'
    result={}
    for node in labels:
        v=value(node)
        if v is None:continue
        v=scale(5,v)
        j,t=node
        if j==5 and t:
            result[5,2*t-1]=v
            result[5,2*t]=scale(-1,v)
        else:
            result[node]=v
    return H,X,result,unit


def sgn(a):
    return (a>0)-(a<0)


def quadratic(a,b,branch):
    """Sign of 2a+b+branch*b*sqrt(5)."""
    u,v=2*a+b,branch*b
    if u*v>=0:return sgn(u+v)
    return sgn(u)*sgn(u*u-5*v*v)


@lru_cache(65536)
def real(signs,z):
    f,w=signs
    a,b,c,d=z
    s=quadratic(a,b,f)
    t=w*quadratic(c,d,f)
    if s*t>=0:return sgn(s+t)
    e,g,_,_=times4(z,(a,b,-c,-d))
    return s*quadratic(e,g,f)


def feasible(k,path,p,H,X,lines,unit):
    """Check the embedding p and each exterior endpoint under its links."""
    signs=(1 if p in (1,9) else -1,1 if p in (1,7) else -1)
    def sign(z):
        return real(signs,z)*real(signs,H)
    for (j,u),(m,v) in combinations(lines,2):
        if j==m:
            if (ordered(j,k[j],u)-ordered(m,k[m],v))*sign(sub(lines[j,u],lines[m,v]))<=0:
                return 'order'
    # 2h and 2 sin(36)/s5. The reciprocal of h is 2(2h-1).
    twice_h=F if signs[0]>0 else sub(ONE,F)
    ratio=times4(sub(twice_h,ONE),S[(2*pow(p,-1,20))%20])
    # Tangent coordinates in units of y are multiplied by 16 here.
    tangent=times4(H,ratio)
    for j in (0,2,4):
        # The side's normal is n_j at j=0,4 and -n_j at j=2.
        d=scale(16 if j!=2 else -16,H)
        for endpoint in (-1,1):
            t=scale(endpoint,tangent)
            def works(l,eps):
                # l is an adjacent column.  The inverse uses the same center.
                delta_c=sub(C[l],C[j])
                delta_s=sub(S[l],S[j])
                d2=sub(sub(d,scale(2,times4(delta_c,X))),scale(8*unit*eps,delta_s))
                t2=add(t,sub(scale(2,times4(delta_s,X)),scale(8*unit*eps,delta_c)))
                for m in range(0,20,4):
                    dot=add(times4(C[m-l],d2),times4(S[m-l],t2))
                    if sign(sub(dot,scale(128,H)))>0:return False
                return True
            ok=any(works(j+1,e) for i,_,e in path[j] if i==0)
            if j:
                ok=ok or any(works(j-1,e) for _,i,e in path[j-1] if i==0)
            else:
                ok=ok or any(works(19,-e) for i,_,e in path[0] if i==0)
            if not ok:return 'endpoint'
    return 'survives'


def positive(path):
    # Each edge incident to an exterior node has strict sign prescribed
    # by that node. At internal vertices sum signed edge weights to zero.
    demand={(0,0):1,(2,0):-2,(4,0):2}
    edges=defaultdict(list)
    for j,part in enumerate(path):
        for i,t,_ in part:
            x=j,i
            y=(5,(t+1)//2) if j==4 else (j+1,t)
            s=1 if j==4 and t and not t%2 else -1
            edges[x].append((y,s));edges[y].append((x,s))
    seen=set(demand)
    for start in edges:
        if start in seen:continue
        labels={start:1};todo=[start];free=False
        signs=set()
        for x in todo:
            if x==(5,0):free=True
            for y,s in edges[x]:
                val=labels[x]*s
                if y in demand:
                    signs.add(val*demand[y]>0)
                elif y in labels:
                    if val!=labels[y]:free=True
                else:
                    labels[y]=val;todo.append(y)
        if not free and len(signs)==1:return False
        seen.update(labels)
    return True


def verify():
    stats=Counter()
    counts = list(cases())
    if len(counts) != 10:
        raise RuntimeError("unexpected list of column counts")
    for k in counts:
        for path in graphs(k):
            stats['tables']+=1
            result=solve(path)
            if isinstance(result,str):
                stats[result]+=1
                continue
            stats['positions']+=1
            for p in (1,3,7):
                verdict=feasible(k,path,p,*result)
                if verdict=='survives' and not positive(path):
                    verdict='sign'
                stats[verdict]+=1
                if verdict=='survives' and stats[verdict]<=4:
                    print('example',k,path,p)
    print(stats)
    expected = Counter(tables=29056, cycle=17920, length=1600,
                       height=9216, zero=8, positions=312,
                       order=714, endpoint=218, sign=4)
    if stats != expected:
        raise RuntimeError("unexpected replay counts")


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("enable assertions")
    verify()
