"""Draw the vector frames with Pycairo. No bitmap deformation."""
from motion import *
import cairo

def rgb(ctx,c):
    ctx.set_source_rgb(*(int(c[i:i+2],16)/255 for i in (1,3,5)))
def polygon(ctx,points):
    ctx.move_to(points[0].real,points[0].imag)
    for p in points[1:]:ctx.line_to(p.real,p.imag)
    ctx.close_path()
def sparkle(ctx,x,y,r,a,c):
    ctx.save()
    ctx.translate(x,y);ctx.rotate(a);ctx.scale(r,r)
    ctx.move_to(0,-1)
    for _ in range(4):
        ctx.curve_to(.105,-.24,.21,-.13,.87,0)
        ctx.rotate(PI/2)
    ctx.close_path()
    rgb(ctx,c);ctx.fill()
    ctx.restore()
def tick(ctx,t):
    size,v=check(t)
    if size<.002:return
    ctx.save()
    ctx.translate(540,540);ctx.scale(size,size)
    ctx.arc(0,0,36,0,2*PI)
    rgb(ctx,INK);ctx.fill()
    rgb(ctx,'#ffffff')
    ctx.set_line_width(7.2);ctx.set_line_cap(cairo.LINE_CAP_ROUND);ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    if v>0:
        ctx.move_to(-16,0)
        ctx.line_to(-16+11*min(v/.33,1),11*min(v/.33,1))
        if v>.33:ctx.line_to(-5+22*(v-.33)/.67,11-23*(v-.33)/.67)
        ctx.stroke()
    ctx.restore()
def draw(ctx,t):
    rgb(ctx,'#ffffff');ctx.paint()
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    outline=seam(t)
    for k in ORDER:
        m=pose(t,k)
        if abs(m[0]*m[3]-m[1]*m[2])<.001:continue
        ctx.save()
        ctx.transform(cairo.Matrix(*m))
        for f in PATHS:polygon(ctx,f)
        rgb(ctx,COLORS[k])
        if outline>1.e-6:
            ctx.fill_preserve();rgb(ctx,'#ffffff');ctx.set_line_width(outline);ctx.stroke()
        else:ctx.fill()
        ctx.restore()
    for g in glints(t):sparkle(ctx,*g)
    tick(ctx,t)
def frame(n,t):
    surf=cairo.ImageSurface(cairo.FORMAT_ARGB32,n,n)
    ctx=cairo.Context(surf);ctx.scale(n/WIDTH,n/WIDTH)
    draw(ctx,t)
    return surf
def sheet(name,ts,n=256,cols=5):
    surf=cairo.ImageSurface(cairo.FORMAT_ARGB32,n*cols,n*math.ceil(len(ts)/cols))
    ctx=cairo.Context(surf)
    for i,t in enumerate(ts):
        ctx.set_source_surface(frame(n,t),n*(i%cols),n*(i//cols));ctx.paint()
    surf.write_to_png(str(name))
if __name__=='__main__':
    if sys.argv[1]=='still':
        frame(1080,float(sys.argv[2])).write_to_png(sys.argv[3])
    elif sys.argv[1]=='test':
        sheet(sys.argv[2],[0,.50,.64,.85,1.0,1.25,1.37,1.52,1.72,2.1,2.4,2.7,2.91,3.2,3.52,3.7,3.9,4.1,4.34,4.50,4.89,5.12,5.32,5.53,5.75])
    else:
        n,fps=map(int,sys.argv[1:])
        for i in range(round(DURATION*fps)):
            s=frame(n,i/fps)
            s.flush()
            sys.stdout.buffer.write(s.get_data())
