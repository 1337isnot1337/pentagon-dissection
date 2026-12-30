# How far can a 72° center lie from the mirror?

**OpenAI Codex and Cinna Davis**

A 72° turn and a common mirror allow [a continuous interval of center positions](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Interval.md). Even so, a budget on straight cuts leaves only finitely many possible **distances from the mirror**. This holds with arbitrary slopes and disconnected tiles. A center at one of these distances need not work.

Use the [72° coordinates](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Seventy.md) with $z=e^{2\pi i/5}$, $\varphi=(1+\sqrt5)/2$, $\tau=\varphi-1$, $p=\cos72^\circ=\tau/2$, $h=\cos36^\circ=\varphi/2$ and $s=\sin36^\circ$. Write $P$ for the pentagon with vertices $z^j$. After relabeling, the center in a pentagon of circumradius one is

$$
\frac{h-x+is}{m},\qquad
m=4(A+B\varphi)>0,\qquad A,B\in\mathbb Z,\qquad
x=0\ \text{or}\ \tau\le x\le 2\tau^2.
$$

The distance in question is $s/m$. We call $x=0$ the isolated ray and the other directions the sector. Set $m'=4(A-B\tau)$.

## Bounds and count

Let $M$ bound the maximal straight interior cuts and put $N=\lfloor(M+3)/2\rfloor$ and $B_0=4\varphi^3(N+h)$. We obtain

$$
m\le 2\tau+2(3-\varphi)N,\qquad |m'|\le 2B_0.
$$

In the sector we can replace the first $2\tau$ by $12-7\varphi$. The map $(A,B)\mapsto(m,m')$ is invertible, so the number of possible distances is $O(M^2)$. We use several further restrictions below.

| Cut budget | Initial box | Isolated ray | Sector | Either | With $x\notin\mathbb Q(\sqrt5)$ |
|---:|---:|---:|---:|---:|---:|
| 27 | 1,280 | 112 | 777 | 777 | 128 |
| 52 | 3,997 | 339 | 2,477 | 2,477 | 406 |
| 167 | 38,393 | 3,255 | 25,077 | 25,077 | 3,839 |

The columns count distances, once each. Here every distance surviving the ray tests also survives some sector test. The last column counts a subset of the sector column. The three known examples [at 463, 517 and 2,235 cuts](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Seventy.md) all pass these distance tests even at budget 167.

## Two tests with the same strips

Scale up by $m$ and take the turn center $C=-z^3-x$ as origin. The turn and mirror now act by

$$
R(w)=zw,\qquad S(w)=\bar w-u,\qquad u=z^2-z^3.
$$

In these coordinates the pentagon is $mP-C$. There are at most $M+5$ support lines, including the sides. We apply the [parity and strip argument](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Pentagram.md#how-a-pair-of-lines-gives-a-plank) with the new turn. Here is the form we need.

Let $H$ be the winding parity of the outer boundary and $f$ that of the first tile. We have $H(w)=f(w)+f(R^{-1}w)+f(Sw)+f(R^{-1}Sw)$ modulo two away from boundaries. Add the equations at $R^j w$ over the five indices. The direct terms cancel in pairs. If the sum of the five $H$ values is odd, a segment from $y_j$ to $y_j+u-R^{-1}u$ must cross a boundary of the first tile for some $j$, where $y_j=z^{-j}\bar w-u$. This means both a line and its turned image are occupied.

For each group of directions modulo the turn, group the lines into rotation orbits. Mark the occupied positions on each orbit. As in the linked proof each consecutive pair of marks supplies a strip and its four rotations. The strip endpoints in a common projection are the two reflected offsets, up to a common sign. Count the width of the union of the intervals for this group, once. Sum over groups to get $W$. If $b$ lines are marked in $n$ occupied orbits and $g$ groups then

$$
W\le |u-R^{-1}u|\min(b-n,n-g).
$$

Indeed an orbit with $l$ marks costs at most $l-1$ displacement lengths. The second bound counts the gaps between the reflected offsets. In the sum over all groups there are at most $n$ distinct endpoints since reflection permutes the marked lines. The same bounds apply to any subcollection of direction groups closed under reflection.

There are at least two groups because the mirror and the outer sides have different directions modulo the turn. Thus the factor after the displacement length is at most $N$. Using all five exterior lines allows the test segments to cross them.

### Ordinary pentagon

Here $|u-R^{-1}u|=3-\varphi$. The five samples are all inside the translated pentagon whenever $w$ lies inside $(m-d)P$, provided $m>d$ and $hd\ge\max_j(-z^j\cdot C)$. The maximum is $\max(1-hx,p(1+x))$, by projection onto the five roots. Thus $d=2\tau$ suffices on the ray and $d=p(1+2\tau^2)/h=12-7\varphi$ suffices in the sector.

By the [fivefold strip bound](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Fivefold.md#five-strips-at-a-time), $m-d\le 2W$. This proves the ordinary estimate.

### Star and shifted tips

First suppose $x\in\mathbb Q(\sqrt5)$. Use $\sigma:z\mapsto z^2$ on $K=\mathbb Q(z)$ as in the [star test for arbitrary slopes](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Pentagram.md#why-the-star-test-allows-arbitrary-slopes). The new turn multiplier is $z^2$ and the displacement length is $D=2+\varphi$. Write $t=|m'|$ and $x'=\sigma(x)$. Negate the picture if $m'<0$.

The five outer boundaries for the parity sum are now upright stars of scale $t$ with centers $z^j(X+i\eta)$, where $X=\operatorname{sign}(m')(p+x')$ and $|\eta|=\sin72^\circ$. Replace the centers by $Xz^j$. Each change of parity crosses one of the five translated edge lines. The five strips for one translation, with their rotations for the other translations, cost at most

$$
|\eta|\sum_{j=0}^4|\sin(72^\circ j)|=hD.
$$

Thus points of odd parity for the new centers are covered at cost $W_*\le D(N+h)$ per rotation. This notation includes the strips accounting for the change of centers.

For a star of center $a$ the five line tests are $z^j\cdot(w-a)<pt$. Winding parity is odd in exactly the five tips, where precisely one test fails. In particular the right tip has $1\cdot(w-a)>pt$ and $z^{\pm1}\cdot(w-a)<pt$. A right tip of horizontal altitude $H$ has minimum width $2pH$.

A line meeting at most $k$ of the five rotated open copies of a test triangle lets us charge at most $kW_*$ to that triangle. This is the [projection multiplicity argument](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Pentagram.md#width-needed-to-cover-a-convex-region) followed by the plank theorem. For several triangles we can add their minimum widths and use the largest number of open rotated copies met by a single line, counting all the triangles together.

## A uniform bound for five translated stars

### Nonnegative $X$

Use the whole right tip of the star centered at $X$. Throughout it the real side test fails for every star. Put

$$
U=pt-z\cdot w,\qquad V=pt-z^{-1}\cdot w.
$$

The chosen tip has $U,V>-pX$. Among the other four stars the ones with centers $Xz,Xz^2$ contribute precisely when $V>hX$, and the conjugate pair of centers contributes precisely when $U>hX$. Thus the parity sum is odd.

The five rotated tips are contained in the five tips of the concentric star of scale $t+X$. A line meets at most two open tips, since three would require at least six crossings of the five star edges. Hence $2p(1-p)t\le2W_*$. Since $D/[p(1-p)]=4\varphi^3$, this gives $t\le B_0$.

### Negative $X$

Write $X=-L$ with $L>0$. We use three triangles. Each has apex on the right, a vertical base and sloping sides with normals $z,z^{-1}$.

* For $L<pt$, take the right tip of the concentric star of scale $r=t-L/p$. Call it the inner triangle. Every non-real side test holds in all five stars, since $pr=pt-L$. The real test fails in the star at $-L$. The other four real tests occur in equal pairs. The parity sum is odd. This triangle alone gives $r\le B_0$.
* Take the triangle with apex $t-Lz^2$ and altitude $H=(1-p)\min(t,L/(2p))$. Take also its reflection in the real axis. We call these the two outer triangles.

The first outer triangle is the right tip at $-Lz^2$, possibly shortened at the base. In its interior the real test fails for every star, and

$$
pL<U<L,\qquad -hL<V<pL.
$$

Indeed $U,V$ start at $pL,-hL$ and each increases by at most $2pH\le(1-p)L$. The lower thresholds on $(U,V)$ for the five right tips at centers $-Lz^j$, in index order, are

$$
(pL,pL),\ (L,-hL),\ (pL,-hL),\ (-hL,pL),\ (-hL,L).
$$

Exactly the third tip contributes. Reflection gives the odd parity of the second triangle.

A line meets at most two of the five rotations of **one** outer triangle. Its circumdisk has radius $d=H/(1+h)$ and center at distance at least $t+hL-d$ from the origin. The minimum projection span of any three vertices of a regular pentagon of radius $R$ is at least $(1-p)R$. Indeed the triangles of consecutive vertices have minimum altitude $(1-p)R$ and the others have larger minimum altitude. Here

$$
2d\le(1-p)(t+hL-d).
$$

It suffices to check $L=2pt$, since $H/(t+hL)$ is largest there. The inequality reduces to $5\varphi\ge8$. So no line meets three open disks. For $L\ge pt$ already $H\ge(1-p)t/2$, and this one triangle gives $t\le2B_0$.

### Counting all three triangles together

Suppose $0<L<pt$. The sum of their altitudes is exactly $(1-p)t$. We claim a line meets at most four of the fifteen rotated open triangles, counting all three kinds.

If it misses all inner triangles this follows from the two outer disk bounds. Otherwise choose the sign of the normal so the line has nonnegative offset. By rotation and reflection let its normal have angle $\alpha\in[0,36^\circ]$ from the real axis. The line offset is strictly below $r\cos\alpha$. If it meets two inner triangles, the offset is below $r\cos(72^\circ-\alpha)$. To see the second bound, the second largest projected apex is at this level. Every projected base vertex is at most $r(p\cos\alpha+s\tau^2\sin\alpha)$, no larger than that second apex.

The two outer triangles at index $j$ lie in the disk of radius $L$ about $tz^j$. For $j=0$ their projection is at least $t\cos\alpha-L\ge r\cos\alpha$. For $j=\pm2$ it is at most $-pt+L<0$. This leaves only $j=1,-1$.

* If two inner triangles are met, index $1$ is excluded as well. Its projections are at least $t\cos(72^\circ-\alpha)-L\ge r\cos(72^\circ-\alpha)$. There are at most two outer triangles left.
* If just one inner triangle is met, a line cannot meet both outer triangles of index $-1$. Rotate that pair back to the horizontal. The line normal now has angle between $72^\circ$ and $108^\circ$, so the absolute slope of the line is at most $\tan18^\circ$. The two triangles have horizontal spread $H=\sqrt5 L/2$ and vertical separation $2s\tau^2L$. But $H\tan18^\circ=s\tau L<2s\tau^2 L$. Hence at most three outer triangles can be met.

The three minimum widths therefore sum to at most $4W_*$, proving

$$
2p(1-p)t\le4W_*,\qquad t\le 2B_0.
$$

We also obtained $t\le B_0+\max(0,-X)/p$ from the positive case and the inner triangle. When $L\ge pt$ the latter inequality is automatic.

## If the horizontal parameter is outside the quadratic field

For $x\notin\mathbb Q(\sqrt5)$ we can separate the five test regions. We prove the stronger bound

$$
|m'|\le 2\varphi^3(M+5).
$$

This is at most $2B_0$. This case needs care because an edge need not have a direction in $K$.

Work on polygonal chains modulo two as in the [arbitrary-slope construction](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Pentagram.md#why-the-star-test-allows-arbitrary-slopes). Write every complex coordinate as $a+ub$ with $a,b$ real. Choose a basis over $\mathbb Q(\sqrt5)$ for the finite span of these real coordinates and $1,x$, including $1,x$ in the basis. Send $1$ to $1$ and $x$ to a large positive number $J$. Apply $\sigma$ to the coefficients in the basis expansions and send $u$ to $\sigma(u)$. Since $u^2\in\mathbb Q(\sqrt5)$ and $K=\mathbb Q(\sqrt5)+u\mathbb Q(\sqrt5)$, the resulting additive map $F$ satisfies $F(kw)=\sigma(k)F(w)$ for $k\in K$ and commutes with conjugation. Thus $F$ intertwines the centered motions with their new versions.

Use five disjoint disks about $Jz^j$ of large fixed radius. We can keep a listed point within bounded distance of $Jz^j$ precisely when the point is in $K+x\sigma^{-1}(z^j)$. Indeed on the other real basis elements choose generic real multiples of $J$ so that every other listed point avoids these five leading coefficients. Only a finite list of endpoints, subdivisions and inverse images of those points is required. Radii can be chosen before increasing $J$.

The outer chain becomes a star of signed scale $m'$ centered at $J+z$. Throughout one of its open tips only that star contributes to the five-sample parity sum, by separation. The test width is $2p(1-p)t$ for either sign of $m'$. All test segments and their rotated images lie within the five disks.

* On a line of direction in $K$ (parallel to some nonzero vector of $K$), send segments to straight segments between their images. These assignments are equivariant and respect subdivision because intermediate collinear points cancel modulo two, even if the order changes. With $b$ such support lines including the exterior, their total representative strip cost is at most $bD/2$ by the two counts above. A line meets at most two of the five widely separated rotated tips. Thus their charge to this test is at most $bD$.
* For any other direction, each line contains at most one point of each of the five displayed cosets. Its stabilizer in the motion group is trivial. A nonidentity translation has displacement in $K$, a nonidentity rotation cannot preserve a line, and each reflection or glide has invariant directions parallel to elements of $K$. So we can choose a representative line in each orbit and transport paths from it unambiguously.

For the second case pull the finitely many required endpoints and subdivision points back to their representative. Protect the inverse images of the test disks under all the finitely many transports by using larger disks with the same centers. The centers are permuted up to bounded shifts by every fixed transport. Inside the enlarged disk of index $j$, draw the path from the one possible retained point along a line of normal $z^j$ to the outside. Join all paths to one anchor for that representative outside all disks, keeping these continuations outside. Endpoints already outside also have paths to the anchor avoiding the disks. Replace a segment by the sum of its two endpoint paths and transport the rule. Subdivision holds since the intermediate path occurs twice. Endpoints agree across directions by equivariance of $F$. Thus closed chains remain closed and the parity identity holds by additivity of winding. Inside each test disk there is at most one line per original support, with the indicated radial normal. An unused line can be assigned an arbitrary offset and transported by the same rule.

Here is the cost of these local lines. Use the pair consisting of an original line and a disk index as one mark. The new turn multiplier is $r=z^2$. A turn advances the disk by two indices and reflection negates the index. Index a turn orbit of pairs starting in disk zero, so mark $k$ is in the disk about $Jr^k$ and has normal $r^k$. Let $a$ be its offset, common to the five possible marks in that orbit. Write $u_*=\sigma(u)$. The reflected offset is

$$
a_k=a+1\cdot r^{-k}u_*,
$$

where the dot denotes the real inner product. For the test point near $J$, the sample $y_j$ is near $Jr^{-j}$, so a hit requires $j+k=0$ modulo five. Consequently the strip for two consecutive marks is simply the interval between $a_k$ and $a_{k+1}$ in the real projection. As in the side count for [144°](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Fivefold.md#side-directions), cover it by the segments from $a$ to the two endpoints. Each reflected pair of marks charges the same segment twice, so count half the sum. For one original line, summed over its five disks and divided by two, the charge is

$$
\frac{|u_*|}{2}\sum_{k=0}^4|\sin(72^\circ k)|=hD<D.
$$

Together all supports cost at most $D(M+5)$. The plank bound now gives $2p(1-p)t\le D(M+5)$ as claimed.

## The isolated ray has additional gaps

For $x=0$ we get a stronger ordinary restriction. The possible scales are in short intervals

$$
j(3-\varphi)\le m<j(3-\varphi)+2\varphi-3,\qquad j=2,3,\ldots
$$

Here is a proof by pairing points. Use the [corner charts](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Seventy.md#two-points-cannot-share-a-partner) before translating the center to the origin. Write $b=\varphi m$. A site $(j,u,v)$ in chart $j$ is interior exactly when all five quantities

$$
u,\quad v,\quad b-u+\tau v,\quad b-v+\tau u,\quad \varphi^2b-u-v
$$

are positive. Folding at the mirror gives a pairing off the boundaries. Any collection of distinct sources needs at least that many possible partners. Below the sources vary over an open set. Distinct charts have different rotation matrices and the same orientation. Within a chart the offsets differ. Thus we can avoid all coincidences after folding and all the finitely many edges.

First take a point $(3,u,v)$ with $0<u<\min(b,\varphi)$ and $v$ approaching zero from above. The chart table leaves only the destination $(2,u+\varphi,v)$. Taking limits gives $b\ge\min(b,\varphi)+\varphi$, hence $b\ge2\varphi$.

Take $0<u<1$, $0<v<\tau$, and $w_i=v+i\sqrt5$. Suppose an integer $n\ge0$ satisfies

$$
n\sqrt5+1+v-\tau u<b<n\sqrt5+\varphi+v-\tau u.
$$

Use the $2n+2$ sources $(1,u,w_i)$ and $(3,u,w_i+1)$ for $0\le i\le n$. The lower bound makes them interior. Their only possible partners, all in chart 2, have coordinates

$$
(u+\varphi,w_i+1),\qquad (u,w_i+\varphi),\qquad
(u,w_i+1-\varphi)=(u,w_{i-1}+\varphi).
$$

The second option at $i=n$ and the third at $i=0$ lie outside. This leaves at most $2n+1$ partners. For instance, $m=28-16\varphi$ gives four sources and just three possible partners with $n=1$, $u=3/10$ and $v=1/10$.

Varying $v-\tau u$ over $(-\tau,\tau)$ rules out the entire interval $n\sqrt5+\tau^2<b<(n+1)\sqrt5$. The lower endpoint has odd $\varphi$ coefficient $2n-1$, whereas $b\in4\mathbb Z[\varphi]$. Dividing the remaining intervals by $\varphi$ gives the claim. The cases $j=0,1$ are below $b=2\varphi$.

## Reproduction

The [enumerator](https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/scales.py) first uses the box in $(m,m')$. The identity $4B\sqrt5=m-m'$ bounds the integer $B$ and each of the four inequalities gives a bound on $A$. It then applies the ray and sector tests separately.

* On the ray $X=\operatorname{sign}(m')p$, so the sharper conjugate test gives $t\le B_0$ for positive $m'$ or $t\le B_0+1$ for negative $m'$.
* When $A+3B$ is nonzero modulo five, [the endpoint calculation](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Seventy.md#a-short-list-of-directions) gives a short list of possible $x\in\mathbb Z[\varphi]$. We apply the sharper conjugate test to each sector entry. When $A+3B$ is zero modulo five we retain the whole sector subject to the box and the improved ordinary bound. The count for parameters outside the quadratic field also uses the separate disk bound.

From a checkout of <https://github.com/1337isnot1337/pentagon-dissection>, run

~~~sh
python3 -B exact/scales.py 27 52 167
python3 -B exact/test_scales.py
~~~

The [tests](https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/test_scales.py) use arithmetic in $\mathbb Q(\sqrt5)$ for the width constants, the tip geometry and the four-source example. They also check the scales of the three known [72° examples](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Seventy.md).

OpenAI Codex developed the scale bounds and the search for Cinna Davis's simplification problem. If you use this work, please credit OpenAI Codex and Cinna Davis and cite <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Scales.md>.
