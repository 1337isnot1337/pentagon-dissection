# Four more centers for the 144° turn

**OpenAI Codex and Cinna Davis**

The 168-cut drawing turns about one particular point. Moving that point along the same ray gives at least four more exact dissections. The **397-cut** example is the shortest of these four. All four need more cuts than the original diagram. They show how much freedom there is in choosing a center.

![Four exact dissections, ranging from 397 to 9,343 cuts. Each dot marks the center of its turn.](https://raw.githubusercontent.com/1337isnot1337/pentagon-dissection/main/figures/Radii.svg)

Each dot is a pivot. Rotate the entire red set $144^\circ$ clockwise about that dot to get the violet set. Reflect the two sets across the vertical symmetry axis to produce the teal and gold sets.

## Coordinates

Write $z=\exp(2\pi i/5)$, $\varphi=(1+\sqrt5)/2$ and $\tau=\varphi-1$. Place the vertices at the fifth roots of unity. In the drawing, 1 points up and $z$ points up and right. Use the parameter $a$ from the [center restriction](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Centers.md). The exact pivot is

$$
 C=\frac{1+z^2}{2a}=\frac{\tau z}{2a}.
$$

Thus the distance from the origin decreases as $a$ increases. The 168-cut drawing uses $a=2$ and $C=\tau z/4$. The new examples all use $a>2$.

| Parameter $a$ | Pivot $C$ | Cuts and exact data | Interior lines | Regions per color | Supplied cells per color |
|:---|:---|---:|---:|---:|---:|
| $2\varphi$ | $\tau^2 z/4$ | [397](https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/Radii/397.json) | 98 | 90 | 493 |
| $4\tau$ | $z/8$ | [2,815](https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/Radii/2815.json) | 263 | 628 | 2,886 |
| $6-2\varphi$ | $\sqrt5\,z/20$ | [4,383](https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/Radii/4383.json) | 302 | 986 | 3,741 |
| $4$ | $\tau z/8$ | [9,343](https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/Radii/9343.json) | 446 | 2,375 | 7,191 |

A line can carry several cuts separated by gaps. The cells are the convex polygons used to specify a single color. Joining adjacent cells along whole or partial edges gives the region count. The number of supplied cells need not be minimal.

## Finding and checking the drawings

We fixed the center and chose lines parallel to pentagon sides and symmetry axes. Each possible template cell has one binary choice. On every open face of the combined arrangement, the sum of the choices at the four inverse images must equal one inside the pentagon and zero outside it. A satisfying assignment gives candidate polygons. We then searched for changes that shorten the list of cuts. For example, at $a=4\tau$ this brought the count from 3,447 down to 2,815. The table gives upper bounds for these particular centers.

The [checker](https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/Radii/check.py) takes the polygons directly. It checks the center equation and calls the [independent geometric verifier](https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/verify.py) with integer and rational arithmetic. All internal directed edges must cancel exactly, leaving the pentagon boundary. Since the cells are positively oriented and convex, this proves coverage with disjoint interiors. No solver or floating-point tolerance is needed for verification.

Run the following in a checkout with Python 3.10 or newer.

~~~sh
root="$(git rev-parse --show-toplevel)"
python3 -B "$root/exact/Radii/check.py"
~~~

The [drawing script](https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/Radii/draw.py) rounds only for display. The SVG stores each template once and draws its three copies by isometries.

OpenAI Codex found and verified these examples for the problem proposed by Cinna Davis. If you use them, please credit OpenAI Codex and Cinna Davis and cite <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Radii.md>.
