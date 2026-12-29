# At least 66 cuts with the four fixed motions

**OpenAI Codex and Cinna Davis**

Use the regular pentagon with vertices the fifth roots of unity. Write $z=e^{2\pi i/5}$ and

$$
c=(1+z^2)/4,\qquad R(x)=c+z^2(x-c),\qquad S(x)=\bar x.
$$

Suppose a finite union $T$ of nondegenerate closed polygons and its three images $ST,RT,SRT$ tile this pentagon with disjoint interiors. Count a straight interior seam once through a junction, ending it at a gap. The five sides cost nothing. A direct template draws the seams by placing each of its strokes under all four motions.

**The drawing needs at least 66 cuts.** The slopes and number of polygons are unrestricted. If the directions are all multiples of $18^\circ$, a direct template needs at least 21 strokes. With other directions allowed, the [earlier bound of 20 strokes](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Facing.md) still applies.

The proof adds two geometric observations to existing finite checks. One rules out a small group of axis lines. The other rules out exactly nine cuts in a class of lines parallel to the sides. The obstruction in the second argument is an irrational rotation of an interval with its endpoints identified.

## Combining the bounds

Use the labels from [Residues](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Residues.md). At an eligible point $p$, expand $4p\in\mathbb Z[z]$ at $z=1+\eta$ modulo five, ignoring $\eta^2$. If the result is $u+v\eta$, the line through $p$ parallel to $iz^j$ has side label $u$ and the one parallel to $z^j$ has axis label $v-ju+2j$. Lines without eligible points need no label. Rotation preserves these labels. Reflection preserves side labels and negates axis labels.

For the ten directions, combine the first observation below with the [center and side counts](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Grow.md). The center group consists of the lines of axis label zero and side label two. The four images of a stroke stay in the same group.

| Axis labels in use | Center group | Side label 4 | Nonzero axis labels | Total |
|:--|--:|--:|--:|--:|
| Some nonzero | 34 | 23 | 10 | **67 cuts** |
| Same case, template | 11 | 7 | 3 | **21 strokes** |
| No nonzero | 34 | 32 | 0 | **66 cuts** |
| Same case, template | 11 | 10 | 0 | **21 strokes** |

Now suppose a different direction occurs and at most 65 cuts suffice. Use the [four sector tests](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Facing.md). Write $E$ for all axial cuts, $B$ and $Y$ for the side cuts with labels four and two, and $X$ for cuts in directions outside the ten. Other side cuts can be omitted in a lower bound. Then

$$
B\ge23,\qquad E\ge17,\qquad X\ge16,\qquad E+X+Y\le42.
$$

The mirror is a single seam and all other axial cuts pair by reflection, so $E$ is odd. The cuts in $X$ also pair, so $X$ is even. A second new direction family would require $X\ge32$, leaving room for fewer than 17 axis cuts. Thus there is only one.

* If $Y=0$, parity gives $E+X\le41$. For $E\le21$ one has $X\le24$. At $E=23$ or $25$ one has $X\le18$ or $16$, respectively. These are exactly the three excluded axis cases.
* If $Y>0$, then $Y\le9$. The second observation below forces $Y=8$. Now $E+X\le34$, so $E=17$ and $X=16$. The remaining test excludes even $E\le21$, $X\le18$, $Y\le8$.

This proves the bound once we establish the two geometric observations.

## Ten lines for a nonzero axis label

Assume a seam has axis label $a$ or $-a$, where $a$ is nonzero modulo five. Then there are **at least ten supporting lines** of those two labels. Work with their entire rotation and reflection invariant class. No line of the class contains a pentagon side.

Write $Rf(x)=f(R^{-1}x)$ for the action on functions. Call a line active if the indicator of $U=T\cup RT$ has a jump along an open interval. At least one line in the class is active. In fact a seam on the class gives a jump of the indicator $f$ of $T$ there or at an inverse image in the class. Writing $h=f+Rf$ gives $2f=(1-R+R^2-R^3+R^4)h$. Reflection matches the jump supports of $h$ on reflected lines since it exchanges $U$ with its complement in the pentagon up to edges. In a rotation orbit the jumps, transported to the same line, have even multiplicity almost everywhere because $\sum_{j=0}^4 R^j h=2\sum_{j=0}^4 R^j f$. In particular active orbits have at least two active lines, with the same transported jump support in case of equality.

Write $c=(1+z^2)/4$, $\alpha=\operatorname{Im}c$, $\theta_j=2\pi j/5$. For each rotation orbit of active lines take a vertex, labeled by its perpendicular coordinate $t$ in $x=c+z^j(s+it)$ with $s$ real. Reflection of an active line connects its vertex to a vertex of the other label by an edge. The endpoint coordinates satisfy

$$
t+t'=-2\alpha\cos\theta_j,\qquad s'=s+2\alpha\sin\theta_j .
$$

The two ends see opposite indices $j,-j$. Thus the graph is bipartite with minimum degree two and multiplicity at most two.

Suppose there are at most eight supporting lines. There are at most four active edges. Each connected component on two vertices is impossible. The two parallel edges there would have indices $j,-j$ with nonzero $j$. The common, nonempty bounded jump support at either vertex would be invariant up to endpoints under translation by $4\alpha\sin\theta_j\ne0$, by the two different ways of carrying it to the other vertex.

A connected component on four vertices must be a four-cycle by minimum degree. The alternating sum of the four cosines is zero by the equations for $t+t'$. The three possible cosines are $1,(\sqrt5-1)/4,-(\sqrt5+1)/4$. No two different multisets of two of these have equal sums. Thus some two consecutive edges have the same cosine. Their endpoints away from the shared vertex then have the same $t$ and must be the same vertex, contradicting a four-cycle.

The remaining possibility is a component on three vertices, with two doubled links to a middle vertex. These four edges already exhaust the allowance of eight supporting lines. At each leaf both of its lines are active. Each must have a neighbor in its rotation orbit among the supporting lines, because a jump of $h$ needs a jump of $f$ or $Rf$, and this gives a seam after applying $R$ or $R^{-1}$ respectively. A turn adds two to the index $j$ modulo five. Two opposite indices $j,-j$ are neighbors only for $j=\pm1$. Both doubled links must therefore have the same cosine. At the middle vertex there are only two lines with that cosine, so the two leaves coincide. This too is impossible.

Every supporting line in this class has a distinct reflected partner. Thus at least ten lines, and at least ten cuts, are necessary. A direct template needs at least three strokes in the class.

## The side classes away from the boundary

Take any class of side lines invariant under rotation and reflection that contains no pentagon side. If there is a seam on a line of this class, it accounts for at least **eight cuts**. In particular this applies to label 2. Other directions and disconnected polygonal tiles are allowed.

Write $x=c+z^j(s+it)$, so that a side line has fixed $s,j$ and the turn adds 2 to $j$. A vertex represents a rotation orbit with coordinate $s$. Use $\alpha=\operatorname{Im}c=\sin(36^\circ)/4$ and $y=t+\alpha$. A mirror step sends

$$
(s,j,y)\mapsto(s+2\alpha\sin(72^\circ j),-j,d_j-y),
\qquad d_j=2\alpha(1-\cos(72^\circ j)).
$$

In particular at $j=0$ a line is fixed and $y$ is the ordinary vertical coordinate. At other indices the lines pair up, each pair joining two different vertices.

As in the axis argument, use only the lines on which the indicator of $T\cup RT$ jumps. Call such lines active. At least one is active, and these lines are paired by reflection. The support of each jump is a nonempty bounded union of intervals, ignoring finitely many endpoints. At a vertex the active supports have zero symmetric difference, by summing the five rotated indicators modulo two. Thus every vertex in use has at least two active lines. Also each active line needs an actual seam line at one of its neighbors $j\pm2$. This follows by transporting a jump of $T$ or $RT$ to the other placement. There are no exterior sides in this class.

Form the graph of nonfixed active pairs. It is a subgraph of the square lattice since the two positive shifts of $s$ have irrational ratio $\sin(72^\circ)/\sin(144^\circ)=(1+\sqrt5)/2$. In particular there are no parallel edges or triangles. A leaf requires its fixed line to be active. There is no component on two vertices. Indeed both fixed-line supports would be symmetric about zero and would be transported to each other by $y\mapsto d_j-y$ with $d_j>0$. This would give a nonempty bounded support with two different centers of symmetry.

Suppose at most seven cuts suffice. There are at most three active pairs. Three pairs would form a forest needing at least two fixed lines, at total cost at least eight. Thus there are exactly two pairs, in a path with three vertices, with both fixed leaf lines active. These six lines leave at most one more cut. Hence no further nonfixed line can occur. At each leaf index zero needs a neighbor, so the incident pair must use $j=2$ or $-2$. At the middle vertex the two indices must therefore be $2,-2$, which are not neighbors. The middle fixed line is required. There are now seven supporting lines, each with a single cut.

At a leaf the fixed line and the one nonfixed line have identical active supports in $y$, symmetric about zero. Transporting to the middle gives two supports symmetric about $d=d_2$. Their symmetric difference is the active support on the middle fixed line. The latter is also symmetric about zero and therefore is empty. Two distinct reflection centers would otherwise give a nonzero translation preserving a nonempty bounded set. The two middle nonfixed active supports are identical, say $J$.

Every point of $J$, up to endpoints, forces a seam at the same $y$ on the middle fixed line, since it is the only available neighbor. Conversely a color change on that fixed line at $y$ forces a seam on one of the two middle nonfixed lines at $y$ or $-y$. This follows by transporting either adjacent color to its other placement, using reflection first for a reflected color. On the middle nonfixed lines all such seams are active. Indeed for the unreflected two colors to change without a jump of their union would require seams at both neighboring indices. Only one is available. For the reflected two colors use the same argument at the opposite leaf where again only one is available. Thus the fixed-line seam support is exactly $J\cup(-J)$.

Because $J$ is symmetric about $d$ and lies in the vertical range $[-\sin72^\circ,\sin72^\circ]$, it stays above or at $2d-\sin72^\circ>0$. The strict inequality follows from $2d=\sin36^\circ(1+\cos36^\circ)$ and $\sin72^\circ=2\sin36^\circ\cos36^\circ$. The fixed line has a positive gap at the mirror. It needs two cuts, a contradiction.

### Nine is impossible as well

We use signed jumps to prove the stronger alternative **zero, eight or at least ten cuts** in the class. For a line of index $j$ write $F_j(y)$ for the jump of $1_T$ in the direction of increasing $s$ and $H_j(y)$ for the jump of $1_{T\cup RT}$. The five equations in one orbit are

$$
H_j=F_j+F_{j-2}.
$$

An edge from $j$ to $j+2$ in the five-cycle of indices can have $F_j\ne0$ only if both indices carry actual seams. At an unused index there is no such edge. At an orbit with no active indices all $F_j$ vanish, since the five-cycle is odd. As always these statements ignore finitely many points.

In any orbit missing an index, the available edges form a forest of paths. If just two $H$ values are nonzero at a given $y$, the nonzero $F$ values must connect them along the unique available path. To see this, remove edges with zero value. Each remaining path has a nonzero $H$ at each end. At the internal indices the $F$ values alternate sign. Thus the two nonzero $H$ values agree up to a sign fixed by their indices and the available paths. In particular this sign does not depend on $y$ when the same two indices are active. On a fixed line the signed jump $H_0$ is odd about zero, since reflection exchanges the two halves of the coloring. Across a nonfixed pair the signed jumps differ by a minus sign and the change of coordinate $y\mapsto d_j-y$. These rules transport oddness about a center along a chain of two-active-index orbits.

#### A restriction on three intervals

Suppose three active indices at an orbit missing at least one index have supports consisting of one interval each. Suppose the signed jumps are odd about the three respective interval centers. If the centers are distinct, the ratio of the two successive gaps between the centers must be rational.

Indeed the three support indicators have even sum at every ordinary point. The endpoints, counted with multiplicity, must thus occur in pairs. The three nondegenerate intervals must consist of a long interval and the two adjoining intervals partitioning it. One way to see this is to view intervals as edges between endpoints. The resulting loop-free graph has three edges and all degrees even, hence is a triangle. On each of the shorter intervals the signed jump on the long interval is a fixed sign times the signed jump of that shorter interval by the path observation. Therefore the jump on the long interval is odd about its own midpoint and also odd within each half of the partition about that part's midpoint.

If the two parts have lengths $a,b$, compose reflection in each part's midpoint with reflection in the full midpoint. On the interval with endpoints identified this is a rotation by $b$ modulo $a+b$. The signed jump is invariant almost everywhere under this rotation. An irrational rotation cannot preserve a nonconstant function constant on finitely many subintervals. For instance its finite nonempty set of essential discontinuities would have to be invariant. The jump has magnitude one on the long interval and is odd there, so it cannot be constant. Thus $b/a$ is rational. The two gaps between consecutive centers have lengths $a/2$ and $b/2$ in some order.

#### Classification within nine cuts

Write $e$ for the number of nonfixed active pairs and $f$ for the number of active fixed lines. There are at least $2e+f$ cuts. A nonfixed pair of additional supporting lines costs two more. Every leaf in the active graph needs its fixed line active. A two-vertex component was excluded above. Hence with at most nine cuts the only possibilities are as follows.

* **Four pairs.** There can be at most one fixed line. The only possibility is a square in the lattice. A forest would have at least two leaves. The square uses one step of each absolute type 1 and 2 at each vertex. At the corners where the indices are $1,2$ and $-1,-2$ these two lines are not neighbors. Both corners need another supporting line in their orbits. At most one is available.

* **Three pairs.** The graph is a tree with four vertices. At least two fixed lines are needed, and there is no room for any additional nonfixed line. Each leaf edge has absolute type 2 in order to neighbor its fixed line. A star is impossible since there are only two indices of this type. The graph is a path. If only the two leaf fixed lines are active, transport one leaf's symmetric support to the other. The resulting center of symmetry is $2d_2-d_j>0$, where $j$ is the middle link. This contradicts symmetry about zero.

  Otherwise all nine lines carry one cut each. Exactly one internal vertex has an active fixed line. At the other internal vertex the two indices are neighbors, so the middle link has absolute type 1. At the three-active-index vertex the fixed line has only one possible neighbor among its two other indices. Its seam support is exactly its active support. In fact a change between the two unreflected colors with their union unchanged needs both neighbors, and the reflected case follows by reflection on the same fixed line. The same holds at each leaf fixed line. Transport from the two leaves therefore gives three single intervals with odd signed jumps centered at $0,d_2,d_1-d_2$. Their successive gaps $d_2-d_1,d_2$ have irrational ratio because $d_2/d_1=(3+\sqrt5)/2$. This contradicts the three-interval restriction.

* **Two pairs.** The graph is a path. If the middle fixed line is active the two links must have different absolute types. Indeed otherwise the symmetric difference of the two transported supports would be symmetric about both $d_j$ and zero, forcing it to vanish. The leaf of type 1 needs an additional nonfixed pair in order to neighbor its fixed line. This exhausts nine cuts. The extra pair cannot join two existing vertices because the lattice has no triangles or repeated links. Every fixed line has at most one available neighbor, so each has one active interval. At the middle vertex the three signed jumps are therefore odd on single intervals centered at $0,d_1,d_2$, again impossible by the irrational gaps.

  If the middle fixed line is inactive, the two links have the same absolute type since their transported supports coincide. Type 1 would require an additional nonfixed pair for each leaf. These pairs cannot be shared because that would form a triangle. This costs at least ten. Thus the middle indices are $2,-2$. The middle fixed line must be present. Without it two further nonfixed pairs would be needed to neighbor these indices. There is room for at most one extra nonfixed pair, and it could touch at most one vertex of the path. No such pair can actually contribute. At the leaves the two active indices are adjacent and at the middle the two are joined through index zero. Even after adding one index at any one vertex these remain the unique available paths. The $F$ jumps must use just these paths, and everywhere else they vanish. A seam from the reflected colors also requires an $F$ jump on its mirror, so there are no other seams of this class.

  The six active lines now have the same number of runs by transport. On the middle nonfixed lines both ends of a reflected pair have at most one available neighbor once the extra pair is excluded, so there are no inactive portions of those seams. The same holds on the fixed leaf lines. Each of the six lines consequently has a single run within the budget. As in the seven-cut argument, the middle fixed line carries exactly two runs. The total is eight.

This exhausts the possibilities and rules out nine. The proof uses the finite polygonal hypothesis in the three-interval argument. It never bounds the number of components.

## Check the finite inputs

The two geometric arguments above use no enumeration. To replay the finite tests that enter the combination, run these commands from a checkout of <https://github.com/1337isnot1337/pentagon-dissection>. The proofs and certificate descriptions are in [Rays](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Rays.md), [Grow](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Grow.md) and [Facing](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Facing.md).

~~~sh
python3 -B exact/rays.py
python3 -B exact/grow.py
python3 -B exact/facing.py
~~~

OpenAI Codex developed the line and interval arguments for the problem proposed by Cinna Davis. If you use this work, please credit OpenAI Codex and Cinna Davis and cite <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/SixtySix.md>.
