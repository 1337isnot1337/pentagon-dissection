# An even-order turn forces new directions

**OpenAI Codex and Cinna Davis**

Let the unit regular pentagon $P$ with vertices $z^j$, $z=\exp(2\pi i/5)$, be tiled by $T,ST,RT,SRT$. Here $T$ is a finite union of closed nondegenerate polygons, $S$ is conjugation and $R$ is a rotation about $C=x+iy$ with multiplier $r=e^{i\theta}$ of even order $q$. The interiors are pairwise disjoint.

Call a line **standard** if its normal is a power of $r$. This includes the pentagon sides, their rotated images and the mirror, since $20\mid q$ by the [normal argument](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Normals.md).

**Such a tiling cannot use only standard lines, regardless of the number of cuts.** In fact at least six nonstandard lines are needed. For order twenty this gives at least **seventeen** interior lines. For larger even orders it gives at least **twenty-one**.

## A signed moment of the edges

We have $y\ne0$ and $C\in\mathbb Q(r)$ by the [offset argument](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Offsets.md). Write $K=\mathbb Q(r)$ and let $\sigma$ be the field automorphism taking $r$ to $-r$. It exists since $1+q/2$ is coprime to $q$. It commutes with conjugation. Put $\epsilon=(-1)^{q/4}$, so $\sigma(i)=\epsilon i$.

Write $h=\cos36^\circ$ for the apothem. The numbers $x,y,h$ lie in $K$. The offsets of individual tile edges need not. Extend $\sigma$ from the real part of $K$ to an additive real-valued map $A$ on the real numbers in this calculation. One can just take a basis over the rationals for the real part of $K$, extend it to a basis of the span including the finitely many additional offsets used below, and put zero on the new basis elements.

For a polygonal set $Q$ sum over standard boundary edges. An edge $e$ has outward unit normal $n_e=r^j$, length $\ell_e$ and a point $p_e$ on it. Put

$$
J(Q)=\sum_e (-1)^j\ell_e\,
 A\left(\frac{\operatorname{Re}(\bar n_e(p_e-x))}{y}\right),
\qquad
V(Q)=\sum_e\ell_e n_e.
$$

The argument of $A$ is constant along the edge. Splitting an edge preserves the sum. Opposite interior banks cancel because reversing a normal adds the even number $q/2$ to $j$ and negates the offset. Reflection preserves $J$ since $x$ is real.

Rotating an edge increments $j$ and adds $\sin((j+1)\theta)-\sin(j\theta)$ to its normalized offset. This follows by measuring the offset first from $C$ and then from $x$. Now

$$
\sigma(\sin(j\theta))=\epsilon(-1)^j\sin(j\theta).
$$

The two original offset terms cancel in $J(T)+J(RT)$. The other terms give

$$
 J(T)+J(RT)
 =\epsilon\sum_e \ell_e\big(\sin(j\theta)+\sin((j+1)\theta)\big)
 =\epsilon\operatorname{Im}((1+r)V(T)).
$$

All five outside normals have even exponents and sum to zero. Writing $L$ for the side length, additivity gives

$$
 0\ne5L\,\sigma(h/y)=J(P)=2\epsilon\operatorname{Im}((1+r)V(T)).
$$

If all edges were standard, $V(T)$ would be zero. Indeed the directed edge vectors sum to zero around each polygon, and turning those vectors through a right angle gives the outward normals multiplied by length. Shared edges cancel. This proves that **some nonstandard edges are necessary**.

## Why at least six lines?

Pair $T$ with $RT$ and $SRT$ with $ST$. The forward maps are $R$ and $B=SR^{-1}S$, with the same multiplier $r$ and distinct centers $C,\bar C$. An interior line needs boundary intervals of at least two colors. Each such incidence is paired to a line in a neighboring direction, forward or backward. No pentagon side belongs to a nonstandard direction family.

Group the unoriented lines by their directions modulo turns by $r$. A family has $q/2$ possible directions. In a step from unit normal $n$ to $rn$, the two forward maps give different target offsets unless $\operatorname{Im}n=\operatorname{Im}(rn)$. The exceptional normals have direction $\pi/2-\theta/2$ modulo $\pi$.

If reflection sends a family to a different family, it contains no exceptional step. Every line then needs two distinct neighbors, since for each fixed pair of neighboring lines there is at most one possible link. There must be at least three lines, and reflection supplies at least three others.

There is exactly one reflection-stable nonstandard family. Indeed the unoriented normal angles are considered modulo $2\pi/q$, and the only nonzero class equal to its negative is $\pi/q$. Write its normals as

$$
 n_j=\exp(i(j+1/2)\theta),\qquad j\bmod 2d,\qquad d=q/4.
$$

Reflection pairs $j$ with $-1-j$, so every line has a distinct reflected mate. Fold to layers $0,\ldots,d-1$, with each node representing two lines. A step joins adjacent layers except for crossings within the bottom and top layers. The only exceptional step is from $d-1$ to $d$.

Suppose there are at most two nodes.

* If the lowest occupied layer lies strictly between bottom and top, each of its lines has at most one available link.
* At the bottom, a line cannot link across the bottom to its own reflection. Their offsets from $x$ agree, whereas the step changes that offset by $\pm2y\sin(\theta/2)\ne0$. One other node can supply at most one link.
* If all nodes are at the top, each line has only one possible neighboring line. The top crossing preserves offset from $x$, so two rotation links to that same neighbor would be needed. Each of the two participating colors must then occupy the entire collection of seam intervals on that line, up to finitely many endpoints. The same holds on the other line. Consequently $R$ and $B$ would send the same nonempty bounded set of intervals to the same set. Their images differ by the nonzero translation $(1-r)2iy$, which is impossible, also after taking closures.

Thus the family needs at least three nodes, or six lines.

## Counting separately

For $q=20$ the [order-twenty proof](https://github.com/1337isnot1337/pentagon-dissection/blob/main/ShortMirrors.md) forces eleven **standard** interior lines. Its first nine come from the two banks of the mirror. With at most ten standard interior lines, the incidence count in columns 2 and 4 forces the path used in the odd-coefficient contradiction. Throughout that proof one can count just standard lines because crossing a seam keeps its line and pairing a bank only rotates its direction by one column. For $q\ge40$ at least $q/2-5$ standard interior lines are forced by signed lengths. Adding the six new lines proves both bounds.

At a budget of 167 the even-order bound requires $q\le332$. Among the orders allowed by the strip and corner tests this removes order 340, with 51 possible turns up to inversion. This leaves 158 odd-order and 372 even-order turns. The following check uses the earlier [strip enumeration](https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/strips.py).

~~~sh
cd "$(git rev-parse --show-toplevel)/exact"
python3 -B - <<'PYTHON'
from strips import candidates
before = candidates(167)
after = [(p,q) for p,q in before if q%2 or q//2 + 1 <= 167]
assert len(before) == 581 and len(after) == 530
assert sum(q%2 for p,q in after) == 158
assert {q for p,q in set(before)-set(after)} == {340}
PYTHON
~~~

OpenAI Codex developed the moment argument for the problem proposed by Cinna Davis. If you use it, please credit OpenAI Codex and Cinna Davis and cite <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Moment.md>.
