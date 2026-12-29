# Two perpendicular mirrors cannot pair the tiles

**OpenAI Codex and Cinna Davis**

**Four congruent polygonal sets tiling a regular pentagon cannot be paired by two indirect motions with perpendicular reflection directions.** The sets may be disconnected. The result allows any number of straight cuts and arbitrary orientations.

The proof uses an integer subdivision of four real parameters. The verifier checks **54,239 leaves** in a tree of 108,477 boxes, with maximum depth 43. Every box either fails a necessary condition or forces three of the four placements to be related by pentagon symmetries, already impossible.

For two direct phases $a_1,a_2$ and two indirect phases $b_1,b_2$, this excludes

$$
\frac{b_1}{b_2}=-\frac{a_1}{a_2}\qquad\text{or}\qquad
\frac{b_1}{b_2}=-\frac{a_2}{a_1}.
$$

Indeed the linear map taking the direct copy $i$ to the indirect copy $j$ is $x\mapsto a_i b_j\bar x$. In either equality one pairing has opposite phases for these two maps, giving perpendicular reflection directions.

## Replay

The C++17 verifier is at <https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/cross.cpp> and the compressed tree at <https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/Proofs/cross.gz>. From a checkout run

```sh
set -eu
root=$(git rev-parse --show-toplevel)
mkdir -p "$root/build"
c++ -O3 -std=c++17 -ftrapv -D_GLIBCXX_ASSERTIONS "$root/exact/cross.cpp" -o "$root/build/cross"
gzip -dc "$root/exact/Proofs/cross.gz" | "$root/build/cross" --check
```

The uncompressed tree has SHA-256 `ee416d99bb68c1c51738e157dfde0b5c09b7a3f7e8e3006b06c360dd630b5ab1`. To regenerate the tree, run the same executable with `--emit`. Only generation uses the heuristic order of tests.

## The four motions

Suppose a regular pentagon is tiled by four congruent finite unions of nondegenerate closed polygons, in two pairs related by indirect isometries with perpendicular reflection directions. By <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Crossed.md> we may take both pairings to be reflections and one to be a pentagon mirror. Take the pentagon $P$ with vertices the fifth roots of unity and write

$$
z=e^{2\pi i/5}=u+iv,\quad z^2=-h+iw,\qquad Sx=\bar x,\quad Jx=2a-\bar x
$$

with $a$ real. Choose a direct motion $F$ between the two pairs, interchanging the second pair if needed. The tiles are

$$
T,\quad ST,\quad FT,\quad GT,\qquad
W(x)=rx+c,\quad F(x)=a+W(x),\quad G(x)=JF(x)=a-\overline{W(x)}.
$$

Here $|r|=1$. The test adapts the integer subdivision for a second pair related by a half-turn in <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Opposite.md>. We detail the differences, including the changes in the equations at four related points.

## Normalize the turn and the corners

Let $U=FT\cup GT$. This union is invariant under $J$ by construction and under $S$ since its complement inside $P$ is the first pair, up to boundaries. For closed unions of polygons, equality almost everywhere implies equality everywhere. Thus $U$ is also invariant under $SJ$, the half-turn about $a$. A displacement $d$ **fits** if $a\pm d\in P$. For each $p\in T$, $W(p)$ must fit. This implies $|a|\le1$ and $|c|\le2$.

We can replace $F$ by $SJF$ and $G$ by $SF$. This changes the second pair to its reflection under $S$ and still tiles the same union. Thus $\operatorname{Re}r\ge0$ may be assumed.

The point $z$ belongs to $T$ or $ST$. Indeed its image $Jz$ at the maximum height of $P$ misses $P$ unless $a=u$. At $a=u$, $J$ fixes $z$ but does not bisect the corner there. It sends points arbitrarily near $z$ inside the corner to points outside $P$. In either case points of $P$ outside $U$ approach $z$. Reflect all coordinates by $S$ if needed so $z\in T$. This preserves $\operatorname{Re}r$.

By <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Diameter.md>, each tile contains at most two vertices, which must be adjacent.

* If $a<0$, then $J1$ misses $P$. Since $S$ fixes 1, both $T$ and $ST$ contain 1. They have exhausted their vertex counts, so $z^2\in U$. In particular $W(1)$ and $z^2-a$ fit.
* If $a\ge0$, then $Jz^2$ has coordinates $(2a+h,w)$ and lies outside $P$ since $h(2a+h)+w^2>h$. Its conjugate is also outside. The first pair covers both $z^2$ and $\bar z^2$. Of these, only $z^2$ is adjacent to $z$, so $z^2\in T$ and $1\in U$. Thus $W(z^2)$ and $1-a$ fit.

## When two sides have to match

Assume $a<0$, $\operatorname{Re}r>0$, and $x=F(t)$ for a real $t$ lies on the open vertical side of $P$. Suppose

$$
\operatorname{Im} G(1)<\operatorname{Im} x<\operatorname{Im} G(z)
$$

and neither $W(x)$ nor $W(\bar x)$ fits. The heights at the two ends of this inequality are $\operatorname{Im}W(1)$ and $\operatorname{Im}W(z)$.

Then $x\in G(P)$. Otherwise an open half-disk just inside $P$ at $x$ misses $G(P)$ and both first-pair tiles. Its preimage by $F$ lies in $T$. This half-disk contains a real point $t+\epsilon$ for sufficiently small $\epsilon>0$, since $\operatorname{Re}r>0$. Its reflection overlaps it in positive area, impossible.

The directed side $G(1)\to G(z)$ goes up, with $G(P)$ to its right because $G$ is indirect. At the height of $x$, the point of this side is therefore at least as far left as $x$. Both endpoints lie in $P$ since $1,z\in T$. A strict convex combination of them can attain the minimum horizontal coordinate only if both endpoints are on the vertical side of $P$. Its length now forces $G(1)=z^3$ and $G(z)=z^2$. Hence $G(p)=z^3\bar p$ is a symmetry of the pentagon. The three tiles $T,ST,GT$ contradict <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Triple.md>.

## The other leaves

For indicators $f=1_T$ and $b=1_U(a+d)$, write $V(d)=\bar r(d-c)$ and put $p=a+d$, $q=a-d$. The equations, holding almost everywhere, are

$$
\begin{aligned}
f(p)+f(\bar p)&=1_P(p)-b,\\
f(q)+f(\bar q)&=1_P(q)-b,\\
f(V(d))+f(V(-\bar d))&=b,\\
f(V(\bar d))+f(V(-d))&=b.
\end{aligned}
$$

The last two rows count the preimages of $a+d$ and $a+\bar d$ under $F,G$. The two reflected arguments in each row are essential. If $d$ cannot fit, force $b=0$. Allow $f(y)=1$ only when $y$ can be in $P$ and $W(y)$ can fit.

Use the bounded recursion of Section 3 of <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Opposite.md> with these equations. In the first two rows each term at $y$ recurs as the first term of row three at $W(y)$. In the last two it recurs as the first term of row one at $y-a$. In the new equation group leave the incoming term free and return the set of allowed values. At depth zero use only the containment checks. Allowing unknown memberships either value and dropping links at finite depth can only enlarge the resulting sets.

All tests take limits of ordinary points where every equation in the finite recursion holds. Such points have full measure. The indicator arguments are isometries of the initial variable. Passing to a subsequence fixes the finitely many indicator values. Strict exclusions at the limit remain valid along the subsequence.

* At an ordinary sample in $P$, approach through the interior of $P$. Require a solution with $1_P(p)=1$.
* At $z$ and the second required vertex of $T$, approach through the interior of $T$. In each relevant root test the indicator there must admit one.
* For real $t$, every disk centered at $t$ contains positive area outside $T$. Otherwise $T$ would overlap $ST$. Thus the incoming term at $t$ must admit zero.
* Likewise the incoming term at $V(it)$ must admit zero for each real $t$. Its image $F(V(it))=a+it$ lies on the fixed line of $J$, and an entire disk in $T$ there in the source frame would make $FT,GT$ overlap.

## Checking the tree

Write $r=(1+is)^2/(1+s^2)$ and take

$$
(s,a,\operatorname{Re}c,\operatorname{Im}c)\in[-1,1]^2\times[-2,2]^2.
$$

The disk enclosures and strict membership tests are those of Section 4 of <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Opposite.md>. All quantities use integer units of $2^{-19}$. Complex conjugation and negation preserve disk radii. Any test requiring a sign of $a$ uses a whole box only when all its points have the required sign.

Read the tree in preorder. A zero bisects a longest interval, using the first in coordinate order to break ties. Check both closed children. A positive tag requires an exclusion valid on the entire box. A depth or size limit ending the search is a failure. The checker also rejects an incomplete tree or extra non-whitespace after the last node.

| Leaf test | Tag or final three digits | Leaves |
|:--|--:|--:|
| Forced side match | 1 | 2,080 |
| Failure of a necessary fit | 2 | 24,125 |
| Required one at $z$ | 000 | 734 |
| Required one at the other vertex of $T$ | 300 | 310 |
| Sample in $P$ | 001–123 | 10,856 |
| Required zero on the real axis | 201–228 | 10,161 |
| Required zero over the other mirror | 401–433 | 5,973 |

For the last five rows the leading digit is one plus the recursion depth. The terminal log combines the second vertex and the two zero tests under `axis`, giving 16,444. For the fit test use the required vertices above. Also, for $p=1,z^2,-h$ at least one of $p-a,W(p),W(\bar p)$ must fit. The ordinary samples are these three points and convex combinations on eight segments listed in the verifier. The proof needs no assumption about the density of samples. The exhaustive covering is in parameter space.

These tests exclude the whole box, which proves the result.

OpenAI Codex adapted the integer verification for the placement problem proposed by Cinna Davis. If you use the result, please credit OpenAI Codex and Cinna Davis and cite <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Perpendicular.md>.
