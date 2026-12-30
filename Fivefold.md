# Fewer centers for a 144° turn

**OpenAI Codex and Cinna Davis**

Suppose a reflection exchanges the four tiles in pairs and a 144° turn takes one tile to a tile in the other pair. How many different places can the center of the turn be if we want to improve on 168 cuts?

The [first width tests](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Pentagram.md) left 24,775 possible centers. Using all five rotations of each strip at once and counting the available intersections in each direction reduces that list to **14,021**. If every cut follows a side or an axis of the pentagon, **12,662** remain.

| Cut budget | Previous tests | Fivefold symmetry | All directions, with line counts | Only the ten standard directions |
|---:|---:|---:|---:|---:|
| 27 | 347 | 287 | 112 | 112 |
| 52 | 2,396 | 1,730 | 785 | 774 |
| 167 | 24,775 | 17,910 | **14,021** | **12,662** |

These tests give necessary conditions. For instance, the 112 survivors in the first row are all ruled out by a [separate test near the corners and side midpoints](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Shore.md).

## Which widths matter?

Use the notation of [the pentagram argument](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Pentagram.md). In particular $z=e^{2\pi i/5}$, $\varphi=(1+\sqrt5)/2$, $\tau=\varphi-1$, $p=\tau/2$ and $\delta=\sqrt5/2$. The regular pentagon $P$ has vertices $z^j$. After the [center normalization](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Centers.md) the full pentagon is $aP$ and the center of the turn is $(1+z^2)/2$. We have

$$
a=A+B\varphi\ge\varphi,\qquad a'=A-B\tau,\qquad A,B\in2\mathbb Z.
$$

The change $z\mapsto z^2$ sends the outer boundary to a star at signed scale $a'$. Both drawings use the following accounting. A support is an infinite line containing a positive length of interior seam. Mark the occupied lines in each orbit of five lines under the turn. The offsets arising from a consecutive pair of marks give an interval. Taking the union of these intervals in each group of parallel or rotated directions gives a family of strips and its four rotations. Within a group the cost is just the length of the union, once. Different groups may be counted separately even when their images in the star have coincident directions. We will keep the original direction groups.

In the ordinary drawing the strips cover $(a-1)P$. Put

$$
c=\cos18^\circ,\qquad c^2=(2+\varphi)/4,\qquad \beta=(1+c^2)/2\ge c.
$$

Give the group of lines parallel to a mirror of $P$ weight $c$, and all other groups weight one. Let $U$ be an upper bound for this **weighted** ordinary cost in units of $\delta$. Let $V$ bound the **unweighted** cost in the star, in the same units. We claim

$$
a\le 1+\sqrt5 U,\qquad
-3-7\varphi/2-2\varphi^2 V\le a'\le 2+9\varphi/2+2\varphi^2 V.
$$

The bounds on $a'$ follow directly from the triangle in the star. Here is the improved ordinary test.

### Five strips at a time

For a side normal $e$ of $P$ and a unit vector $n$, write $\theta\in[0,18^\circ]$ for the smallest angle from $n$ to any of $\pm z^j e$. Then

$$
\sum_{j=0}^4 |e\cdot z^j n|=2\varphi\cos\theta.
$$

Indeed we can take $e=1$ and $n=e^{i\theta}$. The five signs are $+,+,-,-,+$ up to zero projections. Adding the five terms gives the formula. For strips running parallel to mirror axes the angle is $18^\circ$.

Suppose $a-1>2\delta U$. Enlarge the strips a little, preserving the orbits, so their weighted cost is still below $(a-1)/2$. For each individual strip take its unit normal $n_i$, middle offset $t_i$ and enlarged width $w_i$. Choose signs to maximize

$$
|v|^2-\sum_i\epsilon_i w_i t_i,\qquad
v=\tfrac12\sum_i\epsilon_i w_i n_i.
$$

For each side normal the absolute projection of every such $v$ is less than $\varphi(a-1)/2$, by the five-strip formula. Thus $v$ is inside $(a-1)P$. On the other hand, flipping sign $i$ gives $\epsilon_i(n_i\cdot v-t_i)\ge w_i/2$. This misses every original strip, a contradiction. The sign argument is the one in the [proof of the plank bound](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Pentagram.md#width-needed-to-cover-a-convex-region).

Even taking $U=V=\lfloor(M-2)/2\rfloor$ with the old estimates on cost improves the count. Here $M$ is a budget on maximal straight interior cuts.

## Accounting for the actual lines

Write $s$ for the number of interior supports parallel to pentagon sides, $2l+3$ for the number parallel to mirror axes and $o$ for the number in all remaining directions. We have $s+2l+3+o\le M$. Use the [side and axial coordinates](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Support144.md).

### Side directions

Let $d,h,v$ be the counts of interior nodes of types $D,H,V$, so $s=d+2h+2v$. Each $D$ is a single line. Each $H$ and $V$ is a pair of reflected lines.

For one mark, let $x$ be the offset of its line measured on the normal $z^j$ in coordinates centered on the turn. Its reflection has offset $y$ measured on $z^{-j}$. Charge the segment between $x$ and $y$ to this reflected pair just once. Indeed two consecutive marks have the same $x$. Their contribution to the strip union is the interval between their two values of $y$, which lies within the union of the two charged segments. A $D$ has $x=y$. For an $H$ or $V$, the charge in units of $\delta$ is

| Type | Ordinary | Star |
|:--|--:|--:|
| $H$ | $p$ | $\varphi/2$ |
| $V$ | $1/2$ | $1/2$ |

To see this, project the mirror displacement $u=(z^2-z^{-2})/2$ onto $z^j$, with $j=2$ for $H$ and $j=1$ for $V$. In the star replace $z$ everywhere by $z^2$. The normal $1$ stays fixed, so the two lines still exchange offsets.

The two forced nodes $H_{-1}$ and $V_{-1}$ have the same starting offset. Their ordinary segments go the same way, so one lies inside the other. This saves $p$. The side contributions are at most

$$
U_s=p(h-1)+v/2,\qquad V_s=(\varphi h+v)/2.
$$

### Axial directions

Here $l\ge3$ because at least nine axial supports are needed. The axial count is odd since only the mirror itself is fixed. We prove that the following allowances suffice.

$$
U_a=c^2(l-\tau^2),\qquad V_a=\beta(l-1).
$$

Use the axial labels $k$ from [the support proof](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Support144.md#lines-parallel-to-the-mirror-or-its-rotations). In cyclic order $j=0,2,-1,1,-2$, reflection changes $k$ to $b_j-k$, where

$$
(b_j)=(0,\varphi^2,1,1,\varphi^2).
$$

The interval from a consecutive pair is the interval between the corresponding reflected offsets, up to a common reversal. Measure lengths temporarily in units of $c\delta$. In these units the five endpoints for one orbit are, up to a common translation and reversal,

$$
(0,1,\tau^2,\tau^2,1)\quad\text{or}\quad(0,\tau,\varphi,\varphi,\tau)
$$

in the ordinary drawing or the star respectively. Indeed one unit of $k$ has length $|u|(3-\varphi)/2$ in ordinary coordinates and $|\sigma(u)|(2+\varphi)/2$ after the substitution $\sigma(z)=z^2$. Dividing by $c\delta$ gives $\tau^2$ and $\varphi$.

Let $n$ count the occupied axial orbits. We bound the union of intervals in two ways.

1. An orbit with $m$ marks costs at most $m-1$ in these units. Unless all five are marked there are at most $m-1$ consecutive pairs, each of cost at most one. For all five use the full span. We save more on two specific orbits. The [mirror endpoint argument](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Nine.md#locating-the-four-pairs) forces the following marks independently of the count of other lines. The table gives the saving from $m-1$, allowing every subset of the two optional marks.

| Orbit $k$ | Forced indices $j$ | Ordinary saving | Star saving |
|:--|:--|--:|--:|
| $0$ | $0,2,-2$ | $1$ | $1+\tau^2$ |
| $\varphi^2$ | $2,-1,-2$ | $1+\tau^2$ | $1$ |

For example, in the second row the three forced marks span a single interval of length $\tau$ in the ordinary drawing. Adding a fourth mark gives at most the whole span of one. The other entries follow from the same two lists of five endpoints. We may bound the total by $2l+3-n-2-\tau^2$ in both drawings.

2. Reflected lines occupy the same supports. Consequently every interval endpoint is among $n$ offset values. Every covered gap between successive endpoints has length at most one. Among these values we know three, at labels $0,\varphi^2,-\varphi$. The last is the reflection of the forced $(-1,\varphi^2)$. Their span is $1+\tau$ in ordinary coordinates and one in the star, since the three star labels are $0,\tau^2,\tau$. Thus at least two gaps have combined length at most that span. Compared with $n-1$ this saves at least $\tau^2$ or one respectively.

In the ordinary drawing the mean of the bounds is $l-\tau^2$. In the star, if $n\le l+1$ use the second bound and otherwise use the first, giving at most $l-1$. Restoring the unit $c\delta$ and the ordinary weight $c$ proves the allowances.

### Other directions

If $o=0$ the contribution vanishes. Otherwise we can allow $(o-2)/2$ in each drawing. Indeed reflection pairs the remaining direction groups without fixed groups. A direction equal to its reflection modulo turns would already be a side or axial direction. There are at least two groups. Applying the [two counts of strip widths](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Pentagram.md#how-a-pair-of-lines-gives-a-plank) just to these groups gives at most $o-n$ and $n-2$ for $n$ occupied orbits. There are at least four actual lines, since a template line and its turned image in one such group have two distinct reflected companions.

## How many lines in each direction?

Use the four trails of endpoint flags in [the center proof](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Centers.md#counting-reflections-at-the-endpoints). A flag specifies a point and an unoriented line direction. Reflection edges in the trails use disjoint pairs of flags. Each endpoint of such an edge has an odd change on the boundary of the auxiliary polygonal set $D$ from that proof. It must therefore be the intersection of two nonparallel supports, allowing the outer sides too. A flag in the middle of an uninterrupted boundary line would have two or zero boundary rays along it.

If there are $q$ parallel interior supports in one direction, each contains at most $M-q$ intersections with other interior supports and at most two intersections with the outline. For a side direction the parallel outside side can supply at most the same number of flag positions. Thus one direction has capacity

$$
(q+e)(M-q+2),
$$

where $e=1$ for a side direction and zero otherwise. Reflection exchanges the directions indexed by $j$ and $-j$. Each reflection edge at $j=0$ uses two positions in that direction. For a pair of distinct directions each edge uses one position in each.

Here are the minimum capacities required **per direction**. They come from the absolute values of the three coefficients in the [side trails](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Centers.md#the-three-side-trails) and the four noncentral coefficients in the mirror trail. The sign and conjugation in a trail step can exchange the indices $j,-j$ but preserve the pair.

| Direction | $q$ | Required capacity |
|:--|--:|--:|
| $i$ | $d$ | $2\min(\lvert 4A+2B\rvert,\lvert 4A+2B-1\rvert)$ |
| $iz^{\pm 2}$ | $h$ | $2\lvert A+3B\rvert$ |
| $iz^{\pm 1}$ | $v$ | $2\lvert A-2B\rvert$ |
| $z^{\pm 1}$ | $r$ | $2\lvert A+2B\rvert$ |
| $z^{\pm 2}$ | $t$ | $2\lvert A+B\rvert$ |

We take the smallest $q$ satisfying each capacity test. From the forced lines we also have $h,v,r\ge1$, $t\ge2$. The mirror and these oblique axial lines require $l\ge r+t-1$.

## Reproduce the count

The [program](https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/orbit_width.py) adds the three groups' allowances. It needs only a few choices for the line counts.

* For $s\le12$ the [enumeration of side supports](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Support144.md#enumerating-small-graphs) requires $s=11$ or $12$, with $(d,h,v)=(s-10,3,2)$. A further component cannot use just one support because every interior $D$ needs a neighbor. Discard counts that violate a capacity.
* For $s\ge13$ take the least $d,h,v$ allowed above and $s=\max(13,d+2h+2v)$. To allow for unused lines, use the following equivalent side bounds before inserting those minima.

$$
U_s=(s-d)/4-(2-\varphi)h/2-p,\qquad
V_s=\varphi(s-d)/4-pv.
$$

Extra axial lines improve the allowances by $c^2/2$ and $\beta/2$ per line, both larger than the respective side rates $1/4$ and $\varphi/4$. If only the ten standard directions occur, assign all remaining budget to the axial lines, even allowing half-integral $l$ as an upper estimate. If other directions occur they have rate $1/2$ after the one-unit deduction. Assign as much as possible to them while respecting the minimum $l$ and $o\ge4$. In each case both bounds increase under the stated relaxation.

From a checkout of <https://github.com/1337isnot1337/pentagon-dissection>, run

~~~sh
python3 -B exact/orbit_width.py 27 52 167
python3 -B exact/test_orbit_width.py
~~~

The [tests](https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/test_orbit_width.py) evaluate the projections in the quadratic field and check every subset of five axial marks. The center count itself uses integer comparisons.

OpenAI Codex developed the fivefold strip test and the line counts for Cinna Davis's simplification problem. If you use this work, please credit OpenAI Codex and Cinna Davis and cite <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Fivefold.md>.
