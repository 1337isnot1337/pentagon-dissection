#!/usr/bin/env python3
"""Exterior contacts and incident edge lengths in the connected-interior proof."""
from cmath import exp, pi

ink, blue, rust, grey = '#20394a', '#165f85', '#b64b26', '#a7b6bc'
svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="530" '
       'viewBox="0 0 1200 530" role="img">',
       '<title>Two whole sides and four marked corners</title>',
       '<desc>Two opposite orders of a whole edge and a shorter edge occur '
       'at the four blue points. The other vertex has no whole edge.</desc>',
       '<rect width="1200" height="530" fill="white"/>',
       '<g font-family="DejaVu Sans, sans-serif" text-anchor="middle">']


def point(p):
    return f'{p.real:.2f},{p.imag:.2f}'


def label(p, s, size=23, color=ink, bold=False):
    svg.append(f'<text x="{p.real:.2f}" y="{p.imag + .34 * size:.2f}" '
               f'font-size="{size}" fill="{color}" '
               f'font-weight="{600 if bold else 400}">{s}</text>')


def edge(a, b, color, width=7):
    svg.append(f'<path d="M{point(a)} L{point(b)}" stroke="{color}" '
               f'stroke-width="{width}" stroke-linecap="round"/>')


def dot(p, color, r=10):
    svg.append(f'<circle cx="{p.real:.2f}" cy="{p.imag:.2f}" r="{r}" '
               f'fill="{color}" stroke="white" stroke-width="3"/>')


def polygon():
    center = 252+283j
    v = [center+196*exp(-2j*pi*k/5) for k in range(5)]
    label(252+35j, 'The two whole sides', 26, bold=True)
    for j in (0, 2, 4):
        a, b = v[j], v[(j+1) % 5]
        p = (a+b)/2
        edge(a, p, grey if j == 0 else rust)
        edge(p, b, grey if j == 4 else rust)
        dot(p, ink, 7)
        label(p+.21*(p-center), {0:'p₀', 2:'p₂', 4:'p₄'}[j], 23)
    for j in (1, 3):
        edge(v[j], v[j+1], blue, 10)
    for j, name in enumerate(['1', 'z', 'z²', 'z³', 'z⁴']):
        dot(v[j], blue if j else grey, 11 if j else 7)
        label(v[j]+.15*(v[j]-center), name, 24, blue if j else ink, True)
    label(210+178j, 'U', 28, blue, True)
    label(210+388j, 'V', 28, blue, True)


def wedge(x, first):
    p = x+281j
    for sign in (1, -1):
        whole = sign == first
        ray = sign*exp(-sign*1j*pi/5)
        end = p+(162 if whole else 81)*ray
        color = blue if whole else rust
        edge(p, end, color, 10 if whole else 7)
        dot(end, blue if whole else ink, 10 if whole else 7)
        label(end+22*sign+23j, 'L' if whole else 'ℓ', 24, color, True)
    dot(p, blue, 11)
    label(p-83j, '108°', 22)
    label(p+55j, 'L then ℓ' if first == 1 else 'ℓ then L', 25, bold=True)
    label(p+96j, 'at z and z³' if first == 1 else 'at z² and z⁴', 21)


polygon()
edge(515+61j, 515+469j, '#d6e0e6', 2)
label(856+65j, 'Read each angle counterclockwise', 26, bold=True)
label(856+108j, 'Start at the right ray and turn toward the left.', 20)
wedge(650, 1)
wedge(1062, -1)
label(856+458j, 'L is a full side. The shorter edge ℓ can vary.', 20)
print('\n'.join(svg+['</g></svg>']))
