"""Embed the path once and sample the same animation used by the film."""
from motion import *
import base64, struct
def make():
    poses=[]
    for j in range(361):
        t=j/60
        for k in range(4):
            a,b,c,d,x,y=pose(t,k)
            poses.extend(round(v*52)for v in (a,b,c,d))
            poses.extend(round(v*32)for v in (x,y))
        poses.extend(round(z*20000)for z in (500*seam(t),*check(t)))
        lights=[0]*16
        for x,y,r,a,col in glints(t):
            n=4*COLORS.index(col)
            lights[n:n+4]=[round(x*28),round(y*28),round(r*500),round(a*10000)]
        poses.extend(lights)
    code=base64.b64encode(struct.pack('<'+'h'*len(poses),*poses)).decode()
    path=''.join('M'+' '.join(f'{500*p.real:.5f},{500*p.imag:.5f}'for p in f)+'Z'for f in PATHS)
    layers=''.join(f'<use href="#paper" id="p{k}" fill="{COLORS[k]}"/>'for k in ORDER)
    lights=''.join(f'<use href="#shine" id="g{k}" fill="{v}"/>'for k,v in enumerate(COLORS))
    body=Path('player.in').read_text().replace('@PATH@',path).replace('@DATA@',code).replace('@LAYERS@',layers).replace('@LIGHTS@',lights)
    Path('Four-of-a-kind.html').write_text(body)
if __name__=='__main__':make()
