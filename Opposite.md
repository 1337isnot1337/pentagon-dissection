# A half-turn and a mirror cannot work together

**OpenAI Codex and Cinna Davis**

Suppose four congruent polygonal sets tile a regular pentagon, with three copies placed directly and one turned over. **No two of the three direct copies can differ by a half-turn.** The number of components and the slopes of the cuts are unrestricted.

This excludes the last possible source of irrational orientations in <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Mixed.md>. In particular, **every relative orientation in a polygonal solution is a rational fraction of a turn**, in coordinates with a vertex at 1. See <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Orientations.md> for a common denominator in terms of the cut count.

The proof uses two finite calculations. A subdivision of a four-dimensional box forces one placement to be a specific symmetry of the pentagon. A second calculation excludes that symmetry. Both can be replayed with integer arithmetic.

## What to run

From the checkout root, with a C++17 compiler, gzip and Python 3.10 or later, run

```sh
set -e
mkdir -p build
c++ -O2 -std=c++17 -fsanitize=undefined -fno-sanitize-recover=all exact/panes.cpp -o build/panes
gzip -dc exact/Proofs/panes.gz | build/panes --check
python3 -B exact/disks.py
python3 -B exact/test_disks.py
```

The first check should report **154,835 leaves** and maximum depth **43**. The second checks 12 intervals covering the entire range of half-turn centers. The third recomputes the 453 disk rows in a second basis and tests five corruptions. No solver or external Python package is needed. To repeat the subdivision from scratch, run the executable without arguments. With `--emit` it writes a fresh proof tree to standard output.

## 1. Normalize the placements

Let $z=\exp(2\pi i/5)$ and take $P$ to be the convex hull of the fifth roots of unity. If two of the direct copies differ by a half-turn, use the third direct copy as reference. The direct linear parts are now $1,r,-r$. At the fifth power the last two cancel in the signed boundary lengths. This forces the indirect phase to be a fifth root of unity. The projection and slice argument in <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Mixed.md> then puts the indirect placement on a mirror of $P$ and the half-turn center on that mirror.

It remains to rule out the following four copies. This part works even for a measurable $T$, with the tiling identities holding almost everywhere.

$$
T,\quad S(T),\quad F(T),\quad G(T),
$$

$$
Sx=\bar x,\qquad Hx=2a-x,\qquad W(x)=rx+c,\qquad F(x)=a+W(x),\qquad G(x)=a-W(x).
$$

Here $a$ is real and $|r|=1$. Write $C=F(T)\cup G(T)$. This set is invariant under $H$ by construction and under $S$ because its complement in $P$ is. In particular $C$ lies in $P\cap H(P)$ up to null sets.

Say that $d$ **fits** if both $a+d$ and $a-d$ belong to $P$. A point $p$ of the essential closure of $T$ must belong to $P$ and $W(p)$ must fit. The essential closure consists of points whose every neighborhood meets $T$ in positive area. Both requirements follow by continuity and closedness. The bounds $|a|\le 1$ and $|c|\le 2$ follow too. Indeed $a$ is a midpoint in $P$, $|W(p)|\le1$ by the unit disk bound on $P$, and $|p|\le1$.

Write

$$
z=u+iv,\qquad z^2=-h+iw,\qquad h=\cos(\pi/5),\qquad u=h-1/2.
$$

We can arrange that **$z$ belongs to the essential closure of $T$**. Every neighborhood of $z$ meets $P\setminus H(P)$ in positive area. Unless $a=u$, the image $H(z)$ misses the unique lowest point $\bar z$ at that height. At $a=u$, move a little from $z$ toward $z^2$. Its image moves out of $P$ from $\bar z$ since the functional $h\operatorname{Re}x-w\operatorname{Im}x$ increases there at rate $h(u+h)-w(v-w)=1-u>0$. Thus either $T$ or $S(T)$ accumulates in positive area at $z$. In the second case replace $T$ by $S(T)$ and $F,G$ by $SFS,SGS$. Independently, exchange $F,G$ if needed so that $\operatorname{Re}r\ge0$.

When $a<0$, the point $1$ also belongs to the essential closure of $T$. Its half-turn image lies outside $P$ and $S$ fixes $1$.

## 2. An exact side match

![A gap at the left side forces two half-disks to overlap. The side of the opposite pentagon must align.](https://raw.githubusercontent.com/1337isnot1337/pentagon-dissection/main/figures/Side-match.png)

Suppose $a<0$ and $\operatorname{Re}r>0$. Find the intersection $x=F(t)$ of the image of the real axis with the vertical line $\operatorname{Re}x=-h$, so $t$ is real. Use these tests.

1. The point is on the open left side of $P$, and $\operatorname{Im}G(z)<\operatorname{Im}x<\operatorname{Im}G(1)$.
2. Neither $W(x)$ nor $W(\bar x)$ fits.

**Claim.** If the tests hold, then $G(y)=z^2y$ for every $y$.

First $x\in G(P)$. Otherwise a sufficiently small open half-disk $U$ just inside $P$ at $x$ misses $G(P)$ and, by the strict exclusions, misses $T$ and $S(T)$ up to null sets. So $F^{-1}U$ belongs almost everywhere to $T$. This is a half-disk centered at the real point $t$. It contains $t+\epsilon$ for all sufficiently small positive $\epsilon$, since $\operatorname{Re}r>0$. It therefore overlaps its reflection in positive area, a contradiction.

Now $G(1)$ and $G(z)$ lie in $P$ by the essential closure conditions. The directed side from $G(1)$ to $G(z)$ goes down, with $G(P)$ on its left. At the height of $x$, the point on that side must be at least as far left as $x$. Yet it is a strict convex combination of the two endpoints in $P$ and $x$ already has the minimum real coordinate of $P$. Both endpoints must be on the left side. The length is a full side length, so $G(1)=z^2$ and $G(z)=z^3$. This proves the claim.

## 3. Tests at four related points

Here is how the other boxes are excluded. Let $f$ be the indicator of $T$ and $b$ the common indicator of $C$ at the four points $a\pm d,a\pm\bar d$. Put $p=a+d$, $q=a-d$ and $V(d)=\bar r(d-c)$. The four equations used by `link` are

$$
\begin{aligned}
f(p)+f(\bar p)&=1_P(p)-b,\\
f(q)+f(\bar q)&=1_P(q)-b,\\
f(V(d))+f(V(-d))&=b,\\
f(V(\bar d))+f(V(-\bar d))&=b.
\end{aligned}
$$

The first two rows count the first two colors. The other rows count the two preimages under $F,G$. If $d$ cannot fit, only $b=0$ is allowed. A term $f(y)$ can be one only when $y$ is possible in $P$ and $W(y)$ can fit.

Each term links to another four equations. A term $f(y)$ in one of the first two rows is the **first term of row three** for $d'=W(y)$. A term in one of the last two rows is the **first term of row one** for $d'=y-a$. Recurse to bounded depth, leaving the incoming term free in its new row. For each candidate $b$, enumerate the permitted sums in each row and return the possible values of that incoming term. At the bottom allow either value whenever the support tests permit it. Uncertain membership in $P$ allows either right side consistent with nonnegativity. Different occurrences of a variable may be treated independently. This only enlarges the set of possibilities.

The root tests are as follows.

* At a point $p\in P$, the first row must admit a solution with $1_P(p)=1$, taking $d=p-a$.
* At $z$, the incoming term has to admit one at both $d=z-a$ and $d=W(z)$, in rows one and three respectively.
* For every real $t$, the incoming term of row three at $d=W(t)$ has to admit zero. Every disk centered at $t$ contains a positive area outside $T$, since $T$ and $S(T)$ are disjoint almost everywhere.

These are limiting tests, including at vertices and on the mirror. For fixed parameters the argument of each indicator in the finite tree is an isometry of the initial point. Avoid the finitely many pullbacks of the exceptional null sets. Approach an ordinary sample through the interior of $P$, approach $z$ through $T$, and approach a real sample through the complement of $T$. Along a subsequence all the finitely many bits are constant. The strict inside and outside tests at the limit still apply to that subsequence. Thus no boundary convention or pointwise identity on a null set is needed.

## 4. Covering all parameters

Parameterize the closed right semicircle by $r(s)=(1+is)^2/(1+s^2)$, $-1\le s\le1$. Start with

$$
(s,a,\operatorname{Re}c,\operatorname{Im}c)\in[-1,1]^2\times[-2,2]^2.
$$

The file `panes.gz` is a tree in preorder. Zero means to bisect a longest interval, breaking ties by the coordinate order above, and check both children. Closed children share their midpoint. A positive integer selects a test to recompute for the whole box. Reaching the depth limit without a test is a failure.

| Test | Leaves | What the verifier checks |
|:--|--:|:--|
| Side match | 2,810 | The hypotheses of Section 2 |
| Support | 56,188 | $W(z)$ cannot fit, or a point in $P$ cannot belong to any color |
| Corner | 3,143 | A required one at $z$ is impossible |
| Other samples | 57,778 | Inconsistent equations at a point of $P$ |
| Mirror | 34,916 | A required zero on the real axis is impossible |

For support at $p$, at least one of $p-a,W(p),W(\bar p)$ must fit. The samples in $P$ are vertices, the midpoint of the left side and convex combinations of these points and the origin. The exact list is in `main`. The tree covers the **parameters**, so the sample points need no density assumption.

### How the rounding works

All lengths in `panes.cpp` are stored in units of $1/D$ with $D=2^{19}$. A `Disk` gives a complex center and an upper bound on the Euclidean error. The integer constants for $h,u,v,w$ each have error below one unit. The static assertions follow from $4h^2-2h-1=0$, $u=h-1/2$, $w^2=1-h^2$, $v^2=1-u^2$ and positivity. Use signed 64-bit arithmetic. The replay above checks for overflow.

* For $X\ge Y\ge0$, $\sqrt{X^2+Y^2}\le X+5Y/12$ by squaring. This gives the bound in `norm`. Truncating two coordinates costs at most two units.
* For the angle parameter with midpoint $s_0$ and radius $\rho$, the distance $|r(s)-r(s_0)|$ is $2|s-s_0|/\sqrt{(1+s^2)(1+s_0^2)}$. Use $\sqrt{1+s_0^2}\ge 1+2s_0^2/5$ and add two units for truncation. Rotating a disk adds at most this rotation error times its center norm, plus two units for the final coordinates. The input radius is preserved by the true rotation.
* For the side test compute $t=(-h-a-\operatorname{Re}c)/\operatorname{Re}r$. If $t_0=N_0/L_0$ is the unrounded midpoint quotient with numerator and denominator errors $\eta,\lambda$, then the error is at most $(\eta+|t_0|\lambda)/(L_0-\lambda)$ when $L_0>\lambda$. Use the truncated absolute quotient plus one unit for $|t_0|$, round the error up and add one unit. In $x$ we know the real coordinate is exactly $-h$.

For $p=X+iY$, membership in $P$ amounts to

$$
\max(-X,hX+w|Y|,-uX+v|Y|)\le h.
$$

The normals have unit length. Thus the error in a left side is at most the disk radius plus $(|X|+|Y|)/D$ for the rounded normal, using the disk center here. Add $1/D$ for the right side. For $d=X+iY$, requiring both $a\pm d$ to belong to $P$ gives

$$
|X|\le h+a,\qquad h|X|+w|Y|\le h(1-a),\qquad u|X|+v|Y|\le h+ua .
$$

Use the favorable endpoint of the interval for $a$ separately in each test, and round the three right sides outward by $1,2,2$ units respectively. All rejections are strict. These are the formulas in `excess` and `fits`.

## 5. The one rotation left

It remains to rule out $G(y)=z^2y$ and $F=HG$. Now the full equation is

$$
f(y)+f(Sy)+f(z^{-2}y)+f(z^{-2}Hy)=1_P(y).
$$

In addition, $f(q)$ vanishes almost everywhere unless both $q$ and $HG(q)$ lie in $P$. The second certificate uses just these facts.

### Eleven intervals by integration

Take disks of a common positive radius $R$ whose centers depend affinely on $a$ throughout one interval. Integrate the equation over each disk and multiply by an integer weight. The four terms on the left become integrals of $f$ over disks of radius $R$ about the four preimages.

* For a **negative weight**, require the entire disk on the right to lie in $P$. A positive weight needs only the upper bound of one disk area. The weights sum to a negative integer, so the weighted right side is strictly negative.
* Collect the terms on the left by their pairs of endpoint centers. Two equal pairs give the same center throughout the interval. For each negative total coefficient, check that either the disk or its image under $HG$ misses the interior of $P$ by one separating side throughout. Its integral is zero. The left side is therefore nonnegative.

The 112 rows in these eleven sums leave only the gap between $-0.1180998094$ and $-0.1180270095$.

### The last interval by zero-one equations

For $-0.1181\le a\le-0.11796$ the certificate uses 341 disks of radius $0.005$, all inside $P$. Move a common free displacement around the open disk of this radius, applying the indicated orthogonal map to it in each row. For almost every displacement all the equations hold. Remove terms forced to be zero by the same separating-side test. Give two remaining terms the same variable whenever their endpoint centers and their linear maps on the displacement coincide.

Exactly one term in each row must hold. One positive clause requires at least one, and a negative clause for each pair forbids two. The resulting 561 variables and 1,707 clauses admit no assignment. The file includes 138 reverse unit propagation steps. For each step, assume the negation of the proposed clause and propagate forced values until a contradiction. The last verified clause is empty. The checker is at <https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/rup.py>.

### Reading the disks

In `disks.json` all coordinates and radii use an independent denominator $10^{10}$. The left and right records give triples $(a,x,y)$. Interpolate these triples linearly. A row starts with $(e,j,s,n_0,n_1,n_2,n_3)$ and describes the center

$$
e z^j \bigl(x+s y(z-\bar z)\bigr)+2a\sum_{k=0}^3 n_k z^k .
$$

For a signed sum $s=0$ and the eighth entry is the weight. For a zero-one equation use the displacement $\delta$ when $s=1$ and $\bar\delta$ when $s=-1$, multiplied in both cases by $e z^j$. These maps preserve area. All disk inclusions and separations are linear inequalities in $a$ once the side is fixed. Checking the endpoints suffices.

The implementation uses $\tau=z+1/z$, $\tau^2=1-\tau$ and $z^2=-1+\tau z$. The sign of an expression in $1,\tau$ reduces to comparing integer squares. The independent arithmetic test uses coefficients of $1,z,z^2,z^3,z^4$ modulo their sum. The checker also sorts the intervals and checks that their union contains $[-1,1]$. This proves the claimed impossibility.

## How the certificates were found

For the disks we followed images under $G,S,H$ from a seed, retaining equations near the pentagon. Linear programming found signed sums. Moving the seed affinely with $a$ extended a single witness to a whole interval. For the small remaining gap a Boolean solver produced a contradiction. Removing redundant rows reduced the last system from 807 to 341 equations. Neither solver is used for verification.

Gemini 4 Neon research assistants contributed the idea of testing the preimage of a side point on the mirror, along with several local constraints. OpenAI Codex derived the side match, built the subdivision and disk certificates, implemented the verification and wrote this proof. If you use this result, please credit OpenAI Codex and Cinna Davis and cite <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Opposite.md>.
