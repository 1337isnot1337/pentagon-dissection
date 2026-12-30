"""Rational enclosures for the optimal seam lengths in KiteLength.md.

Only the standard library and the geometry helpers in this directory are used.
A zero value for n denotes the limit as the number of edges goes to infinity.
"""
from collections import defaultdict
from math import factorial, isqrt

from kite import FRAME, ROOT, chain
from minimum import lift
from verify import F, K, O, T, read_table, require, sub

SCALE = 10**25


class I:
    """Closed interval, rounded outwards on a fixed decimal grid."""
    def __init__(self, a, b=None):
        a = F(a)
        b = F(b) if b is not None else a
        require(a <= b, 'empty interval')
        self.lo = F(a*SCALE // 1, SCALE)
        self.hi = F(-(-b*SCALE // 1), SCALE)

    def __add__(self, other):
        w = box(other)
        return I(self.lo+w.lo, self.hi+w.hi)

    __radd__ = __add__

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __sub__(self, w):
        return self+(-box(w))

    def __rsub__(self, w):
        return -self+w

    def __mul__(self, other):
        w = box(other)
        v = [x*y for x in (self.lo,self.hi) for y in (w.lo,w.hi)]
        return I(min(v),max(v))

    __rmul__ = __mul__

    def __truediv__(self, other):
        w = box(other)
        require(w.lo > 0, 'denominator must be positive')
        return self*I(1/w.hi,1/w.lo)

    def __lt__(self, other):
        return self.hi < box(other).lo


def box(x):
    return x if isinstance(x,I) else I(x)


def sqrt(x):
    x = box(x)
    require(x.lo >= 0, 'negative square root')
    return I(F(isqrt(x.lo*SCALE**2 // 1),SCALE),
             F(isqrt(x.hi*SCALE**2 // 1)+1,SCALE))


def series(x, parity):
    # Arguments in [0,1] only. The final two partial sums bracket the answer.
    x = box(x)
    require(0 <= x.lo and x.hi <= 1, 'series argument')
    term = x if parity else I(1)
    total = term
    for j in range(1,14):
        term = term*x*x
        total += (-1)**j*term/factorial(2*j+parity)
    return I(total.lo,(total+term*x*x/factorial(28+parity)).hi)


def sin(x):
    return series(x,1)


def cos(x):
    return series(x,0)


tau = (sqrt(5)-1)/2
c = (1+tau)/2
s = sqrt(2-tau)/2
m = s/c
cap = (71-112*tau)/5


def norm2(v):
    x,y = v
    return x*x+T*x*y+y*y


def baseline():
    a,b,c0,d = FRAME
    e,v = sub(d,c0),sub(a,d)
    h = T*T*T
    require(norm2(e) == K(F(1,64)), 'frame scale')
    require(norm2(v) == h*h*(K(F(3))-K(F(4))*T)/K(F(64)), 'frame height')
    require(norm2(sub(e,v)) == norm2(e)+norm2(v), 'orthogonality')
    require(sub(b,c0) == tuple(K(F(2))*(x*h+y) for x,y in zip(e,v)), 'B')
    lines = defaultdict(list)
    for (line,x),count in chain(read_table(ROOT/'prototypes'/'208.txt')).items():
        lines[line].append((x,count))
    perimeter = I(0)
    for line,events in lines.items():
        net = 0
        for x,count in sorted(events):
            if net:
                length2 = norm2(sub(lift(line,x),lift(line,last)))
                perimeter += sqrt(length2.a+length2.b*tau)
            net += count
            require(abs(net) <= 1, 'bad signed boundary count')
            last = x
        require(net == 0, 'open line')
    return perimeter/s-F(5,2)


def g(n,u):
    u = box(u)
    a = n*sin(u/n)*cos(u/n) if n else u
    return (a-sin(u)*cos(u))/(4*sin(u)*sin(u))


def chord2(p):
    return (1-p)*(1-p)+m*m*p*p


def ratio(p):
    return m*(p-cap)/(2*chord2(p))


def sign(n,p,u):
    # 7 cos(delta + gamma + u) + cos(u/n).
    v = ((1-p-m*m*p)*cos(u)-m*sin(u))*c/sqrt(chord2(p))
    return 7*v+(cos(u/n) if n else 1)


def check_ranges():
    require(m < '.73' and -m < '-.72' and m*m < '.53', 'slope')
    require(2*tau*tau*tau < '.473' and -2*tau*tau*tau < '-.47', 'window')
    require(cap < '.357' and -cap < '-.356', 'area')
    require(32*cos('.92') < 25*sin('.92'), 'global angle bound')
    require(g(0,'.15') < '.0257' and -sin('.15') < '-.149', 'small angle')
    require(-g(2,'1') < -ratio(I('.47')), 'angle at the right end')
    require(g(0,'.59') < ratio(I('.47')), 'upper test angle')
    require(sign(0,I('.47'),I('.59')) < 0, 'upper bracket')
    require(-sin('.144') < F(-1,7), 'upper bound for gamma+u')
    for n,p,angle,trial in [(2,'.43','.50','.52'),(6,'.455','.545','.535')]:
        p,angle,trial = I(p),I(angle),I(trial)
        require(sin(angle)*(1-p) < cos(angle)*m*p, 'gamma too small')
        require(ratio(p) < g(n,trial), 'half-angle too large')
        require(-sign(n,p,trial) < 0, 'lower bracket')


def enclose(n,pc,uc):
    # Monotonicity puts the true root between these p values. The same
    # middle angle suffices for both derivative tests, with opposite signs.
    dp,du = F(1,10**13),F(1,10**12)
    p0,u0 = I(pc),I(uc)
    left,right = p0-dp,p0+dp
    require(g(n,u0-du) < ratio(left) < g(n,u0), 'left angle bracket')
    require(g(n,u0) < ratio(right) < g(n,u0+du), 'right angle bracket')
    require(-sign(n,left,u0) < 0 and sign(n,right,u0) < 0, 'derivative signs')
    p,u = I(left.lo,right.hi),I(u0.lo-du,u0.hi+du)
    length = sqrt(chord2(p))*(n*sin(u/n) if n else u)/sin(u)
    return (14*length-2*p/c-8)/(8*s)


def report(label,x,rounded):
    r = F(rounded)
    last_place = F(1,10**len(rounded.partition('.')[2]))
    require(r-last_place/2 < x.lo <= x.hi < r+last_place/2, 'rounding '+label)
    print(label, rounded)


if __name__ == '__main__':
    base = baseline()
    report('208 starting seams',base,'29.4881725113')
    check_ranges()
    report('1 edge',base+(14*sqrt(chord2(cap))-2*cap/c-8)/(8*s),'29.6658441536')
    for n,p,u,answer in [
        (2,'.43895996558237','.56324394104268','29.5562804699'),
        (3,'.45036697173623','.54646227110962','29.5416784502'),
        (4,'.45414925307226','.54079735312671','29.5368555794'),
        (8,'.45770011235366','.53543291523411','29.5323356839'),
        (0,'.45886336894245','.53366576425435','29.5308565700'),
    ]:
        report(f'{n} edges' if n else 'unrestricted',base+enclose(n,p,u),answer)
