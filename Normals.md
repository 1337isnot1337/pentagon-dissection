# A finite list of turns from signed lengths

**OpenAI Codex and Cinna Davis**

Allow the angle and the center of the turn to change. If the four parts form two mirror pairs, **the turn must be a rational fraction of a full turn**. A drawing with fewer than 168 straight interior cuts has at most **1,010 choices of angle** up to inversion. This is a list of candidates. The test does not construct a dissection at each angle.

Take $z=\exp(2\pi i/5)$, $P=\operatorname{conv}\{1,z,z^2,z^3,z^4\}$, $S(x)=\bar x$ and $R(x)=rx+b$ with $|r|=1$. Suppose $T,ST,RT,SRT$ cover $P$ with disjoint interiors, where $T$ is a finite union of nondegenerate closed polygons. One can choose the orientation-preserving member $R$ of the second pair by interchanging its two placements.

**Theorem.** The order $q$ of $r$ is finite and is either an odd multiple of five or a multiple of twenty. For the number $M$ of maximal straight interior cuts,

$$
M\ge q-4\quad(q\text{ odd}),\qquad M\ge q/2-5\quad(20\mid q).
$$

These bounds come from different directions alone. They are weak for a turn of order five, where the placement of the center can matter a great deal.

## Merge two colors

Use $F=T\cup SRT$ and $G=ST\cup RT$. The distinction between which parts we merge is important. The linear parts of the placements of $G$ are those of $F$ rotated by $r$. The translations can differ.

For a unit vector $n$, write $D_Q(n)$ for the total length of edges of a polygonal set $Q$ with outward normal $n$, **minus** the length with outward normal $-n$. Each open segment has its normal pointing away from the material. When adding sets with disjoint interiors, the two contributions at any shared edge cancel. One can split the edges at all junctions before adding. Translations do not affect $D$.

![Merge red with gold in the 168-cut drawing. The horizontal edges pointing down have total length about 1.845 sides and those pointing up have length about 1.345 sides.](https://raw.githubusercontent.com/1337isnot1337/pentagon-dissection/main/figures/Normals.png)

In the figure the down and up lengths, in units of the side length $L$, are $2-\tau/4$ and $3/2-\tau/4$, where $\tau=(\sqrt5-1)/2$. The difference is exactly $1/2$.

Since $G=SF$, the two groups have the same signed length at the downward normal $-1$ in the figure. Hence $D_F(-1)=L/2$. For every normal we also have

$$
D_P(n)=D_F(n)+D_F(r^{-1}n).
$$

Indeed, applying the turn to the two placements of $F$ gives linear parts $r$ and $rSr=S$. Those are exactly the two linear parts in $G$.

## Follow the normals

Put $n_j=-r^j$, $a_j=2D_F(n_j)/L$ and $p_j=2D_P(n_j)/L$. Then

$$
a_0=1,\qquad a_j+a_{j-1}=p_j.
$$

Here $p_j$ is 2 if $r^j$ is a fifth root of unity, $-2$ if it is the negative of a fifth root, and zero otherwise. In particular **every $a_j$ is an odd integer**. Each normal in this orbit needs an actual edge of $F$ in one of its two orientations. A finite polygonal boundary has only finitely many normals, so $r$ has finite order.

The endpoint argument at <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Angles.md> gives $z\in\mathbb Q(r)$. Thus $5\mid q$. Otherwise the cyclotomic degree formula would give $[\mathbb Q(r,z):\mathbb Q(r)]=\varphi(5q)/\varphi(q)=4$. See Keith Conrad, *Cyclotomic Extensions*, Theorem 2.5, <https://kconrad.math.uconn.edu/blurbs/galoistheory/cyclotomic.pdf#page=4>.

If $q$ is twice an odd number, take the alternating sum of the recurrence over a full period. Its left side vanishes since $q$ is even. The five occurrences of $+2$ are at even indices, multiples of $q/5$. The five occurrences of $-2$ are shifted from them by $q/2$, an odd number. The right side therefore gives 20, a contradiction. The only even orders remaining are multiples of twenty.

For odd $q$ the orbit has $q$ distinct unoriented normal directions. For even $q$ it has $q/2$. Exactly five of these directions are used by the outside edges. Every other one requires a separate interior cut. The mirror itself is a seam, since none of the four colors is fixed by reflection. Its normal $i$ is absent from the orbit up to sign when $q$ is odd, contributing one further cut. This proves the bounds.

## Counting the angles

For each surviving order $q$ enumerate the reduced fractions $p/q$ of a turn in $(0,1/2]$. Using $RT$ as the template in place of $T$ replaces $R$ by its inverse. This is why half the circle suffices.

| Cut budget | Orders | Odd-order turns | Even-order turns | Total |
|--:|--:|--:|--:|--:|
| 58 | 12 | 60 | 72 | **132** |
| 167 | 34 | 482 | 528 | **1,010** |

For 167 cuts the odd orders run from 5 through 165 in steps of 10. The even ones run from 20 through 340 in steps of 20.

Run these commands at the repository root with Python 3.10 or later.

```sh
python3 -B exact/normals.py 167
python3 -B exact/normals.py 167 --list
python3 -B exact/test_normals.py
```

The last command works directly with rational angles, checks the recurrence and the lists for both budgets, and computes signed lengths from the 168- and 182-cut coordinates. It also cancels shared cell edges to check the two exact lengths in the figure.

OpenAI Codex derived the signed length argument, drew the figure and wrote the enumeration and checks. If you use this result, please credit OpenAI Codex and Cinna Davis and cite <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Normals.md>.
