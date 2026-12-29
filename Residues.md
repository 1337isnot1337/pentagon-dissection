# At least 56 straight cuts

**OpenAI Codex and Cinna Davis**

Let $z=\exp(2\pi i/5)$, let $P$ be the regular pentagon with vertices $z^j$, and fix

$$
S(x)=\bar x,\qquad R(x)=z^2x+(1-z^4)/4.
$$

**Theorem.** Suppose $T$ is a finite union of nondegenerate closed polygons and $T, ST, RT, SRT$ cover $P$ with disjoint interiors. Their seams require **at least 56 maximal straight interior cuts**. Each straight run counts once through a junction or crossing. A gap ends the run. The five outside sides are free.

No cut directions, supporting lines, vertices or component counts are prescribed. The motions matter. For these motions we have a 168-cut example. The tests at <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Gaps.md> strengthen the bound to 58.

The proof separates three cases.

| Case | Lower bound | Reason |
|:--|--:|:--|
| A direction outside multiples of 18° occurs | $40+16=56$ | Earlier ray and direction bounds |
| All directions are multiples of 18° and a cut uses an axis line with nonzero label | $30+23+4=57$ | A turn and a mirror force at least four such lines |
| All directions are multiples of 18° and no cut uses an axis line with nonzero label | $30+26=56$ | Larger sectors can be tested with one color each |

In the table an axis line is a line parallel to one of the five symmetry axes. A side line is parallel to one of the five sides. We label only lines meeting a particular set of test points. Other lines are allowed in either of the last two cases.

## Two labels modulo five

For a point with $4p\in\mathbb Z[z]$, replace $z$ by $1+\eta$ in $4p$, working modulo five with $\eta^2=0$. Write the result $u+v\eta$. The substitution is well defined since $1+X+X^2+X^3+X^4$ vanishes at $1+\eta$ in this ring. Conjugation sends $\eta$ to $-\eta$, and a turn $R$ sends

$$
(u,v)\longmapsto(u,v+2u+1).
$$

Thus our set of points is closed under both motions and their inverses. Use these two line labels, in each case taking any such point $p$ on the line.

* For a side line in direction $iz^j$, use $u$. Two choices of point differ by a purely imaginary number after multiplication by $z^{-j}$. A purely imaginary number in $\mathbb Z[z]$ has zero constant coefficient after substitution. So $u$ is independent of the point. Both moves preserve it.
* For an axis line in direction $z^j$, use $\lambda=v-ju+2j$ modulo five. After multiplication by $z^{-j}$, the difference of two points is real. A real number in $\mathbb Z[z]$ has zero coefficient of $\eta$. This proves independence of the point. A turn increases $j$ by two and preserves $\lambda$, while a mirror negates $\lambda$.

In both checks one applies the argument to four times the difference. The index $j$ modulo five is unique even for an unoriented direction. The mirror line has label zero. All five exterior side lines have $u=4$.

The checker represents $4p$ as $(a+b t)+(c+d t)z$, with $t=z+z^{-1}$. Substitution gives $t=2$, $u=a+2b+c+2d$ and $v=c+2d$ modulo five.

## What each test counts

A ray starts at $p$ and points in direction $k\cdot18^\circ$. Test a point on each bank, at distance of order $\varepsilon$ along the ray and $\varepsilon^2$ across it. For a sufficiently small positive $\varepsilon$, the two colors differ exactly when there is a short interval of seam in that direction, provided both banks lie inside the pentagon. We charge only these two-sided tests.

Along each line, sort rays by position, taking a backward ray before a forward ray at the same base point. Mark 1 for a seam and 0 otherwise. Each run of ones costs at least one straight cut. The full construction of the test points, the exact sorting rule and the Boolean clauses are at <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Rays.md>.

If any direction is outside the multiples of 18°, that proof gives 40 cuts on the original directions and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Directions.md> gives at least 16 more. Hence assume every cut has one of the ten directions. The two banks facing each other across any open sector of 18° now have the same color, as proved in <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Sectors.md>.

### First group of lines

Count axis lines with $\lambda=0$ and side lines with $u=2$. Start with the 669 rays from the mirror test at depth nine. At each of the 90 points listed at <https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/Proofs/junctions.json> add all rays belonging to this group. Include their mirrors and discard duplicates and tests with neither bank inside. The resulting 1,774 rays give two-sided tests on 209 lines.

At every sample $x$ in the pentagon, exactly one of

$$
f(x),\quad f(Sx),\quad f(R^{-1}x),\quad f(R^{-1}Sx)
$$

is true, where $f$ is membership in $T$. Membership at $y$ is false if either $y$ or $Ry$ is outside. Use the same variable for both banks facing a common sector. The first proof file rules out a count below **29 runs**.

### One more cut

Use the same variables. For each test ray $v$ consider the two source rays $r=v$ and $r=R^{-1}v$. We do the same at $Sv$, so all four sources are included. If $f$ differs across $r$, then $T$ changes there and $RT$ changes across $Rr$. At either location with two inside banks, there must be a cut. Both lines still belong to the first group. This gives 386 extra two-sided rays to inspect, for 232 distinct tested lines in total.

Suppose there are only 29 runs even after adding those tests. Inserting samples in a binary sequence cannot decrease the number of runs of ones. A new 1 with neither immediate original neighbor marked 1 would force an extra run. At the end of a sequence there is only one neighbor. On a previously untested line there are none.

Consequently, for each extra location, a difference of the two source bits implies that some adjacent original test on that line has a cut. With no such neighbors the two source bits must agree. The second proof file rules out these implications together with an original count at most 29. Thus the first group needs **at least 30 cuts**.

![In the 168-cut drawing the original tests detect one run on a particular line. A second run lies between two negative tests.](https://raw.githubusercontent.com/1337isnot1337/pentagon-dissection/main/figures/Runs.png)

The picture shows one of the extra rays in a real example. The marks in each row are spaced by test order. The new red mark reveals a short cut that the original 22 tests on this line missed. The extended list also includes a negative test near the end of this line that the picture omits.

## Splitting the remaining cases

Suppose some seam uses an axis line with nonzero $\lambda$. Such a line cannot contain an exterior side. Pull a short subinterval back by the placement of one adjacent color. This gives a jump of $f$ on a line in the same class up to sign. Let $U=T\cup RT$. The identity

$$
2f=(1-R+R^2-R^3+R^4)1_U
$$

holds away from edges, with $R$ acting on functions by inverse substitution. Hence $1_U$ must jump somewhere on at least one line of this rotation orbit. The sum of its five rotated copies is twice the sum of the five rotated copies of $f$. The jumps modulo two therefore cancel, so there must be a jump on a second line in the orbit. The five directions are distinct.

Both lines have the same nonzero $\lambda$. Reflect them. Reflection exchanges $U$ with its complement in $P$ up to boundaries, so both new lines carry seams too. Their label $-\lambda$ differs from $\lambda$ modulo five. This gives at least four distinct cuts outside the first group. The 23 cuts from the earlier side test are all on side lines with $u=4$, since its starting points are pentagon vertices. These three counts give $30+4+23=57$.

### The side test with a larger sector

We may now assume that no axis line of nonzero label carries a cut. Start with rays along the five sides from both ends, expanding under turns and mirrors to depth seven. At the same 90 points add all side-direction rays with $u=4$, together with their mirrors. This gives 2,544 rays with two-sided tests on 193 lines. They are disjoint from the first group by their labels.

Between two consecutive side-direction rays there is just one axis-direction ray. Whenever its label is nonzero, the whole open sector of 36° between the two side rays has one color or lies outside. The intervening ray cannot contain a cut, and the outer boundary itself has only side directions. In particular the two facing banks have identical membership in $T$. We impose that equality also on the source rays in the four membership tests. Every base point used for this step satisfies $4p\in\mathbb Z[z]$.

For clarity, number rays from 0 to 19 counterclockwise. Side rays have odd $k$. The bank just before $k$ gets key $k-1$. The bank just after $k$ gets key $k$ unless the axis line at $k+1$ has nonzero label, in which case it gets $k+1$ modulo 20. In that case it shares a key with the bank just before $k+2$. Keys also include the base point.

The third proof file rules out a count below **26 runs**. With the 30 in the first group, this gives 56 in the last case.

## Verification

Use Python 3.10 or later from the repository root. The checker uses only the standard library. The first two commands check the earlier results needed in the case split. The third reconstructs the three Boolean formulas and replays their positive-hint LRAT proofs in order.

```sh
python3 -B exact/rays.py
python3 -B exact/directions.py
python3 -B exact/residues.py
python3 -B exact/test_residues.py
```

| Test | Required result | Checked proof steps |
|:--|:--|--:|
| Center | At least 29 runs | 5,627 |
| Extended | Impossible to stay at 29 | 13,025 |
| Sides | At least 26 runs when the intervening nonzero labels are absent | 10,823 |

Use `python3 -B exact/residues.py --cnf center` to export the first formula in DIMACS. The other case names are `extended` and `sides`. The last command above checks label behavior and compares the ray tests with two known tilings. It counts 47, 48 and 117 runs respectively in the 168-cut drawing and 77, 77 and 94 in the 182-cut drawing. The extended count includes the center count. Only the extended and side counts may be added.

OpenAI Codex derived the line labels and the extra-ray argument, built the certificates with Glucose through PySAT, wrote the checker and drew the example. If you use this proof, please credit OpenAI Codex and Cinna Davis and cite <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Residues.md>.
