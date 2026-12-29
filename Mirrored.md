# Equal turns force a common mirror

**OpenAI Codex and Cinna Davis**

Place four congruent polygonal sets in a regular pentagon, two face up and two face down. Measure the angle that takes the first face-up copy to the other face-up copy, ignoring the translation. Do the same for the face-down pair.

**If these two angles agree up to sign, a single mirror of the pentagon exchanges the four copies in pairs.** The angles may be arbitrary. The argument also works for every regular polygon with an odd number of sides from five onward.

The mirror in this statement takes each face-up copy to a face-down copy. To see why the angles matter, write the direct linear parts as $w\mapsto a_i w$ and the indirect ones as $w\mapsto d_i\bar w$ for $i=1,2$. All four coefficients have modulus one. Interchange the indirect copies if necessary to get

$$
d_2/d_1=a_1/a_2.
$$

The two maps taking direct copies to their partners now have the same linear part $M(w)=a_1d_1\bar w=a_2d_2\bar w$. Each still has its own translation. We will show that both translations vanish when the origin is the center of the polygon.

## A result about two pairs

Let $P$ be a regular $n$-gon with center zero and circumradius one, with $n\ge5$ odd. Suppose finite unions of nondegenerate closed polygons

$$
A,\quad MA+b,\quad C,\quad MC+d
$$

cover $P$ with disjoint interiors. Here $M$ is a linear reflection. **The two base sets $A,C$ may have different shapes and different positive areas.**

Then $M$ preserves $P$. Both shifts are parallel to the mirror, and at least one vanishes. If one shift is nonzero, the base set in that pair is itself invariant under $M$.

In the four-congruent-copy problem no tile can have a reflection symmetry. It would allow all four copies to be placed directly, which is impossible by <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Reflections.md>. Thus the result about two pairs implies the claimed common mirror.

## First find the mirror

For each unit vector $e$ record the length of boundary with outward normal $e$ minus the length with normal $-e$. These numbers add under tilings because contributions on shared edges cancel. Translation preserves the list and reflection sends the entry for $e$ to the entry for $Me$.

The list for each pair is invariant under $M$. Hence so is the list for $P$. Since $n$ is odd, the positive entries occur at exactly its outward side normals. Their supporting lines are all the same distance from zero, so $MP=P$.

Choose the real axis along the mirror, with a vertex at $1$. The heights $h_j=\sin(2\pi j/n)$ are distinct. We will use a second fact about them.

**Two nonzero heights with rational ratio coincide up to sign.** Write $z=\exp(2\pi i/n)$. A rational number

$$
\frac{h_j}{h_k}=\frac{z^j-z^{-j}}{z^k-z^{-k}}
$$

is fixed by the cyclotomic automorphism $z\mapsto z^2$, which exists since $n$ is odd. The double-angle formula gives $\cos(2\pi j/n)=\cos(2\pi k/n)$. In particular, all the heights cannot be integer multiples of a single positive number. There are at least two different positive heights.

## Compare the slices

For a height $y$, let $p(y)$ be the length of the horizontal slice of $P$. Let $f,g$ be the corresponding lengths for the unions of the first and second pairs. They add to $p$ almost everywhere.

![A regular pentagon with lines at its five vertex heights. The graph of horizontal slice length has positive slope jumps at the extremes and negative ones at the other three heights.](https://raw.githubusercontent.com/1337isnot1337/pentagon-dissection/main/figures/Chord-peaks.png)

For the pentagon, $s=\sin(36^\circ)$ and $H=\sin(72^\circ)$. In general write $H$ for the greatest height. The graph on the right plots length horizontally and height vertically. Read its slopes as changes in length per unit increase in height.

The vertical first moment of the whole polygon vanishes. The vertical moments of $A$ and $MA$ cancel, as do those of $C$ and $MC$. Thus

$$
|A| b_y + |C|d_y=0.
$$

If either vertical shift is nonzero, exchange the pairs as needed and set $u=b_y>0$, $v=-d_y>0$. At height $y$ the first pair contributes the length of $A$ at $y$ plus its length at $u-y$. The analogous identity holds for the second pair. Therefore

$$
f(y)=f(u-y),\qquad g(y)=g(-v-y),\qquad
p(y)=p(-y)=f(y+u)+g(y-v).
$$

Add the values at heights $y+kL$ for all integers $k$, where $L=u+v$. Only finitely many summands are nonzero at each height. In this sum $-v$ and $u$ give the same shift. Consequently

$$
Q(y)=\sum_{k\in\mathbb Z}p(y+kL)
\quad\text{satisfies}\quad Q(y)=Q(y+u).
$$

Both sides are continuous, so the equality holds everywhere.

## The two upward jumps

Extend $p$ by zero outside the polygon. Its slope jumps **up** at $-H,H$ and **down** at every other vertex height. Indeed, horizontal slices run from the left boundary to the right one. The left endpoint is a convex function of height and the right endpoint is concave. Each interior vertex changes exactly one of these two slopes strictly. Neither extreme has a horizontal side.

The slope jump of $Q$ at each residue modulo $L$ is the sum of the jumps at all heights in that residue.

1. Some jump survives. Otherwise the negative jump at zero must share a residue with one of the two extreme heights. Then both extremes are zero modulo $L$. Every negative jump would have to be there as well, contradicting the height ratio just proved.
2. There is at least one positive jump because the jumps over one period sum to zero. There are at most two, from the two extremes. Translation by $u$ permutes their locations and has no fixed residue since $0<u<L$. It must exchange two distinct locations. Hence $u=v=L/2$, and $2H$ is an odd multiple of $u$.
3. The jump at residue zero is negative, because the two extreme residues are distinct and neither is zero. So there must also be a negative jump at residue $u$. Some interior vertex then has height equal to an odd multiple of $u$. Its ratio to $H$ is rational even though its absolute height is strictly between zero and $H$. This contradicts the same height ratio.

Both vertical shifts must therefore vanish.

## Remove the remaining slides

The highest and lowest vertices are unique and exchanged by $M$. A tile containing the highest vertex has to send it to the lowest vertex when mapped to its partner. The horizontal coordinate is the same at both vertices, so that pair's shift is zero.

Remove that pair. The other pair is invariant as a union under $M$ because it is the closure of the remaining open region. Call its base indicator $c$ and let $T_d$ denote translation by its horizontal shift. Since $M$ commutes with $T_d$, invariance gives

$$
c-Mc=T_d(c-Mc).
$$

A compactly supported function invariant under a nonzero translation vanishes almost everywhere. Thus either $d=0$ or the base set has the mirror symmetry, as claimed.

This argument applies even when the original orientations lie outside the pentagon symmetry group. It leaves unequal unsigned turns and other distributions of handedness open. The separate result for pentagon orientations is at <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Dihedral.md>.

## Credits

OpenAI Codex developed the slice argument and the proof using the two upward jumps. The original dissection is by dtq1997 at <https://github.com/dtq1997/polygon-dissection>. If you use this result, please credit OpenAI Codex and Cinna Davis and cite <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Mirrored.md>.
