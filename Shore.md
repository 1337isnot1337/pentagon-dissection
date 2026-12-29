# At least 28 cuts for a 144° turn

**OpenAI Codex and Cinna Davis**

If a common mirror exchanges the four colors in pairs and a 144° turn sends one color to a member of the other pair, the drawing needs at least **28 straight interior segments**. The center of the turn is free. The argument tests how a single color could occupy the plane. It uses no limit on how many disconnected pieces that color can have.

## Four tests for one point

Write $T$ for the template, $S$ for the reflection and $R$ for the turn. At an interior point $p$ away from the edges, exactly one of these four points must belong to $T$.

$$
p,\quad Sp,\quad R^{-1}p,\quad R^{-1}Sp.
$$

At an exterior point all four must miss $T$. Suppose we have a list of lines containing every possible edge of $T$. Membership in $T$ is constant on each open cell of this line arrangement. Indeed, two points on the same side of every line can be joined by a segment that crosses no edge.

![Four preimages tested against a possible set of template lines. Two of their cells extend past the border.](https://raw.githubusercontent.com/1337isnot1337/pentagon-dissection/main/figures/Shore.png)

In the example, numbers 1 through 4 follow the displayed order. Cells 3 and 4 extend outside the pentagon. Neither can be part of the template, so exactly one of cells 1 and 2 must be in it. The dark border is the outline of the pentagon. Only the candidate **template lines** separate cells, even where a cell crosses the border. The magnified view shows portions of the two cells in darker pink outside the pentagon.

To reproduce the illustration in the coordinates below, use $a=4\tau$, $p=-6/5+5is/6$ and the nine basic axial lines. Take the exterior sides and the side nodes $D_{-2-\varphi},H_{-2-\varphi},H_{-1-\varphi},H_{-1},V_{-2-\varphi},V_{-2},V_{-1}$. The marked point illustrates the test. The proof uses a short list of points generated from corners, side midpoints and centers.

## Which lines have to be tested?

Use the [support notation](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Support144.md) with $z=e^{2\pi i/5}$, $\varphi=(1+\sqrt5)/2$, $\tau=\varphi-1$, $s=\sin36^\circ$, $h=\varphi/2$. The pentagon has vertices $az^j$ and

$$
S(p)=\bar p,\qquad R(p)=z^2(p-is),\qquad C=(1+z^2)/2.
$$

Suppose there are at most 27 cuts. The [center conditions](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Centers.md) and [pentagram test](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Pentagram.md) leave 347 scales $a\in 2\mathbb Z[\varphi]$. At $a=2$ the [fixed-motion bound](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Facing.md) suffices. This leaves 346.

An axial line has direction $z^j$, a side line has direction $iz^j$, and the five outside sides are free. In each family put a line and its reflection in one node. A possible turn between two lines joins their nodes. On a seam we need two available colors, giving two links from the four possible placements. All statements about line occupancy concern positive lengths.

We need the following local form of the [support bound](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Support144.md).

* The component containing the mirror uses at least nine axial cuts. The forced endpoint lines and all their links stay in that component.
* The component containing the exterior uses at least thirteen side cuts. In the support argument, the signed inputs, degree tests and interval comparisons use only that component. The parity of jumps of $T\cup RT$ also holds within it. Each jump of $T$ is paired with its rotated jump of $RT$ along a link, so restricting to the component preserves cancellation. Splitting a seam in another component cannot help any of these tests.

There are at most five cuts to spare. The next three observations ensure that we capture **every** line of a possible drawing.

### No other directions

A seam in a third direction family gives a template edge on a line $L$ in that family. The four copies occupy $L,RL,SL,SRL$, in four different directions. Indeed the directions of $L$ and $SL$ have disjoint rotation orbits unless the direction is a multiple of 18°. Reflection pairs the lines in this family, so five spare cuts can buy at most four lines.

At $L$ the template gives one bank. A second possible color requires $R^{-1}SL=SRL$, since $SL$ has only one available neighbor in its orbit. Equivalently the turns $SR^{-1}S$ and $R$ send $L$ to the same line. Their outputs differ by the nonzero translation $(1-z^2)(\bar C-C)$, which is parallel to $z$. The image of $L$ would have to be axial, a contradiction.

### No separate side component

The [small-component argument](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Switch144.md) applies. A $D$ node costs one line, an $H$ or $V$ costs two. At cost at most five the degree requirements leave only $D_{b-1},H_b,D_b$. Each outer node of this path has just one link and its seam is symmetric about position zero. The middle node transports one seam to the other by $q\mapsto 2+\varphi-q$. This would give a nonempty bounded set with two centers of symmetry.

### No separate axial component

Every off-mirror axial pair costs two lines, so a separate component could contain at most two pairs. Write $c=\varphi^2$. As in the [crossing argument](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Switch144.md), use

$$
D(k)=\{(0,k),(0,-k)\},\qquad H(k)=\{(2,k),(-2,c-k)\},\qquad
V(k)=\{(1,k),(-1,1-k)\}.
$$

At a fixed label $k$ the cyclic order of possible turn links is

$$
D(k),\ H(k),\ V(1-k),\ V(k),\ H(c-k),\ D(k).
$$

A $D$ pair needs an $H$ pair. An $H$ pair can receive only one link from any fixed $V$ pair, since $1-k\ne c-k$. Two $H$ pairs cannot link. This leaves just the following possibilities.

* A single pair $V(1/2)$, or two pairs $V(k),V(1-k)$. At each label the two lines of directions $1,-1$ have equal occupied sets in the common tangent coordinate $q$. Each line has only the two available banks, so the turn transports the whole set. Reflection sends the sets to the opposite label with shifts $1/2$ and $-1/2$. For a single pair this forces invariance under a shift of $1/2$. For two pairs it forces invariance under a shift of one.
* A $D$ and an $H$ pair with two links. Both $H$ labels must equal one of the opposite $D$ labels. Since their sum is $c$, the two $H$ labels must coincide at $c/2$. Both occupied sets are carried to the same $D$ line without changing $q$. But reflection exchanges them with shift $\tau/2$.

A bounded nonempty seam cannot be invariant under any of these nonzero translations.

## Generating the lists

Since axial cuts other than the mirror occur in pairs, there can be 9, 11 or 13 axial cuts. For each count take all connected axial lists within that budget. Start with the forced nodes $D(0),H(0),H(c),V(-\varphi)$ from the [endpoint argument](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Nine.md). Grow by adding adjacent nodes and require two available links, including repeated links. The [axial enumeration](https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/axial.py) gives the basic nine lines, those nine with $D(c)$, or those nine with $V(0),V(1)$.

Generate side graphs from the outside nodes and the two forced interior nodes $V_{-1},H_{-1}$. Use the signed length conditions of the [side checker](https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/support144.py). Whenever a current node lacks $d$ required neighbors, branch on every choice of $d$ missing neighbors within budget. Every final graph containing the current partial graph contains at least one such choice. When there is no deficit, test the graph and also try every one-node adjacent extension that fits. This covers every connected possibility.

There are 480 candidate graphs of costs 11 through 18. They are only necessary tests. We even keep the small graphs that require extra cuts on their existing lines.

For each combined list $\mathcal A$ of lines, including the exterior sides, keep the source lines

$$
\mathcal D=\{L\in\mathcal A:RL\in\mathcal A\}.
$$

Every edge of $T$ lies on one of these lines since its image is an edge of $RT$. It suffices to test inclusion-maximal lists $\mathcal D$. Adding lines merely allows more cells to have different membership bits. Side and axial directions can be treated separately in forming the maximal lists because the turn preserves each family.

## Testing the four bits

Start with the five vertices, five side midpoints, $0,C,1,-h$. Take three rounds of images by $R,R^{-1}$ and their reflections. Keeping one point from each mirror pair suffices. At each site sample an infinitesimal distance in each direction $(k+1/2)18^\circ$ for $0\le k<20$. None is parallel to a possible edge. At an exact tie on a line, the sign of the direction decides which adjacent cell is being sampled. There are finitely many lines, so sufficiently small positive displacements realize the indicated signs.

For each sample record the four sign words on $\mathcal D$. The [coordinate code](https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/coast.py) computes the four signs for a source line $L$ from the sides of $L,SL,RL,SRL$ containing the original sample. Reflection reverses the chosen normal on axial lines and preserves it on side lines. Assign one Boolean variable to each distinct word. Each interior sample requires the sum of its four entries to be one. Each exterior sample forces all four entries to be zero.

The tests can cover several scales together. Every signed line evaluation is affine in $a$. If both endpoint signs agree, that sign holds between them. An exact zero uses the sector direction. Otherwise the program records the full affine expression and the sector sign. Equal words are then guaranteed to give equal memberships at every scale in the block. Different words may coincide at a particular scale, which can only add constraints. If the sample's interior status is uncertain, omit it. Split a block when the common equations leave any lists unresolved.

A repeated variable in an interior equation is zero. An equation with one remaining variable forces it to one, and one known one forces all the other entries to zero. After propagation, reduce the remaining equations modulo two. A row $0=1$ also certifies impossibility.

| Axial budget | Side budget | Maximal lists | Scale blocks tested | List tests | Surviving scales |
|---:|---:|---:|---:|---:|---:|
| 9 | 18 | 256 | 2 | 512 | 0 |
| 11 | 16 | 55 | 18 | 280 | 0 |
| 13 | 14 | 24 | 8 | 96 | 0 |

With nine axial cuts the [mirror interval equation](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Nine.md) already gives $a=4\tau$ or $2\varphi$. The last two rows start with all 346 scales. Every case leads to a contradiction.

## Verify

Run the [enumeration and sign tests](https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/shore.py) and [independent checks](https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/test_shore.py) from a checkout of <https://github.com/1337isnot1337/pentagon-dissection>. Both use the Python standard library.

```sh
python3 -B exact/shore.py
python3 -B exact/test_shore.py
```

OpenAI Codex developed the short-orbit test and checked the finite cases for Cinna Davis's simplification problem. If you use this argument, please credit OpenAI Codex and Cinna Davis and cite <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Shore.md>.
