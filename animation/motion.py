"""One red cutout, four poses, one global camera. The flip is an orthographic view."""
import cmath, math, re, sys
from pathlib import Path
from xml.etree import ElementTree as ET

DURATION = 6.0
WIDTH = 1080
R = 500/1040*WIDTH
PI = math.pi
AXIS = complex(math.sin(PI/5),math.cos(PI/5)-1)/4
TURN = 4*PI/5
INK = '#183b4b'
COLORS = ['#007F76','#D34654','#EFA41C','#5041A1']
HERE = Path(__file__).resolve().parent
SOURCE = next(p for p in (HERE/'182.svg', HERE.parent/'figures'/'182.svg', HERE.parent/'182.svg') if p.is_file())
entries = list(ET.parse(SOURCE).getroot())[-4:]
assert [k.get('fill') for k in entries] == COLORS
def points(node):
    for part in node.get('d').split('M')[1:]:
        yield [complex((float(x)-520)/500,(float(y)-550)/500) for x,y in re.findall('([.0-9]+),([.0-9]+)',part)]
PATHS = [[p-AXIS for p in poly] for poly in points(entries[1])]
HOME = complex(540, 540+(1-math.cos(PI/5))*R/2)
PLACE = [complex(278,789),complex(786,789),complex(786,276),complex(278,276)]
LAND = [0.08,0.12,0.04,0]
ORDER = [3,2,0,1]
def u(t,a,b):
    return min(1.,max(0.,(t-a)/(b-a)))
def ease(t,a,b):
    v=u(t,a,b)
    return v*v*v*(10+v*(-15+6*v))
def mix(a,b,h):return a+(b-a)*h
def burst(t,a,b):
    v=u(t,a,b)
    return math.sin(PI*v)**2 if 0<v<1 else 0.
def spring(t,a,b,h=.085):
    v=u(t,a,b)
    return ease(v,0,.82)*(1+h*burst(v,.43,1))
def pose(t,k):
    """Return an affine camera transform. A single hinge carries a whole color."""
    flip=k in (0,2); turn=k in (2,3)
    sep=ease(t,.30,.97)
    out=ease(t,4.86,5.67)
    zoom=mix(R,239,sep)+125*ease(t,3.33,4.12)+(R-364)*out
    zoom+=5.0*burst(t,.86,1.22)+7*burst(t,2.58,2.96)+6*burst(t,4.12,4.44)
    anchor=HOME+complex((-1 if flip else 1)*AXIS.real,AXIS.imag)*R
    spot=PLACE[k]
    normal=(spot-complex(532,532))
    normal/=abs(normal)
    spot+=normal*(14*burst(t,.53,1.10)-4*burst(t,1.10,1.34))
    spot-=1j*(14*burst(t,1.06,1.69) if flip else 0)
    spot-=1j*(8*burst(t,1.80,2.56) if turn else 0)
    spot-=1j*(11*burst(t,2.50+.046*ORDER.index(k),2.88+.046*ORDER.index(k)))
    # Briefly leave visible edges of all four sheets before registering them.
    stack=complex(530,526)
    fan=complex(-24,-17)*(1.5-ORDER.index(k))
    incoming=ease(t,3.29,3.93)
    close=ease(t,3.93+LAND[k],4.23+LAND[k])
    center=mix(anchor,spot,sep)
    center=mix(center,stack+fan,incoming)+normal*burst(t,3.21,3.68)*14
    center-=close*fan
    center=mix(center,anchor,out)
    yaw=0.
    if flip:
        yaw=PI*(1-ease(t,1.07,1.67)+ease(t,4.74,5.43))
    theta=0.
    if turn:
        theta=TURN*(1-ease(t,1.77,2.51)+ease(t,4.59,5.53))
        theta+=.079*burst(t,1.60,1.99)-.058*burst(t,2.25,2.65)
    # View the turning sheet 7 degrees above the axis during the flip.
    cs=math.cos(yaw)
    tilt=(.13 if k==2 else -.13)*math.sin(yaw)
    sy=math.sin(yaw)*math.sin(tilt)
    def transform(v):
        v*=cmath.exp(1j*theta)
        return complex(v.real*cs,math.cos(tilt)*v.imag+v.real*sy)*zoom
    x,y=transform(1),transform(1j)
    return (x.real,x.imag,y.real,y.imag,center.real,center.imag)

def glints(t):
    # Small four-point paper stars on the beat.
    for j,(x,y,col) in enumerate([(110,153,3),(980,190,2),(121,911,0),(981,797,1)]):
        s=u(t,2.49+j*.047,2.98+j*.047)
        z=burst(s,0,1)
        if z>1.e-4:
            v=complex(x,y);v+=(v-540-540j)*.054*(s-.5)
            yield (v.real,v.imag,z*23,.48*(s-.5),COLORS[col])
    for j,(x,y,n,col) in enumerate([(209,261,0,3),(824,250,1,2),(244,802,0,0),(865,815,1,1)]):
        s=u(t,4.19+.025*j,4.61+.025*j)
        z=burst(s,0,1)
        if z>1.e-4:
            v=complex(x,y);v+=(v-540-540j)*.09*(s-.5)
            yield (v.real,v.imag,z*(24-n*6),.42*(s-.5),COLORS[col])
def check(t):
    return max(0,spring(t,2.49,2.87,.17)*(1-ease(t,3.14,3.41))),ease(t,2.60,2.87)

def seam(t):
    return .0014*(1-ease(t,.35,.76)+ease(t,5.31,5.66))
def apply(m,p):
    a,b,c,d,x,y=m
    return complex(a,b)*p.real+complex(c,d)*p.imag+complex(x,y)
def verify():
    red=[p for f in PATHS for p in f]
    assert len(PATHS)==27 and len(set(red))==114
    err=0
    for k,entry in enumerate(entries):
        true=[HOME+R*p for f in points(entry) for p in f]
        calc=[apply(pose(0,k),p) for p in red]
        assert len(true)==len(calc)
        def edges(loops):
            def key(p):
                ref=min(true,key=lambda x:abs(p-x))
                assert abs(p-ref)<.00002
                return ref.real,ref.imag
            return sorted(tuple(sorted((key(a),key(b)))) for loop in loops
                          for a,b in zip(loop,loop[1:]+loop[:1]))
        shown = [[apply(pose(0,k),p) for p in f] for f in PATHS]
        given = [[HOME+R*p for p in f] for f in points(entry)]
        assert edges(shown)==edges(given)
        err=max(err,max(min(abs(x-y)for y in calc)for x in true))
        assert pose(0,k)==pose(DURATION,k)
    print('Source placement, all four, max distance in pixels',err)
    assert err<.00002
    for t in (2.985,3.1,3.15,4.40,4.55):
        assert all(pose(t,k)[:4]==pose(t,1)[:4]for k in range(4))
        if t>4:assert len(set(pose(t,k)for k in range(4)))==1
    print('All colors agree after alignment, complete overlap verified')
    least=WIDTH
    for j in range(601):
        t=j/100
        for k in range(4):
            m=pose(t,k)
            for p in red:
                v=apply(m,p)
                least=min(least,v.real,v.imag,WIDTH-v.real,WIDTH-v.imag)
    print('Minimum margin',least)
    assert least>16
if __name__=='__main__':verify()
