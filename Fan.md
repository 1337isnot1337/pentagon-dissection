# Which directions work for a 72° turn?

**OpenAI Codex and Cinna Davis**

Every direction left by the [angle restriction](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Seventy.md) occurs, even at **one fixed scale**. There is an isolated ray at 36° and a closed sector from 72° to about 85.61°, measured from the mirror. We can move the center all the way across the sector while keeping four congruent colors.

![Three positions in the sector. Each lower panel enlarges the same part of the pentagon.](https://raw.githubusercontent.com/1337isnot1337/pentagon-dissection/main/figures/Fan.png)

Download the [offline viewer](https://raw.githubusercontent.com/1337isnot1337/pentagon-dissection/main/Fan.html) and open it locally. The black dot is the center of the turn. Move the magnifier or step through the 15 stops. Notice how the small triangles come and go.

## One segment realizes the whole sector

Let $z=e^{2\pi i/5}$, $\varphi=(1+\sqrt5)/2$, $\tau=\varphi-1$, and $P$ be the regular pentagon with vertices $z^j$. Use conjugation $S$ as the mirror and let $R_x$ turn by 72° counterclockwise about

$$
C_x=\frac{-z^3-x}{m}=\frac{\varphi/2-x+i\sin36^\circ}{m},\qquad m=12-4\varphi.
$$

For each real $x$ in the following set, a polygonal template $T_x$ exists such that $T_x,ST_x,R_xT_x,SR_xT_x$ tile $P$ with disjoint interiors.

$$
\{0\}\ \cup\ [\tau,2\tau^2].
$$

The [isolated example](https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/Seventy/2235.json) uses $x=0$ and $4(2-\tau)=12-4\varphi$. The construction below supplies the entire closed interval. As $x$ increases on that interval, the imaginary part of the center stays positive and fixed. The real part decreases strictly and stays positive. Thus the angle increases strictly, the distance to the origin decreases strictly, and no two centers are related by a symmetry of $P$.

Together with the necessary angle restriction, this settles which **directions** occur after the stated relabeling. Which other radial distances work along each ray remains a separate question. These examples use 1,255 to 1,833 cuts in the sector and 2,235 on the isolated ray. For a simpler drawing see the [168-cut construction](https://github.com/1337isnot1337/pentagon-dissection).

## How the pieces fit

The [coordinate file](https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/Fan.json) divides the sector parameter into 14 closed intervals with 13 shared endpoints. It reuses a pool of 2,910 moving vertices and 2,161 convex cells. In coordinates scaled by $m$, row $[a,b,c,d,e,f,g,h]$ describes the point

$$
\frac{a+b\varphi+(c+d\varphi)x+\big(e+f\varphi+(g+h\varphi)x\big)z}{2}.
$$

Each row $[u,v,n]$ in **knots** means $(u+v\varphi)/n$. Entry $j$ of **parts** gives the cell indices for the interval between knots $j$ and $j+1$. The cells give counterclockwise lists of vertex indices. All indices start at zero. The **counts** rows alternate between the knots and the intervening open intervals. A row gives the number of straight cuts, the number of distinct lines containing them and the number of regions of one color joined along edges.

On each interval the [affine boundary test](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Interval.md) certifies convex cells, the four placements and exact coverage. For each directed edge, record a positive jump at its start and a negative jump at its end, keyed by position and unoriented direction. For the four copies together, reversing the reflected boundaries, these jumps are precisely those of the outside pentagon. They agree as affine expressions. The counts follow by sorting supporting lines and then positions on each line, verifying the order on the whole open interval and merging coincident entries separately at each endpoint.

A join requires one extra test. Evaluate the jumps of the **first color alone** from both descriptions at the shared parameter. Combine equal keys and delete zeros. The two lists agree exactly at every join. That gives identical directed boundaries after subdivisions, since the signed multiplicity along each line begins at zero and has the same jumps. Winding numbers give equal interiors away from the edges. Taking closures after discarding degenerate cells gives the same template from both sides. The other three colors then agree by the prescribed motions.

## How much changes when the center moves?

For $x,y$ in the sector interval, the fraction of the pentagon that changes color is at most $5.776|x-y|$. For the template alone, the symmetric difference divided by the area of $P$ is at most $2.979|x-y|$. Thus the motion is continuous in area even when an isolated triangle collapses and disappears.

Here is a way to check the bounds. Work in the scaled drawing and put $D=2$. Rotate an exposed edge by a power of $z$ until it is horizontal or vertical. For a rotated point $(A+Bz)/D$, use normal and tangential coordinates

$$
(h,t)=(B,2A+\tau B)\quad\text{or}\quad(h,t)=(2A+\tau B,B),
$$

respectively. A span of tangential length $\Delta t$ on a moving line $h$ sweeps area at rate at most its length times the absolute normal speed. After division by the pentagon area, the rate is

$$
\frac{\Delta t\,|h'|}{5D^2m^2}.
$$

Indeed, the product before division is $\sin(72^\circ)\Delta t\,|h'|/(2D^2)$ and the area of $mP$ is $5m^2\sin(72^\circ)/2$. Tangential motion sweeps zero area. A point entering or leaving the template must meet its boundary during the motion, apart from a set of area zero.

The line sweep cancels edges shared inside the template. On each remaining affine line, the total exposed length is affine throughout an open interval because the endpoint order is fixed. Its normal speed is constant. The total rate is therefore bounded by the larger of the two one-sided endpoint values. At an endpoint we keep distinct affine lines separate even if they coincide there, and combine any coincident positions on each such line.

For the turned copy, bring velocities back to the original frame by multiplying by $z^{-1}$. The added velocity is $1-z^{-1}=2-\varphi+z$, since the scaled center moves at speed $-1$. The same calculation then bounds the second rate. Reflection duplicates both rates, and every point changing color is counted twice in the four symmetric differences. This gives the claimed coloring bound by adding the first two rates. The exact joins let us add the interval estimates over any subpath.

## Verification

Run these commands from a checkout of <https://github.com/1337isnot1337/pentagon-dissection>. Both use the Python standard library.

```sh
python3 -B exact/seventy.py
python3 -B exact/fan.py
```

The [sector checker](https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/fan.py) verifies the tilings and joins, all 29 rows of counts, and the [area estimates](https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/fan_speed.py). The first command includes the isolated ray.

OpenAI Codex found the family and checked the affine identities and area estimates for Cinna Davis's simplification problem. If you use this construction, please credit OpenAI Codex and Cinna Davis and cite <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Fan.md>.
