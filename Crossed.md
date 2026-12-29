# Reducing perpendicular glides to two mirrors

**OpenAI Codex and Cinna Davis**

Let $P$ be a regular pentagon. Suppose four congruent finite unions of nondegenerate closed polygons

$$
A,\quad FA,\quad C,\quad JC
$$

cover $P$ with disjoint interiors. Assume $F,J$ are indirect isometries with perpendicular reflection directions. **Both motions would have to be reflections, and one would have to preserve the pentagon.** There is no cut budget.

This reduction is geometric. The remaining configuration of two reflections is excluded by the finite verification at <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Perpendicular.md>.

Center $P$ at zero with circumradius one. Choose coordinates so

$$
Fx=\bar x+b,\qquad Jx=-\bar x+d.
$$

## Project the ends of the sides

Choose a line direction $q$, ignoring its orientation. On all boundary edges parallel to it, take the starting point minus the ending point in positive boundary orientation. Add these finitely many signed point masses and project them onto a coordinate axis. Call the resulting lists $p_q,A_q,C_q$ for $P,A,C$. They add over tiles by edge cancellation. Both reflections reverse the signs and carry $q$ to the same unoriented direction $q'$. We use the alternating sum from <https://github.com/1337isnot1337/pentagon-dissection/blob/main/OneMirror.md>.

For a translation $U[x]=[x+s]$ on point masses, with $s\ne0$, impose $[x+s]=-[x]$ over the reals. Concretely each coset of $s\mathbb Z$ has its own independent basis vector, with successive signs alternating along that coset. Any reflection $W[x]=[D-x]$ respects these relations, since $WU=U^{-1}W$.

**Horizontal projection.** Use $s=\operatorname{Re}b$ and $D=\operatorname{Re}d$. Then

$$
p_q=A_q-UA_{q'}+C_q-W C_{q'}.
$$

Subtract the equation with $q,q'$ exchanged. This gives

$$
p_q-p_{q'}=(1+U)(A_q-A_{q'})+(1+W)(C_q-C_{q'}).
$$

If $s\ne0$, imposing $U=-1$ shows that $W$ fixes $p_q-p_{q'}$.

## One direction must be a pentagon axis

Suppose neither reflection direction is parallel to a pentagon mirror. For any pentagon side direction $q$, the reflected direction $q'$ is then parallel to no pentagon side. Indeed the side directions are equally spaced modulo $180^\circ$ in steps of $36^\circ$. Their angle bisectors, allowing a direction to be paired with itself, are precisely the pentagon axes and their perpendiculars. Thus $p_{q'}=0$.

If $s\ne0$, the conclusion $Wp_q=p_q$ for all five sides implies that

$$
[x_j]-[D-x_j]
$$

is the same for all five horizontal vertex coordinates $x_j$. If it vanishes, then $x_j\in D/2+s\mathbb Z$. Otherwise every $x_j$ belongs to one of the at most two cosets of $s\mathbb Z$ supporting that common vector.

Some pentagon mirror preserves both classes in any division of five vertices into at most two classes. When the smaller class is a singleton use the mirror through that vertex, and for a pair use its perpendicular bisector. A single class allows any mirror. This mirror interchanges two pairs of vertices. Their chords are parallel, one a side and the other a diagonal, so their lengths have irrational ratio $(1+\sqrt5)/2$. Their horizontal projections are both multiples of $s$, forcing both to vanish. But that makes the mirror horizontal, contrary to assumption.

This proves $s=0$. Interchanging the axes and the pairs similarly gives $\operatorname{Im}d=0$. Now both motions are reflections. The farthest-vertex argument in Section 7 of <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Triple.md> shows that one of them preserves the pentagon, another contradiction.

## The aligned axis

Choose the horizontal direction along a pentagon mirror, exchanging the pairs if needed. Take the pentagon vertices to be the fifth roots of unity and put $Sx=\bar x$. Write $z=\exp(2\pi i/5)$, $h=\cos(36^\circ)$, $u=\cos(72^\circ)$, $v=\sin(72^\circ)$ and $w=\sin(36^\circ)$. Thus $z=u+iv$ and $z^2=-h+iw$.

For horizontal projection we now have $p_{q'}=-p_q$. If $s\ne0$ then $W$ still fixes $p_q$, since it fixes $2p_q$. The sides joining $z^2,z,1$ consequently give

$$
[-h]-[D+h]=[u]-[D-u]=[1]-[D-1].
$$

Also record, on each vertical line, the length with outward normal pointing left minus that with outward normal pointing right. These lists again add. The contribution of $P$ is the full side length times $[-h]$. The first pair contributes a list multiplied by $1+U$, the second a list multiplied by $1-W$. Applying $1+W$ in the quotient gives $[D+h]=-[-h]$. All three differences above are therefore $2[-h]$. A difference of signed basis vectors can have that value only when the first is $[-h]$ and the second its negative. This would make $u+h$ and $1+h$ both even multiples of $s$, impossible because $(u+h)/(1-u)=(1+\sqrt5)/2$. Thus $\operatorname{Re}b=0$.

**Vertical projection.** Write $\delta=\operatorname{Im}b$ and $t=\operatorname{Im}d$. Now use $U[y]=[y+t]$ and $W_a[y]=[a-y]$. Subtracting the same two equations gives

$$
(1+W_0)p_q=p_q-p_{q'}=(1+W_\delta)(A_q-A_{q'})+(1+U)(C_q-C_{q'}).
$$

Suppose $t\ne0$. In the quotient $U=-1$ the left side is fixed by $W_\delta$. Taking the lists from the sides joining $1,z,z^2$ and adding as needed shows that both

$$
[v]+[-v]-2[0],\qquad [w]+[-w]-2[0]
$$

are fixed. Since $v/w=2h$ is irrational, at least one of $v,w$ is not a rational multiple of $t$. For that list the three basis directions are distinct, and $[0]$ alone has coefficient of magnitude two. Hence $[\delta]=[0]$, or $\delta=2nt$ for an integer $n$.

## Cancel the glide

Act on indicators by sending each set to its image and take equations almost everywhere. We still suppose $t\ne0$. Since $F$ is now a reflection, the first pair is $F$-invariant. We have $FJF=J^{-1}$, $J^2$ is translation by $2it$, and $FP=J^{2n}P$. Thus

$$
(1+J)(C-J^{-1}FC)=(1-J^{2n})P.
$$

The operator $1+J$ is injective on functions of bounded support, since $J^2$ is a nonzero translation. If $n=0$, then $C$ is invariant under the half-turn $J^{-1}F$. Its opposite boundary lengths balance in every direction, and the same holds for all four congruent tiles. The pentagon has a nonzero signed length, which is impossible.

If needed exchange $C$ and $JC$ and replace $J$ by its inverse to make $n>0$. Reflect all coordinates in the real axis if needed to make $t>0$. Cancellation gives

$$
C-J^{-1}FC=(1-J+J^2-\cdots-J^{2n-1})P.
$$

**The case $n\ge2$.** The right side cannot be positive outside $P$. Its positive terms are $P$ shifted up by $0,2t,\ldots,(2n-2)t$. Its negative terms are $D-\bar P$ shifted up by $t,3t,\ldots,(2n-1)t$. The two horizontal projections must coincide. Otherwise some open interval in the projection of $P$ misses the other projection, and the highest positive copy contributes positive area above $P$ there. Thus $D=1-h$.

For an interior horizontal coordinate $x$, let $f(x)$ be the upper height of $P$. The highest positive copy reaches $f(x)+(2n-2)t$, strictly above $P$. The highest negative one must reach at least that far, so $f(x)-f(D-x)\le t$. A strict failure would persist on an interval by continuity. Letting $x$ tend to $-h$ gives $w\le t$. But $\delta=2nt\ge4w>2v$, so $A$ and its reflection in the line of height $\delta/2$ cannot both lie in $P$.

**The case $n=1$.** Since $F=J^2 S$ and $SP=P$, the cancellation equation becomes

$$
P-C=JS(P-C).
$$

The union $E$ of the other three tiles is centrally symmetric under $x\mapsto d-x$. This identity holds for the closed sets since each is the closure of its interior. By <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Diameter.md>, $C$ contains at most two pentagon vertices. Hence at least three vertices $p$ lie in $E$. For each, $d-p\in P$, which implies $\operatorname{Re}(\bar p d)\ge1-h$. Of any three vertices, one is at angular distance at least $72^\circ$ from the direction of $d$. Consequently

$$
|d|\ge (1-h)/u=(\sqrt5-1)/2.
$$

The centroid of $E$ is $d/2$. Since its area is three times that of $C$ and the centroid of the whole pentagon is zero, the centroid of $C$ has modulus $3|d|/2>7/8$.

On the other hand $C$ lies in the unit disk and has area $m=5v/8>1/2$. Projecting onto the direction of its centroid gives a density bounded by two and supported in $[-1,1]$. Its mean is at most $1-m/4$, attained for the density two on $[1-m/2,1]$. Indeed moving any mass below that interval into space left inside it can only increase the mean. Thus the centroid has modulus less than $7/8$, a contradiction.

This exhausts $t\ne0$. Both $F,J$ are now reflections. At least one preserves the pentagon by the farthest-vertex argument in Section 7 of <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Triple.md>. No vertical line is a pentagon mirror, so $F=S$ as claimed.

## A translation cannot accompany a half-turn

Here is a related obstruction, in the full plane. A pentagon with no parallel sides and no three collinear vertices cannot be tiled by four polygonal sets

$$
A,\quad U A,\quad C,\quad W C
$$

where $U(p)=p+b$ is a translation and $W(p)=2c-p$ is a half-turn. The two shapes can be different. We must have $b\ne0$ since the first two tiles have disjoint interiors.

Keep the signed endpoint lists in the plane and impose $[p+b]=-[p]$, with one basis vector per coset of $\mathbb Z b$. The half-turn respects this relation since $WU=U^{-1}W$. Both motions are direct and preserve every unoriented direction. Thus for every side direction $q$,

$$
p_q=(1+U)A_q+(1+W)C_q
$$

is fixed by $W$ in this quotient. No other side is parallel, so $[p]-[Wp]$ has the same value at all five vertices $p$. If this value is zero, $p\in c+\mathbb Z b$ at every vertex. Otherwise all five vertices are in at most two cosets of $\mathbb Z b$. Either conclusion puts five vertices on at most two parallel lines, which is impossible.

In particular, after the two perpendicular reflections have been aligned as above, choose a direct motion $R$ taking $A$ to $C$, exchanging $C$ and $JC$ if necessary. Its linear rotation factor cannot be $1$ or $-1$. Indeed $R$ pairs $A,C$, while $JRS$ pairs $SA,JC$. If one of these motions is a translation the other is a half-turn.

OpenAI Codex developed this argument for the placement problem proposed by Cinna Davis. If you use the result, please credit OpenAI Codex and Cinna Davis and cite <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Crossed.md>.
