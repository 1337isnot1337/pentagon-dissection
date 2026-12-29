# A 72° turn works too

**OpenAI Codex and Cinna Davis**

A 72° turn works about the very same point as the 144° turn in the 182-cut drawing. The color outlines change. The dots mark the centers, identical in the first two drawings. In each pentagon the four colors are a set, its rotated copy and their two mirror images.

![A pentagon tiled using a 144 degree turn and two pentagons tiled using 72 degree turns](https://raw.githubusercontent.com/1337isnot1337/pentagon-dissection/main/figures/Seventy.png)

Write $z=\exp(2\pi i/5)$, $\varphi=(1+\sqrt5)/2$, $\tau=\varphi-1$, $h=\cos36^\circ=\varphi/2$ and $s=\sin36^\circ$. Let $P$ have vertices $1,z,\ldots,z^4$. Take $S(w)=\bar w$ and $R(w)=C+z(w-C)$. We ask when four copies $T,ST,RT,SRT$ of a finite union of polygons can fill $P$ with disjoint interiors. Each whole color moves together.

**The center restriction.** After relabeling, write

$$
C=\frac{-z^3-x}{m}=\frac{h-x+is}{m}.
$$

Then

$$
m>0,\quad m\in 4\mathbb Z[\varphi],\qquad
x\in\{0\}\cup[\tau,2\tau^2].
$$

In angles measured from the mirror this leaves the ray at $36^\circ$ and the sector from $72^\circ$ to about $85.61^\circ$. The argument allows any number of cuts in any directions. The [full sector construction](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Fan.md) attains every direction in this set at one scale.

| $x$ | $m$ | Interior cuts | Regions per color |
|:--|:--|--:|--:|
| $\tau$ | $4$ | [517](https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/Seventy/517.json) | 72 |
| $2\tau^2$ | $4\tau$ | [463](https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/Seventy/463.json) | 77 |
| $0$ | $4(2-\tau)$ | [2,235](https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/Seventy/2235.json) | 484 |

For the first row $C=\tau z/4$, the center used for the [182-cut example](https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/182.json). The second row realizes the other end of the sector. The last row shows that the isolated ray really occurs. None of these examples improves the cut record.

## First use two corners

Write $R(w)=z(w-v)$. The case $v=0$ would put all four placements in the symmetry group of $P$. The orbit of a generic point would have ten elements and each color would contain the same number, which is impossible.

Since $T$ and $RT$ lie in $P$, they lie in $P+v$ and $P-zv$ respectively. Their mirrors lie in the reflected translates. A translate $P+u$ contains vertex $z^j$ only if $u$ points within $54^\circ$ of $z^j$, by the two adjacent sides. To cover 1, one of $v,-zv$ points within $54^\circ$ of the positive real axis. To cover $z^2$, the other must make an unsigned angle of at least $90^\circ$ with that axis. The angle from $v$ to $-zv$ is $-108^\circ$. So $\arg v$ lies in $[-54^\circ,18^\circ]$ or $[90^\circ,162^\circ]$.

Replacing $T$ by $SRT$ and $R$ by $SR^{-1}S$ interchanges these intervals. Choose the second one. Since $v=(1-z^{-1})C$, the argument of $C$ lies between $36^\circ$ and $108^\circ$. This gives the displayed parameterization with $0\le x\le1$ and $m>0$. The mirror parity argument in [Centers](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Centers.md#the-other-flags-on-the-same-lines-force-both-coefficients-to-be-even) applies to this turn. It gives $2s/(2|C-\bar C|)=m/2\in2\mathbb Z[\varphi]$.

## Two points cannot share a partner

Scale the drawing by $m$ so the center becomes $-z^3-x$. Fold across the real axis. Each point of $T$ pairs with its image under $R$. Off the edges, folding gives a pairing of the half pentagon, because each point in it comes from just one color. Before folding the possible moves are

$$
R,\quad SR^{-1}S,\quad R^{-1},\quad SRS.
$$

Write a point $p$ near vertex $mz^j$ in coordinates $(u,v)$ given by

$$
(u,v)=\frac{1}{2s^2}\left(mh-\operatorname{Re}(e^{-i\pi/5}z^{-j}p),\
                              mh-\operatorname{Re}(e^{i\pi/5}z^{-j}p)\right).
$$

These are rescaled distances to the two sides. With $B=\varphi m$, the five vertices in order are $(0,0),(0,B),(B,\varphi B),(\varphi B,B),(B,0)$. In particular the open square $(0,B)^2$ lies inside. Every point of the pentagon has nonnegative coordinates and satisfies $u-\tau v\le B$ and $v-\tau u\le B$.

Set $y=1-\varphi x$, $a=\varphi-x$, $b=\varphi(1-x)$. Under the four moves, add the following vectors. The first two columns use destination chart $j+1$, the other two $j-1$. The entries follow by substituting $p$ and its four images in the coordinate formula.

| $j$ | $R$ | $SR^{-1}S$ | $R^{-1}$ | $SRS$ |
|--:|:--|:--|:--|:--|
| 1 | $(a,y)$ | $(-x,b)$ | $(-y,1)$ | $(-b,-1)$ |
| 3 | $(-b,x)$ | $(-y,-a)$ | $(-x,-a)$ | $(a,x)$ |
| 4 | $(-1,-b)$ | $(1,-y)$ | $(b,-x)$ | $(y,a)$ |

### The gap $0<x<\tau$

Here $y>0$. At the origin of chart 1 the only possible destination is $(a,y)$. Thus $B\ge a-\tau y=1$. The same conclusion follows by taking a limit of points off all seams.

Take a small positive $u$ and put $v=\max(0,y-x)+\epsilon$ with $\epsilon>0$ small. Consider two points

$$
(3;u,v),\qquad (1;u,v+x-y).
$$

Both are inside the open square for sufficiently small parameters. In chart 3 the first three moves give a negative coordinate if $u<\min(b,y,x)$. The last three moves in chart 1 also give a negative coordinate. The two remaining choices both give $(2;u+a,v+x)$. This leaves at most one partner.

### The gap $2\tau^2<x\le1$

Now $y<0$. At the origin of chart 1 the only possible destination is $(-y,1)$, giving $B\ge1+\tau y=a$. We have $0<1+y<x$ and $1+y<a$. The first strict upper bound follows from $\varphi^2x>2$.

Choose small independent positive $u,v$ and use

$$
(1;1+y+u,v),\qquad(4;u,1+y+v).
$$

These points also lie inside the square. Chart 1 allows only $R^{-1}$ because $v<-y$, $1+y+u<x$ and $v<1$. Chart 4 allows only $SR^{-1}S$ because $u<1$, $1+y+v<x$ and $u<-y$. Both choices give $(0;1+u,1+v)$.

In each argument the two parameters vary over an open set. The points depend on them by different invertible affine maps with the same orientation. They cannot agree identically, even after folding. Choose the parameters off all coincidences and edges. Two distinct points would need the same partner, proving both exclusions.

## A short list of directions

Suppose $k=m/4$ is nonzero modulo $\sqrt5$. The residue map on $\mathbb Z[\varphi]$ sends $\varphi$ to $3$ modulo $5$. Then $x$ belongs to $\mathbb Z[\varphi]$ and its residue cannot be $-1$. With at most 167 cuts, **only ten values of $x$ survive these tests**. Written as $x=A+B\varphi$, the pairs $(A,B)$ are

$$
\begin{gathered}
(-43,27),\ (-30,19),\ (-22,14),\ (-1,1),\ (0,0),\\
(4,-2),\ (12,-7),\ (25,-15),\ (33,-20),\ (46,-28).
\end{gathered}
$$

This is a necessary condition. It leaves the scale open and says nothing about the list when $k$ is a multiple of $\sqrt5$.

### Follow the side directions

Keep the drawing scaled by $m$. Denote its center of rotation by $c=-z^3-x$ and put $u=2is=z^2-z^3$. Use the [endpoint trails](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Centers.md#counting-reflections-at-the-endpoints) for this turn. In brief, a flag is a point with an unoriented line direction. At a corner count, modulo two, the changes between inside and outside as a small circle crosses the two rays in that direction. Let $H$ be the upper half of $mP$ and $D$ the closure of the interior of $H\setminus(T\cup RT)$. Off the edges,

$$
1_H=1_T+1_{RT}+1_D-1_{SD}.
$$

Join each odd flag of $T$ to its rotated image and each odd flag of $D$ to its reflection. The identity leaves precisely the flags of $H$ as odd-degree vertices. Pair incident edges, except one at each odd vertex. Since the mirror direction never turns into a side direction, three trails pair the six flags with direction $iz^j$,

$$
p=z^j(-mh+i\epsilon ms),\qquad (j,\epsilon)=(-2,\pm1),\ (-1,\pm1),\ (0,0),\ (0,1).
$$

Every supporting line along such a trail contains an actual side or a positive length of seam. Indeed an odd flag requires an incident edge, and the only other boundary introduced by $H$ is the mirror.

Give a line through $p$ in direction $iz^j$ the label

$$
b=\frac{-mh-\operatorname{Re}c-\operatorname{Re}(z^{-j}(p-c))}{2s^2}.
$$

Rotation preserves the label. Reflection subtracts $\sin(72^\circ j)/s$, which is $0,\varphi,1,-1,-\varphi$ for $j=0,1,2,3,4$. On the five exterior sides in order $0,1,-1,2,-2$ the labels are

$$
0,\quad x,\quad x-\varphi,\quad \varphi^2 x-\varphi,\quad \varphi^2 x-\varphi-1.
$$

Thus any trail from side 0 to a different side gives $x\in\mathbb Z[\varphi]$, since $\varphi$ is a unit.

### Which ends can pair?

Normalize a flag by $w=z^{-j}(p-c)/u$. A turn preserves $w$, and reflection takes it to $-\bar w-z^j$. For a trail from $p$ to $q$, let $e$ be the parity of the number of reflections, $\delta=(-1)^e$, $n=\epsilon_q-\delta\epsilon_p$, $f=-\delta j_p$ and $g=-j_q$. The reflection rule and substitution of the two endpoints give

$$
\begin{aligned}
\sum_{\ell=0}^4 a_\ell z^\ell
&= w_q-\delta\,\operatorname{conj}^e(w_p)\\
&= 2kn+\frac{-z-xz^{-2}}{1-z}(z^f-z^g)-e z^f,
\end{aligned}
\qquad
a_\ell\in\mathbb Z,\quad \sum_\ell a_\ell=-e.
$$

For the last term use $\overline{c/u}=1-c/u$. The coefficient sum follows because reflection negates the previous sum and subtracts one.

The midpoint $(0,0)$ cannot pair with $(0,1)$. Then $f=g=0$ and, going from the midpoint, $n=1$. Sending $z$ to $1$ modulo five gives $-e=2k-e$, a contradiction. This substitution is valid in $\mathbb Z[z]$ since $1+z+z^2+z^3+z^4$ vanishes at $1$ modulo five and $\varphi=1+z+z^{-1}$.

So the midpoint reaches a different side, giving the claimed integrality of $x$. Now the substitution applies to every trail, since $(z^f-z^g)/(1-z)$ is a Laurent polynomial with value $g-f$ at 1. We get

$$
2kn\equiv(1+x)(g-f)\pmod{\sqrt5}.
$$

The midpoint has $n=\pm1$ on its trail, forcing $1+x$ to be nonzero. Two ends of the same oblique side cannot pair either. For even $e$ they would have $g=f$ and $n=\pm2$. For odd $e$ they would have $g-f=-2j_p$ and $n=0$. Both contradict the congruence.

### Count steps between lines

There are two flags on each of three sides and no pair on the same side. The three trails must therefore join the sides in a triangle. Reflecting the exterior lines connects the other two sides as well. In the coefficient plane of $1,\varphi$, a change of label takes one horizontal or vertical unit step. The resulting connected graph contains

$$
(0,0),\quad(A,B),\quad(A,B-1),\quad(A+B,A+2B-1),\quad(A+B-1,A+2B-1).
$$

Write $W$ for the sum of the two coordinate ranges of these five points. At least $W$ distinct unit edges are needed, by projecting to the two axes. At most two can come from exterior pairs. Every other edge needs two distinct interior lines, each the reflection of the other. A line has only one reflection, so different edges use disjoint pairs. For $M$ interior cuts this yields

$$
|A|,\ |B|\le W\le 2+\lfloor M/2\rfloor.
$$

The checker enumerates this square of integer pairs and applies the angular, residue and width tests. In the last example in the table, $k=2-\tau=\sqrt5/\varphi$ belongs to the exceptional case.

At this exceptional scale, one [affine construction](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Interval.md) gives a short interval of centers. A [piecewise affine construction](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Fan.md) reaches both boundary rays and every direction in between.

## Verify the coordinates

Run `python3 -B exact/seventy.py` from a checkout of <https://github.com/1337isnot1337/pentagon-dissection>. The [checker](https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/seventy.py) checks the move table as affine identities, verifies each drawing by directed boundary cancellation and lists the ten directions. It uses only the Python standard library. Each coordinate row $[a,b,c,d,e]$ stands for $((a+b\tau)+(c+d\tau)z)/e$.

OpenAI Codex derived the two partner obstructions, searched for the drawings and checked their coordinates. Cinna Davis proposed simplifying the four-color dissection. The original 144° construction is by dtq1997 at <https://github.com/dtq1997/polygon-dissection>. If you use this work, please credit OpenAI Codex and Cinna Davis and cite <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Seventy.md>.
