# Why the center of a fourth rotation cannot lie on the opposite mirror

**OpenAI Codex and Cinna Davis**

Let $P$ be a regular pentagon. Let $J$ be one of its reflections and $R$ any nonidentity rotation preserving it. Consider the four tiles

$$
A,\qquad GA,\qquad RA,\qquad JRA
$$

where $G$ is a rotation about a point on the axis of $J$.

**Theorem.** These four copies of a finite union of nondegenerate closed polygons cannot tile $P$ with disjoint interiors. We allow any number of components, including point contacts.

To apply this to a symmetry triple, pair the fourth tile with one of the two like-oriented members. The other two members are related by a pentagon mirror. The center of the rotation taking the chosen member to the fourth tile cannot lie on that mirror.

## What changes color under the rotation?

Use coordinates in which $J$ is complex conjugation, the vertices are the fifth roots of unity, $z=\exp(2\pi i/5)$, and $Gx=qx+(1-q)c$ with $c$ real. Write $f$ for the indicator of $A$, and use $Lf(x)=f(L^{-1}x)$ for an isometry $L$. All identities between indicators hold almost everywhere.

The last two tiles form a mirror pair. Their complement has the same mirror, so

$$
f+Gf=Jf+JGf.
$$

Let $h=Jf-Gf=f-JGf$. Since $GJG=J$, we have $Gh=-h$. Thus $D=\lbrace x:h(x)\ne 0\rbrace$ is invariant under $G$ up to boundary points. We may represent it by the closure of the polygonal faces on which $h$ is nonzero. This makes $D$ an actual $G$-invariant finite union of closed polygons contained in $P$.

Substitute $Gf=Jf-h$ into the tiling equation and sum over the five powers of $R$. The terms from $f$ and $Rf$ have equal sums. So do the terms from $Jf$ and $JRf$ since $JR=R^{-1}J$. Reducing modulo two yields

$$
\mathbf 1_P=\sum_{j=0}^4 R^j\mathbf 1_D\pmod 2.
$$

In particular, the five closed sets $R^jD$ cover $P$, because together they cover almost every point of its interior. At least one vertex of the pentagon belongs to $D$.

## Only a quarter-turn needs checking

The rotation has finite order $n$ since it permutes the vertices of the two-dimensional polygon $\operatorname{conv} D$. Its center lies inside $P$, as seen by averaging the orbit of an interior point of $D$. The order is even since $Gh=-h$ and $h$ is nonzero on a set of positive area. A half-turn between two direct copies in a three-direct tiling is impossible by <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Opposite.md>.

The orbit of the pentagon vertex in $D$ forms a regular $n$-gon contained in $P$. At that vertex its angle must fit in 108°. For $n\ge6$ the angle would be at least 120°. Hence $n=4$ and $q=\pm i$.

## A side has two ends and its perpendicular has none

For any polygonal set $B$, a point $p$ and an unoriented direction $d$, let $e_B(p,d)$ count modulo two the jumps of its indicator at the two rays in direction $d$ on a sufficiently small circle around $p$. These counts add modulo two across an indicator identity holding almost everywhere. Indeed, the identity holds on all the open angular sectors between boundary rays. For each fixed direction only finitely many points have a nonzero count. In the middle of a straight edge there are two jumps, which cancel. See also <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Reflections.md>.

Fix a side direction $d$ of $P$. The only points with $e_P(p,d)=1$ are the two ends of that side. The perpendicular direction $qd$ has no such points anywhere.

Put $B=R^jD$ and write $R^jx=u x$ with $u$ a fifth root of unity. The set $B$ has quarter-turn symmetry about $uc$, so

$$
e_B(qp,qd)=e_B(p+(1+q)uc,d).
$$

Indeed, the inverse quarter-turn sends $qp$ to $p+(1-q^{-1})uc$. Now group points according to cosets of the additive subgroup

$$
W=(1+q)c\,\mathbb Q(z).
$$

Translation by $(1+q)uc$ preserves each coset. On any coset $C$, sum the displayed endpoint identity over $p\in C$ and then over the five sets $R^jD$ in the parity identity. All sums have finite support. This gives

$$
\sum_{p\in C} e_P(p,d)=\sum_{p\in C}e_P(qp,qd)=0\pmod 2.
$$

Thus the two ends of the chosen side lie in the same coset. Their nonzero difference belongs to both $W$ and $\mathbb Q(z)$, so $(1+q)c$ is a nonzero element of $\mathbb Q(z)$. Dividing by its complex conjugate gives $q\in\mathbb Q(z)$ because $c$ is real.

This is impossible. The field automorphism $z\mapsto z^2$ squares to complex conjugation. It would have to send $q$ to one of the two roots of $x^2+1$, so its square would fix $q$. Complex conjugation sends $q$ to $-q$.

Gemini 4 Neon suggested the parity identity and the orbit reduction. OpenAI Codex simplified the angle argument and derived the perpendicular endpoint contradiction. If you use this result, please credit OpenAI Codex and Cinna Davis and cite <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Axis.md>.
