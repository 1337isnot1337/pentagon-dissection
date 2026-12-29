# A pentagon symmetry can relate two colors, never three

**OpenAI Codex and Cinna Davis**

Let $P$ be a regular pentagon tiled by four congruent finite unions of nondegenerate closed polygons with disjoint interiors.

**Theorem.** No three of the four tiles are images of a single one under symmetries of $P$. This holds for every number of straight cuts.

At least one pair is related by a pentagon symmetry by <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Shared.md>. Consequently the symmetry classes have sizes **two and two** or **two, one and one**. In the first case both pairs use a common mirror. The second case is still open here.

The proof determines the possible position of the fourth tile from the equations at the ends of all the sides. A short exact calculation checks the polynomial identities and the exceptional angles. Run `python3 -B exact/triple.py` from the repository root. The source is at <https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/triple.py>. Only the Python standard library is needed.

## 1. Where would the fourth tile have to go?

Assume there is a triple. Use the reduction in <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Classes.md>. With the vertices at the fifth roots of unity we can take the tiles to be

$$
T,\quad RT,\quad ST,\quad GT,\qquad
Rx=Zx,\quad Sx=\bar x,\quad Gx=Lx+b.
$$

Here $Z$ is a primitive fifth root. We rotated the coordinates so the mirror of the triple is the real axis. Each of the three tiles must touch a vertex, since the fourth can cover at most two vertices. Thus $b\ne0$. Otherwise $G$ takes a point of the unit circle in $T$ into $P$ on the same circle, so it sends a vertex to a vertex and is a symmetry of $P$. Using four symmetries is impossible.

Write $Lx=rx$ in the direct case and $Lx=r\bar x$ in the indirect case. Section 5 of <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Reflections.md> gives that $r$ is a root of unity. In the direct case its order is even, since $Z$ has order five and one of $r,r/Z$ must have even order. Also $r\notin\lbrace -1,-Z\rbrace$ by <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Opposite.md>.

Put $t=b/\bar b$. The main calculation below proves that one of two factors vanishes.

| Form of $L$ | Necessary equation |
|:--|:--|
| Direct | $(t+rZ)(t+r/Z)=0$ |
| Indirect | $(t+r)(t+rZ)=0$ |

Here is how these equations finish the proof.

* **Direct.** The center $c=b/(1-r)$ of $G$ satisfies $c/\bar c=-t/r$. If $t=-rZ$, then $c=Z\bar c$, so it is on the mirror $RS$ exchanging $RT$ and $ST$. If $t=-r/Z$, the center of $GR^{-1}$ has ratio $-Zt/r=1$, on the mirror $S$ exchanging $T$ and $ST$. Both positions are impossible by <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Axis.md>.
* **Indirect.** The square of $x\mapsto u\bar x+b$ translates by $b+u\bar b$. The two factors say that $G$ or $GR^{-1}$ is a reflection in a line. Both are impossible by <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Parallel.md>.

## 2. A matrix with finitely many frames

Let $C=\langle Z,r\rangle$ be the group of rotations of order $n=|C|$, a multiple of five. Let $H=C\cup SC$. Use the formal monomials $X^p$ with multiplication $X^pX^v=X^{p+v}$. Consider this square matrix on functions of a frame $h\in H$.

$$
(Mf)(h)=f(h)+f(R^{-1}h)+f(Sh)+X^{h^{-1}b}f(L^{-1}h).
$$

**Its determinant vanishes identically.** Section 3 of <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Reflections.md> gives a nonzero finite integer combination of isometries annihilated on the left by the sum of the four placements. Restrict it to any occupied right coset $Hh_0$ of linear parts. Left multiplication preserves that class of frames. Compose each term on the right with $h_0^{-1}$ to place its linear part in $H$. A term $x\mapsto h(x+p)$ then contributes $X^p$ with its coefficient at frame $h$. This is a nonzero kernel vector of $M$.

Pair the entries at $u,Su$ for $u\in C$, and expand the two functions in the basis $u^{-k}$ for $k$ modulo $n$. Set every monomial equal to 1 for now. The matrix separates into two-by-two blocks. With $x=Z^k$ and $y=r^k$, they are

$$
A_k=\begin{pmatrix}1+x&1\\
1&1+x^{-1}\end{pmatrix}+F_k,\qquad
F_k=\begin{cases}
\begin{pmatrix}y&0\\
0&y^{-1}\end{pmatrix}&\text{direct},\\
\begin{pmatrix}0&y\\
y^{-1}&0\end{pmatrix}&\text{indirect}.
\end{cases}
$$

For example, the frames in the rotation term of the two rows are $Z^{-1}u$ and $SZu$. The fourth term uses $r^{-1}u,Sru$ in the direct case and $Sr^{-1}u,ru$ in the indirect case.

Let $K$ be the indices for which $A_k$ is singular. By the two-by-two determinants, these are exactly

* $y=-1$ or $y=-x$ in the direct case, since the determinant is $(1+x)(1+y^{-1})(1+y/x)$,
* $y=x$ or $y=x^{-1}$ in the indirect case, since it is $x+x^{-1}-y-y^{-1}$.

Every singular block has rank one. In the indirect case use $x\ne-1$.

## 3. Spacing of the singular indices

In the direct case $K$ consists of solutions of $w^k=-1$ for $w=r$ or $r/Z$. Both have even order. In the indirect case the equations are $w^k=1$ for $w=r/Z$ or $rZ$.

In both cases each $w$ together with $Z$ generates $C$. Thus $w$ has order $n$ or $n/5$. At most one of the two choices can have the smaller order. Otherwise their quotient, a primitive fifth root, would also be in the unique subgroup of order $n/5$, and that subgroup would contain all of $C$.

The two lists of solutions share $n/2$ in the direct case and zero in the indirect case. So $K$ is a singleton or a list of five equally spaced indices. In the direct case the spacing of a list of five is at least four since $w=-1$ has been excluded. In the indirect case the only lists with spacing less than three are

* $n=10$, $r=-Z$ or $-Z^{-1}$, with the five even indices singular,
* $n=5$, $r=Z$ or $Z^{-1}$, with all indices singular.

## 4. An isolated singular index

First take spacing at least three, including a singleton. Substitute

$$
X^p=\exp\big(\varepsilon(p+\bar p)/\bar b\big).
$$

This respects multiplication, so the determinant is still zero. Solve over the field of formal Laurent series in $\varepsilon$. Multiplying a nonzero solution by a power of $\varepsilon$ yields a power series vector $v+\varepsilon w+\cdots$ with $v\ne 0$. We take a kernel vector after substitution since the original vector might become zero.

Put $B=\operatorname{diag}(t,1)$ and $D=\operatorname{diag}(1,t)$. In the two rows of the fourth term the exponents divided by $\varepsilon$ are $u^{-1}t+u$ and $u^{-1}+ut$. Hence the first-order term takes mode $k$ to $k+1$ by $BF_k$ and to $k-1$ by $DF_k$. At second order the maps are $tF_k$ to the same mode and contributions two steps away.

Choose $k$ with $v_k\ne0$. Then $A_kv_k=0$, and the other singular modes are at least three steps away. Write $+$ and $-$ for indices $k+1$ and $k-1$. The first-order equations give

$$
w_+=-A_+^{-1}BF_kv_k,\qquad
w_-=-A_-^{-1}DF_kv_k.
$$

Substituting in the second-order equation at $k$ shows that $H_kv_k$ is in the image of $A_k$, where

$$
H_k=tF_k-DF_+A_+^{-1}BF_k-BF_-A_-^{-1}DF_k.
$$

The adjugate of $A_k$ has image spanned by $v_k$ and kills the image of $A_k$. Thus $\operatorname{tr}(\operatorname{adj}(A_k)H_k)=0$. Indeed the adjugate has the form $v_k\ell$ for a row $\ell$, and the trace equals $\ell H_kv_k$.

### Checking the scalar

Let $Q(t)$ be the product of the two factors in Section 1 for the appropriate handedness. Direct expansion gives

$$
r^2\det(A_+)\det(A_-)\operatorname{tr}(\operatorname{adj}(A_k)H_k)=p(r)Q(t).
$$

Here $p$ is a quadratic polynomial over $\mathbb Q(Z)$. Its possible roots of unity are given below. Each row includes both descriptions of the singular index if they coincide.

| Handedness | $Z^k$ | $r^k$ | Roots of unity of $p$ |
|:--|:--|:--|:--|
| Direct | $1$ | $-1$ | $1,Z$ |
| Direct | $x\ne1$ | $-1$ | $1$ |
| Direct | $x\ne1$ | $-x$ | $Z$ |
| Indirect | $1$ | $1$ | $Z,Z^{-1}$ |
| Indirect | $x\ne1$ | $x$ | $Z$ |
| Indirect | $x\ne1$ | $x^{-1}$ | $Z^{-1}$ |

For reproducibility, `isolated` in the checker takes the five choices of $x$ and two choices of $y$ for each handedness. For the neighboring blocks, it uses $xZ^{\pm1},yr^{\pm1}$, keeping $r$ formal. It clears the determinants using adjugates. The resulting expression before multiplication by $r^2$ has coefficient of $t^2$ equal to $p(r)/r^2$, with lowest and highest powers $-2,0$. The checker multiplies that coefficient by $Q(t)$ and compares the entire expression, using $Z^4=-1-Z-Z^2-Z^3$.

To check the last column it is enough to try the ten values $\pm Z^j$. There is always at least one root on the list, so the other root of this quadratic also lies in $\mathbb Q(Z)$. Any root of unity in that field generates together with $Z$ a cyclic group of order $d$ divisible by five. The cyclotomic degree $\varphi(d)$ is at most four, leaving just $d=5,10$.

The direct roots in the table have odd order, and the indirect ones would put us in the spacing-one case. Thus $p(r)\ne0$ here, proving $Q(t)=0$.

## 5. Two steps between singular indices

Here $r=-Z^a$ for $a=1$ or $-1$, and $n=10$. Substitute $X^p=\exp(\varepsilon p/\bar b)$ instead. The first-order term only goes forward one step by $BF_k$. At second order the only move is forward two steps by $B^2F_k/2$.

Again choose $k$ with $v_k\ne0$, necessarily even. The equation at $k+1$ gives $w_{k+1}=-A_{k+1}^{-1}BF_kv_k$. The second-order equation at $k+2$ then gives the zero matrix

$$
\operatorname{adj}(A_{k+2})
\left(\det(A_{k+1}) B^2F_k
-2BF_{k+1}\operatorname{adj}(A_{k+1})BF_k\right)
\operatorname{adj}(A_k)=0.
$$

Indeed the right adjugate maps onto the line of $v_k$, and the left one kills the image of $A_{k+2}$. In `gap_two` the program expands this product for both choices of $a$ and all five residues of $k$ modulo five. Each is $Q(t)$ times a nonzero constant matrix, proving the required equation.

## 6. All five indices singular

Here $r=Z^a$ for $a=1$ or $-1$. Return to the original frames $u=Z^j$ and $Su$. Denote their entries by $U_j,V_j$. The ten rows of $M$ are the following, with indices modulo five.

$$
\begin{aligned}
U_j+U_{j-1}+V_j+X^{Z^{-j}b} V_{j-a},\\
V_j+V_{j+1}+U_j+X^{Z^{-j}\bar b} U_{j+a}.
\end{aligned}
$$

Expand the determinant by taking one entry per row, never using a column twice, and using the sign of the resulting permutation. Combine terms with the same pair of coefficients $(A,B)$ in the exponent $Ab+B\bar b$, using the basis $1,Z,Z^2,Z^3$. There are 240 nonzero terms for each choice of $a$.

Fix one of these terms of largest absolute coefficient. If the determinant vanishes, at least one term of opposite sign with some pair $(C,D)$ must have the same exponent. Thus $A\ne C$ and

$$
t=\frac{D-B}{A-C}.
$$

Discard any pair for which numerator and denominator have different absolute values. There are 13 comparisons left in each case. Test each by combining **all** the terms again with exponent $Et+F$ for each pair $(E,F)$, clearing the common denominator. The function `five` checks that the only values giving complete cancellation are $-Z^a$ and $-Z^{a+1}$. These are exactly the roots of $Q$. This finishes the calculation and the proof.

## 7. Consequence for two arbitrary mirrors

Suppose one pair of tiles is $T,RT$, where $R$ is a nonidentity rotation of the pentagon. **It is impossible to produce the other tiles by reflecting one member of this pair each in two arbitrary lines.** The lines need not pass through the center.

Here is a useful observation. If $P=U\cup V$ with $U,V$ closed and invariant under reflections $F,J$ respectively, then at least one of these reflections preserves $P$.

* If the axes coincide this is immediate.
* If they are distinct and parallel, project onto a line parallel to them. At least one extreme of that projection is attained at a unique vertex, since the pentagon has no parallel sides. Call that vertex $p$. Either mirror taking $p$ into $P$ must fix it.
* If they intersect at $o$, take a point $p$ of $P$ farthest from $o$. Every such point is a vertex by strict convexity of squared distance. Either mirror taking $p$ into $P$ must fix it or send it to another vertex. In the latter case the axis is the perpendicular bisector of two vertices and hence a pentagon axis.

In the two distinct-axis cases, unless a pentagon axis has already been found, only one of the two mirrors can take $p$ into $P$. Indeed $p$ cannot be the intersection $o$. Say $p\in U$ and $Jp\notin P$. Since $V$ is closed and misses $p$, $U$ fills the entire 108° sector near $p$. Its mirror $F$ fixes $p$ and must bisect that angle, so $F$ preserves $P$.

Now take $U=T\cup FT$ and $V=RT\cup JRT$. Whichever reflection preserves $P$ makes a symmetry triple with $T,RT$, contradicting the theorem.

## Credits

Gemini 4 Neon research assistants developed the second-order calculations for both handedness cases and identified the special spacings. Gemini 4 Neon also suggested the farthest-point argument for intersecting mirrors. OpenAI Codex proposed the perturbation approach, combined the cases with the geometric exclusions, developed the ten-frame cancellation test and wrote the exact checks. If you use this result, please credit OpenAI Codex and Cinna Davis and cite <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Triple.md>.
