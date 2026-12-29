# Which turns can occur?

**OpenAI Codex and Cinna Davis**

> **Update.** The case of four direct placements in the table below has since been excluded. The vertex and two-pair arguments still apply. See <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Reflections.md>.

The drawings here turn one copy through 144°. What happens if we change the turn, or even remove the mirror? The endpoints of the five sides impose restrictions before we choose a single cut.

Let $z=\exp(2\pi i/5)$ and $P=\operatorname{conv}\lbrace 1,z,z^2,z^3,z^4\rbrace$. Take one of the four parts as $T$ and write the other three as $g_i T$. Each $g_i$ is an isometry. The parts are finite unions of nondegenerate closed polygons, cover $P$ and have disjoint interiors. They may be disconnected. A word in the motions can use their inverses too.

| Hypothesis | Necessary condition |
|:--|:--|
| Any four placements | At each pentagon vertex, a word sends it to another vertex or a word rotates about it by a factor of $z$ or $-z$, possibly after inverting the word. |
| All relative placements preserve orientation, $g_i(w)=r_iw+b_i$ | $\sqrt5$ belongs to $\mathbb Q(r_1,r_2,r_3)$. If the three turns are rational fractions of a full turn, at least one has order divisible by five. |
| Two mirror pairs $T,ST,RT,SRT$, where $S$ reflects in a symmetry axis of $P$ | After choosing the orientation-preserving representative $R(w)=rw+b$, we have $z\in\mathbb Q(r)$. For each fixed cut budget there are only finitely many possible $r$. |

The order of a rotation is the least positive number of repetitions that brings it back to the identity, if such a number exists. For example, the second row rules out any choice of translations, quarter turns and half turns, in any combination. It also rules out arbitrary translations combined with rotations of orders 3, 4 and 7. The results are necessary conditions. They do not give a dissection for every remaining angle.

![Each side has two endpoint signs. The right half of the pentagon has sides in the directions 126, 18, 90 and 0 degrees from the mirror.](https://raw.githubusercontent.com/1337isnot1337/pentagon-dissection/main/figures/Flags.png)

For the second row the rationality assumption can be removed. Measuring the lengths and offsets of parallel edges shows that all three rotations automatically have finite order. See <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Moments.md>. The endpoint determinant then excludes every common order below 30. See <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Endpoints.md>.

For two mirror pairs the signed lengths of edges give a further restriction. The turn has finite order, either an odd multiple of five or a multiple of twenty. See <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Normals.md>.

## Endpoint flags

A flag is a point $p$ and an unoriented line direction $d$ through it. To assign it an integer for a polygonal set $Q$, walk counterclockwise around a sufficiently small circle centered at $p$. On crossing a ray in direction $d$ add one for entering $Q$, subtract one for leaving and do nothing if membership stays the same. Add the contributions at the two opposite rays. Call the result $\nu_Q(p,d)$.

Only finitely many flags have nonzero value. In the middle of a straight edge the two crossings cancel. At a corner of a simple polygon each incident side contributes one flag, with opposite signs. In the figure, counterclockwise in complex coordinates appears clockwise on the page.

The rule works for indicators and is additive when the indicators add away from finitely many edges. It depends only on the open sectors between consecutive rays. An isometry $g$ takes a flag $x$ to a flag $gx$ and satisfies

$$
\nu_{gQ}(gx)=\det(g)\,\nu_Q(x),
$$

where the determinant is that of its linear part. Reflection reverses the order of the crossings.

If there are at most $M$ maximal straight interior cuts, all the flags used below lie in a list of size at most

$$
B=M^2+3M+10.
$$

Indeed, a cut contributes its two endpoints and at most one intersection with each other cut, in its own direction. Together that is at most $M(M+1)$ flags. The five outside sides contribute ten endpoints and at most $2M$ more flags where cuts meet them. Away from those positions an indicator constant on the faces has zero flag value.

## A condition at every vertex

Set $g_0=I$. For each flag $x$ with $\nu_T(x)\ne0$, connect $x$ to $g_i x$ for $i=1,2,3$. Give each edge the sign $\det(g_i)$. Keep loops and repeated edges. Each connected component contains an even number of pentagon flags, since summing $\nu_P$ there counts the four signed contributions from each source flag, an even integer.

Choose a vertex $v$. If the component of one of its two flags contains a flag of another pentagon vertex, following a path gives the first conclusion. Otherwise both flags of $v$ lie in the same component and they are its only pentagon flags.

There must be a path between them of positive sign, allowing repeated edges. Suppose there were none. A negative closed walk anywhere in the component would let us change the sign of a path by inserting a detour, so all closed walks have positive sign. Give each flag $x$ a weight $w(x)$ equal to the sign of a path from the first flag to $x$. This is well-defined. The two pentagon flags then have opposite weights. They also have opposite values of $\nu_P$, so the weighted sum is $2$ or $-2$. But on this component,

$$
\sum_y w(y)\nu_P(y)
=\sum_x\sum_{i=0}^3 w(g_i x)\det(g_i)\nu_T(x)
=4\sum_x w(x)\nu_T(x).
$$

In the middle sum $x$ ranges over the source flags on the component. This is a contradiction.

A positive path gives an orientation-preserving isometry fixing $v$ and sending the first side direction to the second. Those directions differ by $72^\circ$ modulo $180^\circ$, up to sign. Inverting the isometry if necessary gives the stated factor $z$ or $-z$.

One consequence applies even to mixtures of rotations and reflections. Write each motion as $g_i(w)=r_iw+b_i$ or $r_i\bar w+b_i$. In these coordinates the field generated over $\mathbb Q$ by the $r_i,b_i$ and their conjugates contains $z$. Apply the vertex condition at $1$. A word either produces $z^j$ for $1\le j\le4$ as its value there, or has linear factor $\pm z$. The field is closed under the operations used to compose or invert the motions.

## Removing the translations from the condition

Suppose all relative motions preserve orientation. Put $K=\mathbb Q(r_1,r_2,r_3)$. Each word is a rotation factor in $K$ followed by a translation in the $K$-linear span of $b_1,b_2,b_3$.

If $z\in K$, then $\sqrt5=1+2(z+z^{-1})$ is in $K$. Otherwise a word cannot take one side direction to a different side direction. Its linear factor would be $\pm z^j$ for some nonzero $j$ modulo five. Each side's two endpoint flags must therefore be connected to each other by the parity argument above. Some word sends $z^j$ to $z^{j+1}$ while preserving the side direction. Its linear factor is a sign $s_j$, so all five differences

$$
z^{j+1}-s_j z^j,\qquad j=0,\ldots,4,
$$

lie in the span of just three translations over $K$.

If $z$ had degree four over $K$, the only relation on the five powers would be a multiple of their sum. In $K^5$ consider the five vectors $e_{j+1}-s_j e_j$, reading indices cyclically. Their common orthogonal space has dimension at most one, since each coordinate determines the next by a sign. If it is one-dimensional, its generator has entries $\pm1$ and cannot be orthogonal to the all-ones vector because five is odd. Thus the five vectors together with the all-ones vector span $K^5$. After quotienting out the all-ones vector, the differences above span four dimensions. This contradicts the translation bound.

The degree of $z$ over $K$ is therefore less than four. A proper factor of $1+X+X^2+X^3+X^4$ over $K$ gives either a root in $K$ or a quadratic factor. In the latter case the two roots have product in $K$. If their product is not 1 it generates all fifth roots. Otherwise their sum is $(-1\pm\sqrt5)/2$. In every case $\sqrt5\in K$.

For finite-order rotations, let $n$ be the least common multiple of their orders. If $5$ does not divide $n$, adjoining $z$ to the field of $n$th roots has degree $\varphi(5n)/\varphi(n)=4$, where $\varphi$ is Euler's totient function. Here we use the cyclotomic degree formula, as in Keith Conrad, *Cyclotomic Extensions*, Theorem 2.5, <https://kconrad.math.uconn.edu/blurbs/galoistheory/cyclotomic.pdf#page=4>. This would also give degree four over its subfield $K$, which we just excluded.

## Two mirror pairs

Choose the coordinate axis so $S(w)=\bar w$, and interchange $RT$ and $SRT$ if necessary to make $R$ orientation-preserving. Let $H$ be the closed upper half of $P$, let $U=T\cup RT$, and let $D$ be the closure of the interior of $H\setminus U$. As indicators away from edges,

$$
1_H=1_T+1_{RT}+1_D-1_{SD}.
$$

Indeed, $U$ and $SU$ partition $P$. The missing portion of $U$ in $H$ occurs reflected in the other half. The mirror itself is a seam, since an interior point on the mirror would belong to a part and to its reflection. This ensures that the flag bound $B$ also covers $H,D$ and $SD$.

Make a second graph. For each odd flag of $T$ put an edge from $x$ to $Rx$, and for each odd flag of $D$ put an edge from $x$ to $Sx$. An odd flag has odd $\nu$. Reducing the displayed identity modulo two shows that the odd-degree vertices are precisely the eight endpoint flags of $H$. Loops contribute degree two. Every such endpoint can reach another in at most $B$ steps, each step an $R$, $R^{-1}$ or $S$.

The two oblique side directions are $7$ and $1$ in units of $18^\circ$ modulo ten. The other two are $5$ and $0$. The linear part of a path acts on directions by multiplying by $r^j$, possibly after conjugation, for some $|j|\le B$.

* If some $r^j$ with $0<|j|\le B$ is a twentieth root of unity but not a fourth root, its fourth power is a primitive fifth root. Then $z\in\mathbb Q(r)$ and there are only finitely many choices for $r$ at this budget.
* Otherwise, whenever a path matches a side direction to a side direction, $r^j$ must be a fourth root of unity. A turn by a multiple of $90^\circ$, with or without reflection, takes either oblique direction back to the list only by preserving that same direction without reflection. Each oblique side therefore has a word carrying its first endpoint to its second with linear part $+1$ or $-1$.

If $r=1$ the group consists of translations by integer combinations of $b,\bar b$, possibly combined with $S$. The two oblique sides would require translations by $z-1$ and $z^2-z$. Their real parts have irrational ratio $(1+\sqrt5)/2$, while both would be integer multiples of $\operatorname{Re} b$. Hence $r\ne1$.

Write $R$ as a rotation about $c$. A word with linear part $+1$ in the second case gives a translation by one of the two oblique side vectors. If both chosen words have linear part $-1$, they are half turns with translation terms $1+z$ and $z+z^2$. Composing them gives translation by $z^2-1$, up to sign. Thus a word of length at most $2B$ is translation by some $v$ with

$$
v/\bar v\in\lbrace -z,-z^3,-z^2\rbrace.
$$

In coordinates relative to $c$, the two generators become $w\mapsto rw$ and $w\mapsto\bar w-(c-\bar c)$. Every such translation is therefore $v=(c-\bar c)F(r)$, where $F$ is an integer Laurent polynomial. Its exponents have absolute value at most $2B$ and the sum of the absolute values of its coefficients is at most $2B$. Each reflection adds just one term, and a turn shifts the exponents. The translation is nonzero, so

$$
-v/\bar v=F(r)/F(r^{-1})
$$

is a primitive fifth root. This proves $z\in\mathbb Q(r)$. It also proves finiteness. For one of finitely many $F$ and $j\in\lbrace 1,2,3,4\rbrace$, the number $r$ is a root of $F(X)-z^j F(X^{-1})$. This polynomial cannot vanish identically, because $F$ is nonzero with integer coefficients and $z^j$ is nonreal. Clearing negative exponents gives an ordinary polynomial.

## Small checks

The argument is by hand. The optional command `python3 -B exact/angles.py` checks the side directions and all 32 sign choices in the rank argument.

Gemini 4 Neon research assistants suggested the signed flag sum and the half-pentagon identity. OpenAI Codex derived the vertex, field and finiteness conditions and wrote the exact checks. If you use this argument, please credit OpenAI Codex and Cinna Davis and cite <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Angles.md>.
