# Three direct copies and one reflected copy

**OpenAI Codex and Cinna Davis**

> **Update.** The newer argument requires a relative turn of finite even order among the three direct copies, including when some angles are irrational. The translation and glide argument below applies separately to two shapes. See <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Reflections.md>.

Suppose three copies use only rotations and translations, and the fourth also uses a reflection. **The three direct copies cannot all have turns of odd order relative to one another.** For example, this excludes three direct copies turned by multiples of 72° with a fourth reflected about any line. Translations and disconnected pieces are allowed.

The proof ends with a simpler obstruction about a translation and a glide reflection. That obstruction works even if the two pairs use different shapes.

## A translation and a vertical glide

Let $P$ have vertices $1,z,z^2,z^3,z^4$ with $z=\exp(2\pi i/5)$. It has a vertical left side. Consider the four sets

$$
A,\qquad A+b_0,\qquad C,\qquad J(C),\qquad J(x)=-\bar x+d_0 .
$$

Here $A,C$ are finite unions of nondegenerate closed polygons. We claim these sets cannot cover $P$ with disjoint interiors. Write $t=\operatorname{Re} b_0$, $D=\operatorname{Re} d_0$. On horizontal coordinates the two motions act by $x\mapsto x+t$ and $x\mapsto D-x$.

![The three horizontal coordinates of the vertices would have to fall on alternate marks of one ruler](https://raw.githubusercontent.com/1337isnot1337/pentagon-dissection/main/figures/Projection.png)

The three horizontal coordinates are

$$
a=\cos(4\pi/5),\qquad b=\cos(2\pi/5),\qquad c=1,\qquad
\frac{b-a}{c-b}=\frac{1+\sqrt5}{2}.
$$

Let $[x]$ denote a point mass on the real axis. For a direction $v$, let $p_v$ be the signed endpoint flags of $P$ in direction $v$, projected onto this axis. Write $A_v,C_v$ for the corresponding lists for the two shapes. The flag rule is at <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Angles.md>.

Write $U[x]=[x+t]$, $W[x]=[D-x]$, and let $v'$ be the reflected direction. Since directions are unoriented, reflection across the horizontal axis has the same effect on them as reflection across the vertical axis. Reflection reverses flag signs. Thus

$$
p_v=(1+U)A_v+C_v-W C_{v'},\qquad p_{v'}=-p_v.
$$

The second identity uses the horizontal symmetry of $P$. Add the first identity for $v$ to the image under $W$ of the identity for $v'$. The $C$ terms cancel, and $WU=U^{-1}W$ gives

$$
(1-W)p_v=(1+U)(A_v+U^{-1}W A_{v'}).
$$

Up to overall signs, the upper left and upper right sides give $p_v=[a]-[b]$ and $[b]-[c]$. No other side of $P$ is parallel to either.

If $t=0$, reduce the integer coefficients modulo two. The two equations require reflection $W$ to preserve both pairs of coordinates. This would require $D=a+b=b+c$, impossible.

If $t\ne0$, identify $[x+t]=-[x]$ in all finite real combinations of point masses. Concretely, for each coset of $t\mathbb Z$, keep one coordinate and sum the coefficients on that coset with alternating signs. The coordinates for different cosets are independent. The two equations now give

$$
[a]-[D-a]=[b]-[D-b]=[c]-[D-c].
$$

We still need one measurement from the vertical side. On each vertical line record the length facing left minus the length facing right. These real numbers add under disjoint-interior union. The list for $P$ is $L[a]$, with $L$ the side length. The lists for $A,C$ give

$$
L[a]=(1+U)A_{\mathrm{vert}}+(1-W)C_{\mathrm{vert}},
$$

since $J$ swaps left and right. Apply $1+W$. The $C$ term disappears and the $A$ term vanishes under our alternating sum. Therefore $[D-a]=-[a]$.

All three differences above equal $2[a]$. A difference of two signed unit vectors can give $2[a]$ only if the first equals $[a]$ and the second equals $-[a]$. It follows that $b-a$ and $c-a$ are both even integer multiples of $t$. This contradicts the irrational ratio in the diagram.

## Why an odd rotation group would force those two pairs

Now suppose $P$ is tiled by four congruent copies

$$
T,\quad r_1T+b_1,\quad r_2T+b_2,\quad s\bar T+b_3 ,
$$

with $|s|=1$. Suppose $r_1,r_2$ generate a group of odd order $m$. We include $m=1$. Write $\mu_n$ for the group of $n$th roots of unity. Let $G$ consist of the $m$ rotations by $\mu_m$ and their products with $x\mapsto s\bar x$. No condition on the argument of $s$ is needed.

We use the endpoint determinant from <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Endpoints.md>. The changes for the reflection matter, so we give the equations explicitly. Let $L_i$ be the four linear parts, $b_0=0$, and write

$$
M_{g,h}=\sum_{i:\ L_i h=g}\det(L_i)X^{g^{-1}b_i},\qquad g,h\in G.
$$

The exponents belong to the finitely generated additive group containing the flag positions and translations and all their images under $G$. The ring of integer sums of monomials $X^p$ is a Laurent polynomial ring. Write $\Delta=\det M$. Replacing each exponent $p$ by $k^{-1}p$ for $k\in G$ simply reindexes rows and columns by right multiplication by $k$, leaving $\Delta$ unchanged.

### The determinant at 1

Let $o_1,o_2,o_3$ be the orders of $r_1,r_2,r_2/r_1$. Then

$$
\Delta(1)=2^{m/o_1+m/o_2+m/o_3}.
$$

In fact, index the rows by a rotation or the reflection followed in the product by a rotation, writing them as $R^j$ and $S R^j$ with $R$ a generating rotation and $S(x)=s\bar x$. In each of the two blocks, the cyclic shifts diagonalize on the vectors of powers of $m$th roots. The rotation shifts in the two blocks have opposite signs in the indices because $RS=SR^{-1}$. The reflected copy interchanges the blocks with a minus sign. Thus for frequency $k$, putting $x=r_1^k$, $y=r_2^k$, the two-by-two determinant is

$$
(1+x+y)(1+x^{-1}+y^{-1})-1
=(1+x)(1+y^{-1})(1+y/x).
$$

For each odd $o$, the product of $1+w$ over all $o$th roots $w$ is 2, by evaluating $Y^o-1$ at $-1$. This gives the formula. In particular $\Delta(1)$ is nonzero.

### The contribution of one side

Choose any pentagon side with direction $v$ and endpoints $p,q$ in positive boundary order. Put $E=X^p-X^q$. For each $g\in G$ take the flags of $T$ in direction $gv$, and apply $g^{-1}$ to their positions, leaving the coefficients unchanged. Write the resulting list as $F_g$. The equations are $MF=E u$.

To see the right side, the row $g$ is zero unless $gv$ is a side direction. In that case $g$ or $-g$ is a symmetry of $P$ since both the chosen and target side are pentagon sides. In the first case $u_g=\det g$. In the second, both endpoints in the frame are negated, so $u_g=-\det(g)X^{-p-q}$.

Let $k=\gcd(m,5)$. There are exactly $k$ direct rows contributing at 1, each with sign $+1$, since $m$ is odd. The sum for the reflected rows is $\epsilon k$, where

* $\epsilon=-1$ if $s\in\mu_m\mu_5$,
* $\epsilon=+1$ if $s\in-\mu_m\mu_5$,
* $\epsilon=0$ otherwise.

These cases are disjoint since $m$ is odd. For the two sums of entries of $H(1)=M(1)^{-1}u(1)$, over direct and reflected rows respectively, the equations give

$$
\begin{pmatrix}3&-1\\
-1&3\end{pmatrix}^{-1}
\binom{k}{\epsilon k}
=\frac{k}{8}\binom{3+\epsilon}{1+3\epsilon}.
$$

The common denominator of these sums is 4, 2 or 8 for $\epsilon=-1,+1,0$, respectively. Call this integer $h$.

Exactly as in the endpoint determinant proof, a common reduced denominator of $H$ divides both $\Delta$ and $E$. Its value at 1 is a multiple of $h$. Rotating that divisor through the $m$ rotations gives coprime factors since $m$ is odd and the directions are distinct. Thus $h^m\mid\Delta(1)$.

If $5\nmid m$, there is more. Repeat the argument for the five sides. All $5m$ directions obtained by rotations are distinct as unoriented lines, so $2^{5m}\mid\Delta(1)$, impossible since the exponent in the determinant formula is at most $3m$.

Suppose then that $5\mid m$. If the three direct linear parts are distinct, all $o_i$ are at least three and at least one exceeds three. The exponent is strictly less than $m$, again impossible. The three direct linear parts cannot all agree since $m\ge5$. With exactly two equal the orders are $1,m,m$ in some order. The exponent $m+2$ is less than $2m$. This forces $h=2$ and hence $s\in-\mu_m$.

### Orienting the glide

Take one of the repeated direct placements as the reference. The two identical linear parts now give $A,A+b_0$. The other two copies are $C,J(C)$, where $J(x)=u\bar x+d_0$ has $u\in-\mu_m$ by composition.

We claim $u\in-\mu_5$. Otherwise $J$ carries no side direction of $P$ to another or to itself, since this would require $u\in\pm\mu_5$ and $m$ is odd. Join each flag of $A$ to its translate and each flag of $C$ to its image by $J$. The signed flag sum from $P$ on each component is even, including the reflected contributions. Both endpoints of each side must therefore belong to the same component, since words contain only two linear parts, the identity and the linear part of $J$.

A connecting word must be a translation. Writing $Lx=u\bar x$, every translation in the group lies in the integer span of $b_0,Lb_0,d_0+Ld_0$. Indeed conjugating a translation by $J$ applies $L$ to its vector, and $J^2$ translates by $d_0+Ld_0$. But the five side vectors $(z-1)z^j$ span four dimensions over the rationals. Three generators cannot suffice.

Thus $u=-z^j$ for some $j$. Rotating the whole configuration by a power of $z$ makes $u=-1$, since two is invertible modulo five. This is exactly the vertical glide excluded at the start.

## Checks and attribution

Run `python3 -B exact/test_mirror.py` from the checkout root. It checks 341 integer determinants through odd order 15, both signs across 2,200 reflected shifts through odd order 31, sample shifts outside the two cosets and the projection identities. The proof does not use a search over translations.

Gemini 4 Neon research assistants proposed a group-ring argument for a reflected placement with an irrational angle and the analysis of the signed-length equations. OpenAI Codex derived the determinant bound for the dihedral group, the three-coordinate obstruction and the exclusion of all odd orders, and wrote the checks. If you use these results, please credit OpenAI Codex and Cinna Davis and cite <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/OneMirror.md>.
