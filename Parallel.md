# Two ways to reflect a fourth tile are impossible

**OpenAI Codex and Cinna Davis**

Consider any tiling of the regular pentagon by four congruent finite unions of nondegenerate closed polygons with disjoint interiors. Three placements are related by symmetries of the pentagon, and the fourth is outside that class. Write the tiles as

$$
T,\quad R_a T,\quad S_b T,\quad GT,\qquad
R_a x=z^a x,\quad S_b x=z^b\bar x,\quad z=\exp(2\pi i/5).
$$

**Theorem.** Neither $G$ nor $GR_a^{-1}$ can be a reflection in a line. The line can be anywhere in the plane. There is no bound on the number of cuts.

The proof starts from the three cases in <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Classes.md>. The vertices are $p_j=z^j$. Listed contacts include those at which a tile occupies only part of the angle.

| Case | $a$ | $b$ | $T$ | $R_aT$ | $S_bT$ | $GT$ |
|:--|--:|--:|:--|:--|:--|:--|
| I | 1 | 2 | 0 | 1 | 2 | 3, 4 |
| II | 2 | 1 | 0 | 2 | 1 | 3, 4 |
| III | 2 | 4 | 0, 1 | 2, 3 | 4, 3 | 1 |

## Count the vertices of a symmetric pair

Suppose a reflection $F$ takes $A$ to $GT$, where $A=T$ or $A=R_a T$, with $F=G$ or $F=GR_a^{-1}$ respectively. The other two tiles are exchanged by a pentagon mirror $J$, respectively $S_{a+b}$ or $S_b$. The union $U=A\cup GT$ is invariant under $F$. It is also invariant under $J$, since it is the closure in the pentagon of the complement of the other two tiles.

The mirrors are distinct, since $GT$ is outside the triple. They cannot be parallel, since their product would translate the bounded set $U$ onto itself. Let $c$ be their intersection. It is different from the pentagon center. Indeed, $A$ contains a pentagon vertex, and a reflection through the center taking that vertex into the pentagon must send it to a vertex. Such a reflection preserves the pentagon.

The rotation $H=FJ$ permutes the vertices of the polygon $\operatorname{conv} U$ and hence has finite order $k\ge 2$. A pentagon vertex in $U$ is a vertex of this hull with exterior turn at least 72°. That is also true of every image under $H$. **All these orbits together have at most five points**, since the exterior turns add to 360°.

In I, II and in III with $A=R_aT$, the union $U$ contains exactly three pentagon vertices. The reflection $J$ fixes one and exchanges two. The fixed one and the two exchanged ones are at different distances from $c$, since a circle about $c\ne 0$ meets the unit circle at most twice. Thus there are at least two orbits, so $k=2$. Also the exchanged vertices must be in the same orbit, since three orbits would need six points. Then $H$ exchanges them and $F=HJ$ fixes both of them. A fixed point of $F$ in $U$ belongs to both $A$ and $GT$. Their contact lists are disjoint in all three cases.

## A single side remains

In III with $A=T$, the union contains just $p_0,p_1$. The mirror $J=S_1$ exchanges them. The union fills the whole 108° sector near each, since the other two closed tiles miss both vertices.

If $k\ge3$, the two vertices belong to a single regular $k$-gon orbit. They are consecutive in it, since their line supports the pentagon. For $k=5$ the orbit would be the pentagon itself, contrary to $c\ne0$. For $k=3$ or $4$ any generator takes one of these adjacent vertices to the other. Therefore $F=HJ$ fixes one of them. A reflection fixing a vertex and preserving its full local sector must be its angle bisector, a pentagon mirror. This again contradicts the assumption on $GT$.

Thus $k=2$. The axis of $F$ is perpendicular to the axis of $J$ and parallel to the side $p_0p_1$.

Rotate the coordinates by $z^{-3}$, so that $J$ is complex conjugation. Keeping the letter $T$ for the rotated reference tile, the four maps become

$$
x,\qquad z^2x,\qquad z^3\bar x,\qquad F(x)=-A-\bar x
$$

where $A$ now denotes a real parameter. The first tile contains $z^2=-h+iw$, with $h=(1+\tau)/2$, $\tau=z+z^{-1}=(\sqrt5-1)/2$ and $w=\sin(\pi/5)$. At this height the pentagon runs from $-h$ to $1-(1-\tau/2)\tau$ in real part, by interpolation on the side from $1$ to $z$. The point $F(z^2)$ has real part $h-A$, giving

$$
2\tau-1\ \le A\le\ 1+\tau.
$$

## An exact coverage test for every offset

The rest is a finite calculation. It uses only integer arithmetic and takes a fraction of a second. Run `python3 -B exact/parallel.py` from the repository root. The source is at <https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/parallel.py>.

Write $t$ for the indicator of $T$. At a generic point $x$ inside the pentagon,

$$
t(x)+t(z^3x)+t(z^3\bar x)+t(Fx)=1.
$$

A term $t(y)$ is zero if either $y$ or $Fy$ is outside the pentagon. Other terms are Boolean variables. We use the same variable for identical functions of the starting point and $A$. Any extra coincidences at special offsets can only impose more constraints.

Each row of the table gives a closed interval for $1000A$, a starting point $p$ near the real number in the next column, and a list of words specifying where to impose the equation. Read a word left to right starting at $p$. A digit $2j$ acts by $z^j x$ and a digit $2j+1$ by $z^j\bar x$. Insert $F$ **between** consecutive digits. For example `42` gives $zF(z^2p)$.

| $1000A$ | Near | Words | Surviving terms, in the same order |
|:--|--:|:--|:--|
| 230–273 | 0.60 | `2220 22245 2227 225 235 28 29` | `abc d bead fgch i jkli ljg` |
| 273–359 | 0.90 | `3 40 4420 44245 4427 445 47` | `a bcda efg h fieh jkgl dbk` |
| 359–403 | 0.75 | `0 45 450 4545 457 55 550 5545 557 6 7` | `ab cdef fgc h gifh jklm mnj o npmo ak bd` |
| 403–577 | 0.90 | `0 45 454 55 554 6 7` | `ab cdef f ghij j ah bd` |
| 577–751 | 0.99 | `2 3 40 445 4454 47 50 545 57` | `a b cdeb fgh hi ecg jkla mni ljn` |
| 751–925 | 0.96 | `0 42 424 45 52 524 55 6 7` | `ab cd d ec fg g hf ah be` |
| 925–1272 | 0.90 | `422 4235 428` | `a b ab` |
| 1272–1620 | 0.43 | `0` | empty |

Within a row each group of letters must sum to one. For example, the penultimate row requires $a=1$, $b=1$ and $a+b=1$. All eight rows give contradictions by the same two rules. A one forces every other term of its group to zero. A group with all but one term zero forces the remaining term to one.

Here is why the table covers whole intervals. The pentagon interior is given by the five inequalities

$$
1+\tau+2\operatorname{Re}(z^j x)>0,\qquad 0\le j<5.
$$

For each word the expressions on the left are affine in $A$. At the real starting value the program checks strict inequalities at both endpoints. It retains a variable whenever it cannot prove its exclusion by a strict negative value of the same inequality at both endpoints. All the strict tests persist for points close enough to the real starting value. For each fixed $A$, every word acts isometrically on $p$, so one may avoid the finitely many preimages of tile boundaries simultaneously. The 54 equations therefore apply even if the real starting value itself is on a seam. The eight closed intervals cover the whole required range, finishing the proof.

If you use this result, please credit OpenAI Codex and Cinna Davis and cite <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Parallel.md>.
