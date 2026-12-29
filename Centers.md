# Where can the center of the 144° turn be?

**OpenAI Codex and Cinna Davis**

Keep two mirror pairs and a turn of 144°, but let its center move anywhere in the plane. Even with arbitrarily many polygons, the possible centers form a countable set. With at most **167 interior cuts**, the tests below leave **146,171 candidates** up to relabeling. These are candidates for further tests. The count says nothing about how many admit a dissection.

Write $z=\exp(2\pi i/5)$, $\varphi=(1+\sqrt5)/2$, $s=\sin(36^\circ)$, $h=\varphi/2$ and $L=2s$. The pentagon $P$ has vertices $z^j$, side length $L$ and apothem $h$. Its mirror is $S(w)=\bar w$. The four parts $T, ST, RT, SRT$ are finite unions of nondegenerate closed polygons with disjoint interiors and union $P$. They may have many components.

After relabeling, the rotation and its center must be

$$
R(w)=z^2(w-it),\qquad
C=(1+z^2)t/L,\qquad
t=\frac{L}{2a},\qquad
a=A+B\varphi\ge\varphi,\quad A,B\in2\mathbb Z.
$$

The 168-cut drawing has $a=2$. Its center uniquely minimizes the reflection-step lower bound below. This does not prove optimality for the number of cuts.

## Why the center lies on one ray

Put $\rho=z^2$ and write $R(w)=\rho(w-v)$. If $v=0$, choose a point in the pentagon whose orbit under all ten symmetries consists of ten distinct points off all boundaries. Each part contains the same number of these points, impossible since four does not divide ten.

Since $T$ and $RT$ both lie in $P$, we have

$$
T\subseteq P\cap(P+v),\qquad RT\subseteq P\cap(P-\rho v).
$$

Their mirrors obey the reflected inclusions. If $P+u$ contains vertex $z^j$, the direction of $u$ must lie within $54^\circ$ of $72^\circ j$. This is the cone cut out by the two incident sides. To cover $1$ and $z^2$, one of $v,-\rho v$ must make an unsigned angle at most $54^\circ$ with the positive real axis, and the other at least $90^\circ$. The two vectors differ by a clockwise turn of $36^\circ$. Both inequalities must be equalities.

Thus $\arg v$ is $90^\circ$ or $-54^\circ$. Replacing $T$ by $SRT$ and $R$ by $SR^{-1}S$ exchanges these cases, so take $v=it$ with $t>0$. The center is the $C$ above and $C-\bar C=it$. The two rotated parts have strictly positive real shifts in their containing translates. Only $T$ and $ST$ can meet the left side $\operatorname{Re} w=-h$. There $T$ can occupy at most the interval of heights $[-s+t,s]$, and $ST$ its reflection. Covering their midpoint forces $t\le s$, or $a\ge1$.

## Too few partners when $1\le a<\varphi$

Fold along the mirror. Away from boundaries, every point of the folded pentagon belongs to a unique pair. Its mate comes from moving a point of $T$ to $RT$ or back. Before folding, the full list of possible moves is $R, SR^{-1}S, SRS, R^{-1}$. Distinct points on the folded side must have distinct partners. It suffices to find a set with fewer possible partners than points.

![Six points with only five partners. Four intervals of excluded inverse scales run from one up to the golden ratio.](https://raw.githubusercontent.com/1337isnot1337/pentagon-dissection/main/figures/Partners.png)

Scale the whole picture by $a$. The pentagon is now $aP$ and the turn is $w\mapsto\rho(w-is)$. Use integer tuples $m=(m_0,m_1,m_2,m_3,0)$ to describe points depending on an initial point $x$. Put

$$
j=-2\sum_k m_k,\qquad
F_m(x)=z^j\left(x+is\sum_k m_k z^k\right).
$$

Adding the same integer to all five entries changes neither the map nor $j$ modulo five. Always subtract the last entry to restore the final zero. Distinct normalized tuples give distinct maps because the only rational relation among $1,z,\ldots,z^4$ is their sum. A map and a reflected map cannot agree on an open set.

The four possible partners of $F_m(x)$ come from the following four tuples, with indices taken modulo five. This follows by applying the four moves directly.

$$
m-e_{-j},\quad m-e_{-j-2},\quad m+e_{-j},\quad m+e_{-j+2}.
$$

To check inside and outside, prescribe two coordinates $d_0,d_1$ of $x$, where

$$
d_i=\frac{ah+\operatorname{Re}(z^{-i}x)}{s^2},\qquad
d_{i+1}=2\varphi a+(\varphi-1)d_i-d_{i-1}.
$$

Any $d_0,d_1$ determine a unique $x$ because their normals are independent. Rotational symmetry removes $z^j$ from the membership test. With $f=(0,\varphi,1,-1,-\varphi)$, the point $F_m(x)$ is strictly inside $aP$ precisely when

$$
d_i>\sum_k m_k f_{k-i}\quad\text{for all five }i.
$$

One strict reverse inequality puts it outside. We use the four tuple lists in <https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/partners.py>. Each row gives the triple $(a,d_0,d_1)$ for one strict test and up to two limits.

| Points | At most this many partners | Strict test | Limits |
|---:|---:|:--|:--|
| 6 | 5 | $(1,77/20,17/5)$ | $((1+\varphi)/2,2+2\varphi,1+2\varphi)$ |
| 8 | 7 | $(5/4,11/2,5)$ | $(3/2,1+3\varphi,1+3\varphi)$ |
| 22 | 21 | $(3/2,19/3,19/3)$ | none |
| 26 | 25 | $(25/16,13/2,13/2)$ | $(3/2,3+2\varphi,4\varphi)$ and $(\varphi,2+3\varphi,2+3\varphi)$ |

For every listed point all five inequalities hold strictly at the test and weakly at the limits. For each discarded partner one fixed reverse inequality holds strictly at the test and weakly at every limit. All expressions are linear in the triple. Interpolating from the test toward either limit therefore preserves all strict statements until the limit itself. The four rows cover $[1,\varphi)$, including $3/2$ by the third row.

At every covered scale we can perturb $x$ slightly while preserving the strict statements. Avoid all boundaries, the mirror and any coincidences of distinct points after folding. Each forbidden set lies in a finite union of lines or points. The remaining points would need more partners than are available, which proves the exclusion.

## Counting reflections at the endpoints

A flag consists of a point and an unoriented line direction. For a polygonal set $Q$, let $\nu_Q$ count entries minus exits around a small circle centered at the point, using just the two rays in that direction. A corner of an ordinary polygon has an odd value in each incident direction. See <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Angles.md> for the flag construction.

Let $H$ be the upper half of $P$ and let $D$ be the closure of the interior of $H\setminus(T\cup RT)$. Off the edges,

$$
1_H=1_T+1_{RT}+1_D-1_{SD}.
$$

Take an edge from $x$ to $Rx$ for each odd flag of $T$, and from $x$ to $Sx$ for each odd flag of $D$. Modulo two this identity says that the odd-degree vertices are exactly the eight endpoint flags of $H$. Delete loops and cancel pairs of identical reflection edges. Each vertex now has at most one reflection edge. Pairing incident edges at each vertex, leaving one unpaired at each odd vertex, gives four edge-disjoint trails between the eight flags, plus possible circuits.

The mirror direction and its rotated images $z^j$ form one family of directions. The pentagon sides have directions $iz^j$, a disjoint family. Both are preserved by the moves. Thus one trail joins the two mirror endpoints, and three pair the remaining six flags.

For either family, use $j$ modulo five for the direction index and normalize a flag at $p$ by

$$
w=z^{-j}(p-C)/(it).
$$

Traversing a turn edge either way leaves $w$ unchanged. A reflection sends $j$ to $-j$ and $w$ to $-\bar w-z^j$. Consequently a trail from $p$ to $q$ with $\sigma$ reflection edges, $e=\sigma\bmod 2$ and $\delta=(-1)^e$, has

$$
w_q-\delta\,\operatorname{conj}^e(w_p)=\sum_{j=0}^4 k_j z^j,\qquad
k_j\in\mathbb Z,\quad \sum_j k_j=-e,\quad\sum_j |k_j|\le\sigma.
$$

Indeed each reflection negates and conjugates the preceding sum, then adds one negative monomial.

### The mirror trail forces $a\in\mathbb Z[\varphi]$

Go from $-h$ to $1$ in direction $j=0$. Both normalized endpoints have real part $-1/2$. Adding $e$ to $k_0$ gives a coefficient vector of sum zero representing $(1+h)/(it)$. Since this number is purely imaginary, conjugation negates the vector. To see this, add the vector to its reversal under $j\mapsto-j$. The resulting relation on the five powers has coefficient sum zero, so every coefficient vanishes.

Hence for integers $U,V$,

$$
\frac{1+h}{it}=V(z^4-z)+U(z^3-z^2),\qquad
U+\varphi V=\frac{1+h}{tL}=\varphi^2 a.
$$

The last equality uses $L^2=3-\varphi$. Since $\varphi^{-1}=\varphi-1$, we have $a=A+B\varphi$ for integers $A,B$. In fact $U=A+B$ and $V=A+2B$. The correction at $k_0$ leaves the other four coefficients alone, so the mirror trail requires at least

$$
2|A+B|+2|A+2B|
$$

reflection edges.

### The other flags on the same lines force both coefficients to be even

The mirror trail alone misses a parity condition. Return to the graph **before** removing loops, duplicate edges or circuits. Use all flags on lines in the orbit of the real axis under $R,S$. For this argument $R$ can even be a turn through $72^\circ$, $144^\circ$, $216^\circ$ or $288^\circ$ about any center $C$. Set $\tau=|C-\bar C|$. In the normalized 144° case $\tau=t$.

Any word preserving the real axis acts on it by a translation in

$$
\Gamma=\tau L\,\mathbb Z[\varphi].
$$

Here are the details. In coordinates relative to $C$, $R$ multiplies by a power of $z$, and $S$ conjugates and adds $\bar C-C$. A word has linear part $w\mapsto z^j w$ or $w\mapsto z^j\bar w$ and constant term in $i\tau\mathbb Z[z]$. Preserving the real axis forces $z^j=1$, since $-1$ is not a fifth root of unity. Returning to the original coordinates adds either zero or $C-\bar C$ to the constant. So the shift along the axis is real and in $i\tau\mathbb Z[z]$.

Every purely imaginary element of $\mathbb Z[z]$ is an integer combination of $z^4-z$ and $z^3-z^2$. Indeed, adding the coefficient vector to its reversal yields a constant vector with value twice its entry at zero. Subtract that original entry from all five coefficients. This leaves the number unchanged and makes the vector antisymmetric. The two displayed differences are $-iL\varphi$ and $-iL$, proving the claim.

For each line $\ell$ in this orbit choose a word $h_\ell$ taking it back to the real axis. Choose the identity on the axis itself. Give a flag at $p$ on $\ell$ the real coordinate $h_\ell(p)$. The change of coordinate along an edge from $p$ to $gp$ is the translation of

$$
h_{g\ell}\,g\,h_\ell^{-1}
$$

on the axis. It lies in $\Gamma$ and depends only on the line and the move.

For each fixed source line, there are an **even** number of turn edges and an **even** number of reflection edges. The first number counts odd flags of $T$ there, the second odd flags of $D$. For either set, mark the open intervals on the line where the two banks have different membership. Odd flags occur precisely where this binary mark changes. The mark starts and ends at zero since the sets are bounded.

The sum of coordinate changes over all these directed edges therefore belongs to $2\Gamma$. Reversing any edge preserves this conclusion because it changes the sum by twice a member of $\Gamma$. Now orient the edges along a trail from $-h$ to $1$ and along circuits. These are the only two odd vertices on this orbit of lines. The sum telescopes to $1+h$. Thus

$$
1+h\in2\Gamma,\qquad
\tau>0,\qquad
\frac{L}{2\tau}\in2\mathbb Z[\varphi].
$$

The last implication uses $(1+h)/(\tau L)=\varphi^2 L/(2\tau)$ and the fact that $\varphi$ is a unit. In particular **both $A$ and $B$ must be even**. This rules out $a=\varphi$, including layouts with arbitrary seam directions.

### The three side trails

The six endpoint flags on the other three sides of $H$ are

$$
p=z^j(-h+i\epsilon s),\qquad
(j,\epsilon)=(-2,\pm1),\ (-1,\pm1),\ (0,1),\ (0,0).
$$

For a trail define $n=\epsilon_q-\delta\epsilon_p$. We first show that $n$ cannot vanish. Put $\gamma=C/(it)=(1+z^3)/(1-z)$, so $\bar\gamma=1-\gamma$. Substituting the two endpoints into the trail formula gives

$$
\sum_j k_jz^j=n a+\gamma(z^c-z^d)-e z^c,
\qquad c=-\delta j_p,\quad d=-j_q.
$$

If $n=0$, the right side is an integer Laurent polynomial in $z$ with coefficient sum $2(d-c)-e$, by the geometric sum formula. Two integer expressions for the same number in powers of $z$ have coefficient sums congruent modulo five. Thus $d=c$ modulo five. With even parity this would repeat the same endpoint. With odd parity both indices would have to be zero and the signs opposite, impossible for two distinct flags in the list.

Multiply each trail equation by $\operatorname{sign}(n)$ and add their real parts. Each endpoint enters with a weight $+1$ or $-1$. At every endpoint with $\epsilon\ne0$ the weight is exactly $\epsilon$, since the two nonzero terms in $n$ cannot cancel. Call the weight at $(0,0)$ $\xi$ and put $b=(1+\xi)/2\in\lbrace 0,1\rbrace$.

The real part of a normalized endpoint is $\epsilon a-\operatorname{Re}(\gamma z^{-j})$. The two corrections at each oblique side cancel. The other two contribute $-b$, since $\operatorname{Re}\gamma=1/2$. The combined coefficient sum is also $-b$. Indeed, on each trail the endpoint weights sum to $2e\operatorname{sign}(n)$, whereas the signed coefficient sum is $-e\operatorname{sign}(n)$.

Group the signed coefficients into $K_0,K_1,K_2$ at indices $0,\pm1,\pm2$, respectively. Then

$$
K_0+K_1+K_2=-b,\qquad
K_0+\tfrac{\varphi-1}{2}K_1-\tfrac{\varphi}{2}K_2=5a-b.
$$

Equating rational and irrational parts gives

$$
(K_0,K_1,K_2)=(4A+2B-b,\ 4B-2A,\ -2A-6B).
$$

The three trails together need at least the sum of their absolute values. With the mirror trail included, the total number of reflection edges is at least

$$
F(A,B)=2|A+B|+2|A+2B|+|4A+2B|+2|A-2B|+2|A+3B|-1.
$$

## What a cut budget allows

Take $M$ maximal straight interior cuts, counting a straight run once through every crossing. Only the ten directions on the trails need counting. Suppose there are $q_j$ cuts of the $j$th such direction, with total $q\le M$. A flag on one of these cuts can occur at either endpoint or at an intersection with a nonparallel cut. The five outside sides add ten endpoints and at most $2M$ contacts with cut endpoints. The mirror is itself a cut. This gives at most

$$
10+2M+2q+qM-\sum_j q_j^2\ \le\ 10+4M+\left\lfloor 9M^2/10\right\rfloor
$$

relevant flags, using $\sum q_j^2\ge q^2/10$. Reflection edges have disjoint pairs of endpoints and the trails share no edges. Therefore

$$
F(A,B)\le \left\lfloor(10+4M+9M^2/10)/2\right\rfloor.
$$

This proves finiteness already. The triangle inequality gives $F+1\ge12|B|$, and the term $|4A+2B|$ then bounds $A$ too. Even without using a cut budget, we can list every candidate with $F\le23$ by checking $|B|\le2$ and $|A|\le7$. Only $(0,1)$ and $(2,0)$ survive $a\ge\varphi$ at first, with bounds 17 and 23. The line parity test rules out $(0,1)$, leaving only the center used here.

### A second bound from area

Let $W$ be the sum of absolute horizontal projections of the boundary segments of $T$. Let $G$ be the group of ten pentagon symmetries. Sum the coverage equation at $z^j w$ for $j=0,\ldots,4$. Because $R^{-1}(x)=z^{-2}x+it$, for almost every $w$ in $P$ we get

$$
\sum_{g\in G}\big(1_T(gw)+1_T(gw+it)\big)=5.
$$

At least one pair differs. Integrate over $P$ and sweep the boundary of $T$ through a vertical distance $t$. Each segment sweeps area $t$ times its absolute horizontal projection. The sweep covers the symmetric difference, giving

$$
|P|\le 10\,|T\mathbin{\triangle}(T-it)|\le10tW.
$$

The four parts each give $W$ when projected along directions $1,1,\rho,\bar\rho$, respectively. The width of $P$ in each of these directions is $1+h$. On an interior straight cut, a subinterval occupying fraction $u$ of the cut projects to at most $u(1+h)$ in any of the four directions. It contributes to two parts. Summing over all subintervals costs at most $2(1+h)$ per cut, even when the neighboring colors change.

The outer side at real coordinate $-h$ contributes zero since only $T$ and $ST$ can meet it. Each other side contributes at most $L\sin(72^\circ)=\sqrt5/2$ by the possible projection directions. Consequently

$$
4W\le2(1+h)M+2\sqrt5.
$$

Using $|P|=5Lh/2$ and $t=L/(2a)$ now gives

$$
a\le5+(M-1)\sqrt5.
$$

## Reproducing the count

Run the following from the repository root with Python 3.10 or later. Only the standard library is needed.

```sh
python3 -B exact/partners.py
python3 -B exact/centers.py 167
python3 -B exact/test_centers.py
```

The first command checks all four partner lists and the interval cover. The second imposes the reflection bound, both inequalities on $a$ and the line parity test. For each $B$, the 32 sign choices in $F$ give linear bounds on $A$. The code evaluates the endpoints with integer square roots. Add `--rows` to print each nonempty interval as `B, minimum even A, maximum even A`, separated by spaces. The third command checks the four moves and the inequalities against direct coordinates and compares small counts with enumeration.

| Cut budget | Maximum reflection edges | Before line parity | After line parity |
|---:|---:|---:|---:|
| 52 | 1,325 | 16,250 | **4,065** |
| 167 | 12,889 | 584,732 | **146,171** |

Gemini 4 Neon research assistants suggested the vertex cone and the arithmetic restriction from the mirror endpoints. OpenAI Codex derived the four partner obstructions, the line parity condition, the combined reflection count and the area bound, wrote the checks and drew the figure. If you use these results, please credit OpenAI Codex and Cinna Davis and cite <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Centers.md>.
