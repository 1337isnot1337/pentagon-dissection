"""Draw the template once per scale and reuse it by three SVG isometries."""
from math import sqrt
from pathlib import Path
import json
import sys

TAU = (sqrt(5)-1)/2
SINE = sqrt(1-TAU*TAU/4)
COLORS = ('#d34654','#007f76','#5041a1','#efa41c')
SAMPLES = [(397,'2φ'),(2815,'4(φ − 1)'),(4383,'6 − 2φ'),(9343,'4')]
R = 380
SCALE = 100000

def xy(point):
    a,b,c,d,h = point
    u,v = (a+b*TAU)/h,(c+d*TAU)/h
    return (v*SINE,-u-v*TAU/2)

def vertex(point):
    x,y = xy(point)
    return f'{round(SCALE*x)},{round(SCALE*y)}'

def panel(index,n,label):
    data = json.loads(Path(__file__).with_name(f'{n}.json').read_text())
    polys = data['convex_cells']
    path = ''.join('M'+' '.join(map(vertex,poly))+'Z' for poly in polys)
    px,py = xy(data['center'])
    count = data['metrics']['regions_per_color']
    x,y = 410+index%2*820,410+index//2*858
    lhs = f'<g transform="translate({x},{y})">'
    drawing = f'<defs><path id="p{n}" d="{path}"/></defs>'
    drawing += f'<g transform="scale({R/SCALE})">'
    for j,color in enumerate(COLORS):
        ops = 'scale(-1,1) ' if j%2 else ''
        if j>=2:
            ops += f'rotate(144 {px*SCALE:.7f} {py*SCALE:.7f})'
        attr = f' transform="{ops.strip()}"' if ops else ''
        drawing += f'<use xlink:href="#p{n}"{attr} fill="{color}" stroke="{color}" stroke-width="30" stroke-linejoin="round"/>'
    drawing += '</g>'
    dot = f'<circle cx="{px*R:.5f}" cy="{py*R:.5f}" r="8.7" fill="#142536" stroke="white" stroke-width="4.2"/>'
    text = (f'<text x="0" y="362" font-weight="700" font-size="34" fill="#152844">{n:,} cuts</text>'
            f'<text x="0" y="403" font-size="25" fill="#415571">a = {label}&#160;&#160;·&#160;&#160;{count:,} regions per color</text>')
    return lhs+drawing+dot+text+'</g>'

def document():
    panels = ''.join(panel(i,n,label) for i,(n,label) in enumerate(SAMPLES))
    return ('<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            'viewBox="0 0 1640 1716" width="1640" height="1716" font-family="DejaVu Sans,sans-serif" '
            'text-anchor="middle" role="img"><title>Four more centers for a 144 degree turn</title>'
            '<rect width="1640" height="1716" fill="white"/>'+panels+'</svg>\n')

if __name__=='__main__':
    sys.stdout.write(document())
