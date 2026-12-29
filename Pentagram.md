# A pentagram test for the 144° center

**OpenAI Codex and Cinna Davis**

For two mirror pairs related by a 144° turn, the [previous arithmetic tests](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Centers.md) leave 146,171 possible centers at 167 cuts. Drawing the sides of the pentagon in star order gives another test. Combined with a width estimate in the ordinary pentagon, it leaves **24,775 candidates**. A surviving center need not admit a dissection.

![Pentagon and pentagram showing test regions in teal and violet and a horizontal line in each](https://raw.githubusercontent.com/1337isnot1337/pentagon-dissection/main/figures/Pentagram.png)

The dots mark the origin in the two calculations. The five rotated copies of the teal test polygon coincide. In the star the five violet triangles sit in separate tips. The gold line meets just two. The figure uses scale 22 to illustrate the estimates.

## The two bounds

Let $z=e^{2\pi i/5}$, $\varphi=(1+\sqrt5)/2$, $\tau=\varphi-1$, $h=\varphi/2$, $s=\sin36^\circ$ and $p=\cos72^\circ=\tau/2$. The pentagon $P$ has vertices $1,z,\ldots,z^4$. Use the normalization from the [center theorem](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Centers.md) with the whole drawing scaled by $a$. Thus

$$
a=A+B\varphi\ge\varphi,\qquad A,B\in2\mathbb Z,\qquad
a'=A+B(1-\varphi).
$$

The rotation center is $C=(1+z^2)/2$. Take $C$ for the origin, so the four copies are $T,ST,RT,SRT$, with

$$
R(x)=rx,\qquad r=z^2,\qquad S(x)=\bar x-u,\qquad u=C-\bar C=is.
$$

**Theorem.** Let $M$ be the number of maximal straight interior cuts, and put $N=\lfloor(M-2)/2\rfloor$. Then

$$
a\le 1+5\tau N,\qquad
-3-\frac{7\varphi}{2}-2\varphi^2 N
\le a'\le
2+\frac{9\varphi}{2}+2\varphi^2 N.
$$

These inequalities also hold with $M$ equal to the number of distinct interior support lines. Both real embeddings of the scale grow at most linearly with the budget. Since the map $(A,B)\mapsto(a,a')$ is invertible, at most $O(M^2)$ pairs remain.

| Cut budget | Previous tests | Add ordinary test only | Add star test only | Add both |
| ---: | ---: | ---: | ---: | ---: |
| 52 | 4,065 | 2,978 | 3,456 | 2,396 |
| 167 | 146,171 | 98,903 | 36,714 | 24,775 |

## Two drawings with the same incidence rule

In ordinary coordinates let $H$ be the indicator of $aP-C$ and $f$ that of $T$. We only need the following equality modulo two, away from finitely many edges.

$$
H(x)=f(x)+f(r^{-1}x)+f(Sx)+f(r^{-1}Sx).
$$

For the second drawing use the automorphism $\sigma:z\mapsto z^2$ of $K=\mathbb Q(z)$. It takes $a$ to $a'$ and the outer cycle to the five diagonals traversed in star order at scale $a'$. Use $\sigma(C),\sigma(r),\sigma(u)$ for $C,r,u$ in this drawing. Now $H$ is the parity of the winding number of the translated star. It is one in each open tip triangle and zero in the central pentagon and outside the star. A negative $a'$ turns the star upside down.

In either drawing we can assign one line to each original supporting line, respecting rotation and reflection. On a disk as large as desired the jumps of $f$ lie on the lines assigned to the supports of $T$. For each such support its rotated companion is a support of $RT$. The original supports may include the five sides. Several may receive the same assigned line. The parity equation holds in both drawings. In the star $f$ need not be an indicator of a new tile. The final section proves these facts, including the case of arbitrary slopes.

## How a pair of lines gives a plank

Sum the parity equation at $r^j x$ for $j=0,\ldots,4$. The direct terms cancel in pairs. With

$$
y_j=r^{-j}\bar x-u,\qquad d=u-r^{-1}u,
$$

the remaining sum is $\sum_j(f(y_j)+f(y_j+d))$, by reindexing the last term. Thus if $\sum_j H(r^jx)$ is odd, at least one segment $[y_j,y_j+d]$ must meet a support of $f$. This holds off sets of area zero.

We will choose a convex test region where that sum is odd and where the five test segments and their rotations miss all five infinite outer support lines. Any support met in the test and its rotated companion must therefore both be interior supports.

Use the orbits of original lines under $R$. Every orbit has five distinct lines. Choose a starting line in each occupied orbit and mark index $k$ if its $k$-th rotation carries an interior seam. There are at most $M$ marks. We need only consecutive marks $k,k+1$.

Group the occupied orbits by the normal of their assigned lines up to sign and powers of $r$. Choose a unit normal $n$ for each group. Reindex each orbit to write its assigned lines as $r^k L$, with $L$ given by $n\cdot w=c$. The intersection condition for the $k$-th assigned line puts $n\cdot r^{-(j+k)}\bar x$ in the interval with endpoints

$$
c+n\cdot r^{-k}u,\qquad c+n\cdot r^{-(k+1)}u.
$$

For a group $g$ let $I_g$ be the union of these intervals over all consecutive marks in all its orbits. Put $W=\sum_g |I_g|$. The same intervals apply to all five residues of $j+k$. Each interval has length at most $\delta=|d|=\sqrt5/2$ in either drawing.

Let $V$ count the occupied orbits and $d_0$ the nonempty groups. We count the possible widths in two ways.

1. An orbit with $m$ marks contributes at most $m-1$ intervals unless all five indices are marked. In that case the union is the span of five successive projections, of length at most $4\delta$. Thus $W\le(M-V)\delta$.
2. The quantity $c+n\cdot r^{-k}u$ is the offset of the reflected line $S(r^kL)$ with normal $r^{-k}\bar n$. Indeed $u$ is purely imaginary. To use the chosen normal in this reflected group one may need to change the sign of every such offset. A single occupied orbit of the reflected group thus accounts for at most one distinct offset. The reflected support is occupied because $S$ permutes the tiles. In each group the number of distinct endpoints is therefore at most the number of occupied orbits in the reflected group. Each covered gap between consecutive endpoints has length at most $\delta$ since one interval covers it. As reflection permutes the groups, $W\le(V-d_0)\delta$.

There are at least two groups. The mirror is an interior seam because each tile has a distinct reflected mate. Some interior seam must also be parallel to a side. Otherwise every side-parallel boundary segment of $T$ and its image under $R$ would be on outside supports. In pentagon coordinates $R(w)=r(w-u)$, so the only outside support sent to an outside support has normal $1$. Its four copies cannot cover five sides. These two groups remain distinct under $\sigma$, since their directions are powers of $z$ and $u$ times powers of $z$. Taking the smaller of the two integer bounds gives

$$
W\le \delta\left\lfloor\frac{M-2}{2}\right\rfloor=\delta N.
$$

## Width needed to cover a convex region

A plank is the closed strip between two parallel lines. By [Bang’s plank theorem](https://users.renyi.hu/~ambrus/appendix.pdf#page=3), covering a convex polygon $Q$ of minimum width $w$ costs at least $w$ in total plank widths. Here is a proof for completeness.

Suppose the total is smaller. Enlarge each plank a little to a positive width $a_i$ while keeping the sum below $w$. Write $n_i$ for its unit normal and $t_i$ for its center offset. The difference body $Q-Q$ contains the centered disk of radius $w$, because its support function in each direction is the width of $Q$ in that direction. Thus $Q$ contains a segment of length $w$ parallel to each $n_i$. Take a convex combination of independently chosen endpoints of these segments with weights $a_i/w$, placing the remaining weight on one fixed point of $Q$. The points obtained have the form

$$
v=c+\tfrac12\sum_i\epsilon_i a_i n_i,\qquad \epsilon_i\in\{-1,1\}
$$

with $c$ fixed. Maximize $|v|^2-\sum_i\epsilon_i a_i t_i$ over the signs. Comparing with a flip of sign $i$ gives $\epsilon_i(n_i\cdot v-t_i)\ge a_i/2$. Hence $v$ avoids all the original planks, a contradiction.

We may cover the test region up to a set of area zero. A finite union of closed planks covering almost every point of a polygon contains the closure of its interior. For a fixed group $g$, the five relevant projections are those of $r^{-l}\bar Q$, $l=0,\ldots,4$, onto $n$. In each copy of $I_g$ discard the part outside that projection interval. If every line perpendicular to $n$ meets at most $k$ of those five open polygons, the remaining widths sum to at most $k|I_g|$. Indeed the multiplicity of the projected open intervals is the number of polygons met by the corresponding line. Integrate that multiplicity on $I_g$. The plank theorem now gives

$$
\operatorname{width}_{\min}(Q)\le kW.
$$

The minimum width of a polygon is attained perpendicular to one of its edges. Between successive edge normals and their opposites the extreme vertices are fixed, and the positive projected difference has negative second derivative in the angle.

## The ordinary pentagon

When we add $C$ to return to pentagon coordinates, the samples $r^j x$ and the endpoints of the test segments and their rotations are rotations of $x$ or $\bar x$ shifted by members of

$$
\mathcal D=\{C,C-u,C-ru,C-r^{-1}u\}.
$$

Write $P_-$ for the negative of the least projection of any of these shifts onto any fifth root and $P_+$ for the greatest projection. Directly,

$$
\begin{array}{c|cc}
 & P_-&P_+\\ \hline
r=z^2 & h&\varphi-3/4\\
r=z^4 & \varphi-1/4 &(3+2\varphi)/4
\end{array}
$$

For example the four shifts are $(1+r)/2,(1+r^{-1})/2,1+(r-r^2)/2,(r+r^{-2})/2$. Their projections use only the five real parts $1,p,-h,-h,p$.

In the ordinary drawing take $Q=(a-1)P$. For $x$ in its interior, every sample and test endpoint stays strictly inside $aP$ after adding $C$, since the side inequalities are $z^j\cdot w\ge -ha$ and $P_-=h$. This includes the entire segments by convexity. The sum of the five indicators is odd. The width of $Q$ is $(1+h)(a-1)$, so using $k=5$ gives

$$
(1+h)(a-1)\le 5W\le 5\delta N.
$$

This proves the first bound.

## A triangle in the star

Write $t=|a'|$. Work with an upright star of positive scale $t$. For $a'<0$ negate the whole picture, which interchanges $P_-$ and $P_+$ in the second row of the table. Use those two numbers in the orientation now chosen.

The five star lines have equations $z^j\cdot w=pt$. The open tip at $t$ is given by $\operatorname{Re} w>pt$ and $z^j\cdot w<pt$ for $j\ne0$. Its two sloping sides have normals $z,z^{-1}$. Put

$$
A_0=t-P_+/p,\qquad B_0=pt+P_-.
$$

If $A_0\le B_0$ the bound below holds already. Otherwise use the triangle $Q$ with base $\operatorname{Re} w=B_0$, apex $A_0$ and sloping sides perpendicular to $z,z^{-1}$. It is the tip of the star of scale $A_0$ clipped at $B_0\ge pA_0$. In its interior

$$
\operatorname{Re} w>pt+P_-,\qquad z^j\cdot w<pt-P_+\quad(j\ne0).
$$

The two remaining sloping inequalities follow from those for $z,z^{-1}$ and the positive real coordinate. The triangle is symmetric under conjugation. Consequently all five sample points land inside the appropriate open tips after adding the shifts, and each test segment and its rotation stays in one such tip. This proves odd parity and avoids even the infinite lines of the star edges.

Every line meets at most two of the five rotated open triangles. A generic line meeting three would have three distinct intervals of odd winding, requiring at least six crossings of the five star edges. A line meeting three open tips could be perturbed to a generic one. Thus $k=2$. The width perpendicular to the base is $A_0-B_0$. Each sloping side has altitude $2p(A_0-B_0)$, the smaller width since $2p<1$. It follows that

$$
p(1-p)t-pP_- -P_+=p(A_0-B_0)\le W\le\delta N.
$$

Finally $\delta/(p(1-p))=2\varphi^2$. The constant $(pP_-+P_+)/(p(1-p))$ is $2+9\varphi/2$ in the positive orientation and $3+7\varphi/2$ in the negative orientation. This gives both ends of the claimed interval.

A weaker check uses only disks. The inscribed disks in the two polygons above have radii $h(a-1)$ and $p(A_0-B_0)/(1+p)$. A disk of radius $D$ admits a probability density $1/(2\pi D\sqrt{D^2-|x|^2})$ in coordinates centered at the disk. Integration on chords gives constant density $1/(2D)$ in every orthogonal projection. Thus $2D\le kW$ in each test even without the plank theorem.

## Why the star test allows arbitrary slopes

Use polygonal boundary chains modulo two. A segment subdivided at an intermediate point equals the sum of its two parts. The four original boundary chains sum to the outer cycle, since the two occurrences of each interior interval cancel. We describe a map on the finitely many segments in this equality and their subdivisions. It takes closed chains to closed chains, preserves subdivisions and commutes with the required isometries after applying $\sigma$ to their coefficients. Winding parity is additive on those chains and invariant under an isometry applied to the path and test point together. Taking $f$ to be the winding parity of the mapped boundary of $T$ proves the parity equation for the star.

Let $G$ be generated by the original $R$ and $S$. Its maps have linear parts $z^j x$ or $z^j\bar x$ and constants in $K$. Apply $\sigma$ to the coefficients to get $g^*$ for $g\in G$. This respects composition since $\sigma$ commutes with conjugation.

Choose an additive map $F$ on the needed point coordinates extending $\sigma$, satisfying $F(vx)=\sigma(v)F(x)$ for $v\in K$ and commuting with conjugation. We may require any finite list of points outside $K$ to land arbitrarily far from zero. To see this, put $k=\mathbb Q(\sqrt5)$ and write the plane as $\mathbb R+u\mathbb R$, so $K=k+uk$. Extend $1$ to a $k$-basis of the span of all real coordinates needed in the two slots. Keep $1$ fixed and choose arbitrary real images for the other basis elements, applying $\sigma$ to their coefficients. Use the same map in both slots and replace $u$ by $\sigma(u)$. This respects multiplication by scalars in $K$ since $u^2\in k$. For each point outside $K$, at least one slot depends nontrivially on the free images. Choose a direction avoiding finitely many proper linear subspaces and scale it sufficiently far.

For a line parallel to a nonzero vector $v\in K$, use the assigned line through an endpoint image with direction $\sigma(v)$. Map segments to the straight segments joining their endpoint images. All images on one line are collinear. Their order can change, but subdivision still holds modulo two. In particular the pentagon maps to the specified star.

Every other line contains at most one point of $K$ and has trivial stabilizer in $G$. A nonzero translation preserving the line would supply a direction in $K$. A nonidentity turn cannot preserve a line. The two invariant directions of a map with linear part $z^j\bar x$ are parallel to $z^m$ and $u z^m$ with $2m=j\pmod5$, also in $K$.

Choose a representative for each such line orbit used. There is a unique group element taking the representative to each needed line. Choose a large disk containing the inverse images under all these finitely many $g^*$ of the whole test region, including the test segments and their rotations. Pull all endpoints and subdivision points back to their representatives. Choose $F$ as above so all listed points outside $K$ land outside the large disk.

On each representative choose a common anchor outside the large disk. Connect the image of each endpoint outside $K$ to the anchor by a polygonal path outside the disk. If a $K$ endpoint occurs, connect its image to the anchor by a single straight segment. Map a segment to the sum of its two endpoint paths and use $g^*$ to transport this rule to the other lines. Subdivision holds because the intermediate path occurs twice. Endpoints agree across directions because $F(gx)=g^*F(x)$. Inside the test region the paths for one support thus lie on at most one assigned line, transported equivariantly. For a representative with no retained segment one can assign any line and transport it as well. This proves the incidence rule.

## Reproduce the counts

Run these commands from the root of <https://github.com/1337isnot1337/pentagon-dissection> using Python 3.10 or later. The [enumeration](https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/pentagram.py) uses integer arithmetic. The [tests](https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/test_pentagram.py) also check the projections, widths and constants in the quadratic field.

```sh
python3 -B exact/pentagram.py 52 167
python3 -B exact/test_pentagram.py
```

OpenAI Codex developed the parity and width tests for the simplification problem proposed by Cinna Davis. The plank theorem is due to Thøger Bang. See also Gergely Ambrus, [Plank Problems](https://users.renyi.hu/~ambrus/appendix.pdf). If you use this work, please credit OpenAI Codex and Cinna Davis and cite <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Pentagram.md>.
