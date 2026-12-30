# Nineteen cuts when one mirror exchanges both pairs

**OpenAI Codex and Cinna Davis**

Suppose a regular pentagon is tiled by four congruent finite unions of closed nondegenerate polygons, with disjoint interiors. Suppose also that a single reflection exchanges the tiles in pairs. **At least nineteen straight interior cuts are needed.** We continue a cut through a junction and stop at a gap. The five outside sides are free.

By the [pair reduction](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Classes.md) we can write the tiles as $T,ST,RT,SRT$, with $S$ reflection in the real axis and $R$ a rotation. The [normal argument](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Normals.md) restricts its order $q$. Here is the count, allowing reversal of the turn.

| Turn | Lower bound | Argument |
|:--|--:|:--|
| $72^\circ$ | 19 | The side and mirror counts below |
| $144^\circ$ | 28 | [Intervals along sides and mirrors](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Shore.md) |
| Odd $q>5$ | 25 | [Seven additional lines](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Odd.md) give $q+\varphi(q)+2$, with Euler's totient here. The first order is 15 and the next is 25. |
| $q=20$ | 19 | [Thirteen lines with twentieth-root normals](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Thirteen.md) and [six in other directions](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Moment.md) |
| Even $q>20$ | 21 | [The same moment count](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Moment.md) gives $q/2-5+6$ with $20\mid q$. |

We give the argument for $72^\circ$. In this case a side direction is never parallel to a rotated mirror. We can add the counts for these two families.

## The side directions

Put $z=e^{2\pi i/5}$, $\varphi=(1+\sqrt5)/2$, $\tau=\varphi-1$, $s=\sin36^\circ$ and $h=\cos36^\circ$. The [center restriction](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Seventy.md) lets us scale the pentagon to vertices $mz^j$ so the turn is $R(p)=c+z(p-c)$, where

$$
c=h-x+is,\qquad x=0\quad\text{or}\quad \tau\le x\le2\tau^2.
$$

Use the [side graph](https://github.com/1337isnot1337/pentagon-dissection/blob/main/SideParity.md) with all translated labels divided by $s$. A node $D_t$ is a single line perpendicular to the mirror. Each $V_t$ or $H_t$ is a reflected pair of lines. The exterior nodes are

$$
D_0,\qquad V_x,\qquad H_y,\qquad y=\varphi^2 x-\varphi.
$$

Interior nodes have smaller labels than the exterior node of their type. The possible neighbors are given by the following undirected edges.

$$
D_t V_t,\qquad D_t V_{t+\varphi},\qquad
V_t H_t,\qquad V_t H_{t-\tau},\qquad H_t H_{t+1}.
$$

We recall three facts from the side count. Weights are signed lengths in side units. An interior line can have weight zero if its oppositely facing parts have equal length.

* Signed lengths on the edges sum to zero at interior nodes and to $1/2,1,1$ at the respective exterior nodes. At an exterior node every incident weight is nonnegative. An edge joining two exterior nodes has weight strictly below one.
* A component with an odd cycle needs an interior $D$, two distinct $V$ nodes and two distinct $H$ nodes. There is such a cycle, since an alternating sum on a bipartite component containing $D_0$ cannot cancel the half unit. In particular at least two $D$ nodes are present.
* At least ten interior lines are parallel to sides. In the terminology of the side count, $D_0$ is a leaf and its neighbor is $V_0$.

### When $x=\tau$

Here $y=0$. The only potential neighbors of $V_\tau$ are $H_0$ and $D_{-1}$. The latter carries a weight $f>0$ toward $V_\tau$, hence $-f$ toward $V_{-1}$.

Give $V_{a+b\varphi}$ sign $(-1)^{a+b}$ and $H_{a+b\varphi}$ the opposite sign for integer $a,b$. Sum their signed node equations, using just these labels. Every link between these nodes cancels. Their demands cancel too, since $V_\tau$ is positive and $H_0$ negative. Yet $D_0$ contributes $1/2$ and $D_{-1}$ contributes $2f$. A further interior $D$ must have two neighbors with nonzero weights. Among $V_0,V_\tau,V_{-1}$ only one pair differs by $\varphi$, and it is already linked by $D_{-1}$. We need at least three $D$ and four $V$ nodes.

We also need at least three $H$ nodes. With just two, the odd cycle forces them to be $H_0,H_{-1}$. Sum the balances of the $V$ nodes at integer multiples of $\varphi$. Their demands vanish. The $D$ nodes contribute $1/2$ in total, as the two potential neighbors of each $D$ are either both in that class or both outside. Of the two $H$ nodes, only $H_0$ can contribute, through $V_0$. Its exterior weight cannot be negative.

This gives at least $3+2(4+3)=17$ lines, including the five sides. The [seven mirror lines](https://github.com/1337isnot1337/pentagon-dissection/blob/main/ShortMirrors.md) give at least nineteen cuts.

### When $\tau<x\le2\tau^2$

Suppose at most seventeen lines including the sides occur in the side family. Since there are at least two $D$ nodes, there are at most seven $V,H$ nodes together. We show this is impossible.

Represent each line node by a point or unit edge in a square lattice. Within one component, use a label as origin and write label differences as $a+b\varphi$, corresponding to the integer pair $(a,b)$. This is possible because every step changes the label by an element of $\mathbb Z[\varphi]$. Use

$$
D_t\longmapsto\{t\},\qquad V_t\longmapsto [t,t-\varphi],\qquad
H_t\longmapsto [t,t-1].
$$

These are segments in the lattice coordinates. Adjacent graph nodes meet in this representation. A component with $k$ pair nodes can therefore span at most $k$ steps of lattice distance between any two of its points.

If $D_0$ and $V_x$ are in the same component, then $x=a+b\varphi$ with $|a|+|b|\le7$. Since $0<x<1$, the given range implies $|b|<3$. Trying $b=-2,-1,0,1,2$ leaves only $x=4-2\varphi$. The other endpoint $x-\varphi=4-3\varphi$ is seven steps from zero. All seven available edges must form a shortest path. Only consecutive edges of this path meet. The node graph then has no cycle. Indeed a $D$ can join only two consecutive $V$ edges at their common endpoint, and those two have no direct link. Every other $D$ is a leaf. This contradicts the odd cycle in the component of $D_0$.

Thus $V_x$ lies in a different component. The component of $D_0$ already uses at least four pair nodes. If $V_x$ were the only exterior node of its component, it too would need an odd cycle, costing four more. Hence $H_y$ is in its component. Taking $x$ as origin gives

$$
y-x=\varphi(x-1)\in(-\tau,-\tau^2].
$$

Of the labels $a+b\varphi$ with $|a|+|b|\le3$, only $-2+\varphi$ lies in this interval. But then the other endpoint of $H_y$ is $-3+\varphi$, four steps away. There are at most three edges left. This proves that at least thirteen interior lines are parallel to sides in this case.

## The remaining center direction, $x=0$

Here the ten-line side count suffices if we can force nine cuts parallel to rotated mirrors. The mirror is a single unbroken seam, and all other cuts in its direction family come in reflected pairs. The [mirror count](https://github.com/1337isnot1337/pentagon-dissection/blob/main/ShortMirrors.md) gives at least seven. Suppose there are exactly seven.

### What seven cuts force

For an axial line in direction $z^j$ through $p$ use coordinates

$$
v_j=z^{-j}(p-c),\qquad
k=\frac{1+\operatorname{Im}v_j/s}{3-\varphi},\qquad
r=\frac{\operatorname{Re}v_j+hm+\operatorname{Re}c}{\sqrt5}.
$$

A turn increments $j$ and preserves $k,r$. Reflection negates $j$. At $j=0,\pm1,\pm2$ respectively it takes $k$ to $-k,1-k,\varphi^2-k$ and adds $0,\pm1/2,\pm\tau/2$ to $r$.

On the mirror $(0,0)$ the coordinate $r$ ranges over $[0,W]$, where $W=\varphi m/2$. Let $A,B$ be the portions carrying $T,RT$ respectively. They partition the interval up to finitely many points. Near the left end the inverse rotation is outside, since the real part of $zR^{-1}(-hm)$ is $-hm+\operatorname{Re}((z-1)c)<-hm$. Near the right end the forward rotation is outside, since $z^{-1}R(m)=m-2is$. Thus $A$ starts at the left and $B$ ends at the right.

The four lines $(\pm1,0),(\pm1,1)$ are forced by these two portions and their reflections. Each reflected pair needs another link besides the one from the mirror to supply its second bank. At $(1,0)$ the possibilities are $(2,0),(-2,1),(0,1)$, allowing links from its reflection as well. At $(-1,0)$ they are $(-2,0),(2,1),(0,1)$. The last available reflected pair must serve both lists. The only choice is $(0,\pm1)$.

Now all six off-mirror lines have exactly two possible banks and each carries a single cut. Thus $A$ and $B$ are intervals. On $(0,1)$ the two footprints are $A+1/2$ and $B-1/2$. Indeed $A$ turns to $(1,0)$, reflects to $(-1,1)$ and turns again to $(0,1)$ after crossing the seam. The inverse route from $B$ goes by $(-1,0)$ and $(1,1)$. The two footprints must coincide. Hence $B=A+1$, forcing $W=2$ and $m=4\tau$.

### Four points with only three possible partners

Fold the pentagon across the mirror. Away from tile boundaries a folded point has exactly one representative in $T\cup RT$. The turn pairs these representatives, so distinct folded points must have distinct partners. For a representative $p$ the four possible partner maps before folding are $R,SR^{-1}S,R^{-1},SRS$.

In chart $j$ use the two coordinates

$$
(u,v)=\frac{1}{2s^2}\left(mh-\operatorname{Re}(e^{-i\pi/5}z^{-j}p),
                         mh-\operatorname{Re}(e^{i\pi/5}z^{-j}p)\right).
$$

Since $\varphi m=4$, the five strict inequalities for an interior point are positivity of

$$
u,\quad v,\quad 4-u+\tau v,\quad 4-v+\tau u,\quad 4\varphi^2-u-v.
$$

Substitution gives these changes of coordinates. The first two maps advance the chart by one, and the last two decrease it by one.

| Chart | $R$ | $SR^{-1}S$ | $R^{-1}$ | $SRS$ |
|:--|:--|:--|:--|:--|
| 1 | $(\varphi,1)$ | $(0,\varphi)$ | $(-1,1)$ | $(-\varphi,-1)$ |
| 3 | $(-\varphi,0)$ | $(-1,-\varphi)$ | $(0,-\varphi)$ | $(\varphi,0)$ |

Take $u=1/8,v=1/3$ and $w_i=v+i\sqrt5$ for $i=0,1$. Use the four interior sources $(u,w_i)$ in chart 1 and $(u,w_i+1)$ in chart 3. All their possible partners are in chart 2. The candidate coordinates are

$$
(u+\varphi,w_i+1),\qquad (u,w_i+\varphi),\qquad (u,w_i+1-\varphi).
$$

The second choice with $i=1$ is outside, since $w_1+\varphi>4+\tau u$. The third with $i=0$ has negative second coordinate. The remaining second and third choices coincide since $\sqrt5+1-\varphi=\varphi$. This leaves at most three partners.

All inclusions and exclusions used here are strict. Vary $u,v$ together in a small open neighborhood to avoid boundaries and coincidences of the four folded sources. Within a chart the offsets are distinct. Between charts the inverse coordinate maps have different rotation parts, and reflecting one reverses its orientation. Each forbidden equality thus excludes at most a line. We obtain four distinct folded points with only three possible partners, a contradiction.

This gives nine axial cuts at $x=0$. Adding ten parallel to sides finishes the proof.

OpenAI Codex developed the counting argument for Cinna Davis's simplification problem. If you use it, please credit OpenAI Codex and Cinna Davis and cite <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Nineteen.md>.
