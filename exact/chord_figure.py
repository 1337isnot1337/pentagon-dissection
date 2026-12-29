#!/usr/bin/env python3
"""Plot heights and horizontal chord lengths for the regular pentagon."""
from math import cos, pi, sin

blue, rust, line, text = '#195f7a', '#c65531', '#a5bbc2', '#1b3648'
h, s, H = cos(pi/5), sin(pi/5), sin(2*pi/5)
x0, x1, y0, scale = 244, 790, 290, 208
out = ['<svg xmlns="http://www.w3.org/2000/svg" width="1320" height="560" '
       'viewBox="0 0 1320 560" role="img">',
       '<title>Horizontal slices and changes of slope at five vertex heights</title>',
       '<desc>At the highest and lowest vertices the slope of the chord '
       'length jumps up. At the other three vertices it jumps down.</desc>',
       '<rect width="1320" height="560" fill="white"/>',
       '<g font-family="IBM Plex Sans, Arial, sans-serif" font-size="25">']


def label(x, y, string, color=text, weight=500, size=25):
    out.append(f'<text x="{x:g}" y="{y:g}" font-size="{size}" fill="{color}" '
               f'font-weight="{weight}" text-anchor="middle">{string}</text>')


def path(points, color, width=3, fill='none', extra=''):
    d = ' '.join(f'{x:.4f},{y:.4f}' for x, y in points)
    out.append(f'<polyline points="{d}" fill="{fill}" stroke="{color}" '
               f'stroke-width="{width}" stroke-linejoin="round" {extra}/>')


def dot(x, y, color):
    out.append(f'<circle cx="{x:.4f}" cy="{y:.4f}" r="8" fill="{color}" '
               'stroke="white" stroke-width="2"/>')


def draw():
    label(272, 41, 'Horizontal slices', weight=600, size=28)
    label(991, 41, 'Length of the slice', weight=600, size=28)
    pent = [(x0+scale*cos(2*pi*i/5), y0-scale*sin(2*pi*i/5)) for i in range(5)]
    lengths = [(height, 0 if abs(height) == H else
                1+h-abs(height)*(1-cos(2*pi/5))/H) for height in [H, s, 0, -s, -H]]
    plot = [(x1+scale*width, y0-scale*y) for y, width in lengths]
    path(pent+[pent[0]], text, 3.5, '#eff6f8')
    path(plot, 'none', 0, '#fef2e9')
    for j, ((y, width), (a, b), name) in enumerate(zip(lengths, plot, ['H','s','0','−s','−H'])):
        col = blue if j in (0, 4) else rust
        begin = x0+scale*(cos(2*pi/5) if width==0 else width-h)
        path([(begin,b),(a,b)], line, 1.6, extra='stroke-dasharray="6 6"')
        if width:
            path([(x0-scale*h,b),(begin,b)], col, 3.5)
        out.append(f'<rect x="561" y="{b-18:g}" width="62" height="36" fill="white"/>')
        label(592,b+8,name)
    path([(x1,60),(x1,520)], '#78939e', 2.5)
    path([(x1,63)]+plot+[(x1,520)], text, 3.5)
    for j,(a,b) in enumerate(plot):
        col = blue if j in (0, 4) else rust
        dot(*pent[[1,2,0,3,4][j]],col)
        dot(a,b,col)
        label(a+34,b+(3 if col == blue and j==0 else 19 if col == blue else 9),'+' if col == blue else '−', col, 660, 30)
    label(272,538,'Vertex heights',text,480,22)
    label(906,538,'+  Slope increases',blue,530,22)
    label(1147,538,'−  Slope decreases',rust,530,22)
    print('\n'.join(out+['</g></svg>']))


if __name__ == '__main__':
    draw()
