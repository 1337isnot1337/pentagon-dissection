# At least 65 cuts with the four specified motions

**OpenAI Codex and Cinna Davis**

A straight cut that starts at a marked point cannot also pass through an earlier point. Keeping this distinction gives a lower bound of **65 interior cuts and 20 direct template strokes**, even when the seams may run in any direction.

Let $z=\exp(2\pi i/5)$ and let $P$ be the regular pentagon with vertices $z^j$. Use

$$
S(x)=\bar x,\qquad R(x)=z^2x+(1-z^4)/4.
$$

Suppose that $T, ST, RT, SRT$ have disjoint interiors and union $P$, where $T$ is a finite union of nondegenerate closed polygons. Count maximal straight seams inside the pentagon. Continue through a crossing but stop at a gap. A direct template is a set of straight strokes whose four images together draw the interior seams exactly. Strokes may overlap. The pentagon outline is excluded.

## What is left after the first counts?

Directions parallel to $z^j$ or $iz^j$ are called axis and side directions respectively. Together these are the multiples of 18°. The side labels are those of <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Residues.md>. For $4p\in\mathbb Z[z]$, evaluate $4p$ at $z=1$ modulo five. The result is constant on eligible points of a given side line and unchanged under the four motions. Lines without an eligible point have no label.

Use four disjoint counts. A stroke contributes only to the class of its own direction and label.

| Cuts counted | Symbol | Minimum cuts | Minimum strokes |
|:--|:--:|--:|--:|
| Axis directions | $E$ | 17 | 6 |
| Side lines of label 4 | $B$ | 23 | 7 |
| Side lines of label 2, if present | $Y$ | 6 | 2 |
| Other directions, per family present | $X$ in total | 16 | 4 |

The first two rows follow from <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Rays.md>. For the third, see <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Returns.md>. For the last, group directions into orbits under the turn and reflection. Each such family outside the ten directions costs at least sixteen distinct lines by <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Directions.md>. The four images of a stroke can each lie on only one maximal cut.

Every point in the interior of the mirror chord lies on a seam, since reflection changes the color. All other axis cuts are paired by reflection. Thus $E$ is odd. If $n$ strokes supply the axis cuts, then $E\le 4n-3$. Indeed at least two strokes contribute to the mirror, each losing one of its four images to duplication, and $4n-2$ is even. The endpoint argument for the two strokes is at <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Returns.md>.

For $X=0$, the bounds are already 65 and 20 by <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Grow.md>. For $X\ge32$ the table gives at least 72 cuts and 21 strokes. This leaves just **one family** of other directions.

## Detecting the ends of a cut

Index the twenty rays at a point by $k=0,\ldots,19$, with angle $18k$ degrees. The open sector after ray $k$ ends at ray $k+1$, with indices modulo 20. Modulo 180° the turn acts by subtracting 36°. By turning and reflecting a new direction, choose its representative $\theta$ strictly between 0° and 18°. The possible rays then have angles $36j\pm\theta$ degrees. There is exactly one possible ray in each open sector.

At each marked point compare the colors on the two banks facing each other across a sector, just inside the sector and close to the point. They differ **if and only if** a cut leaves the point into the sector. Indeed the finitely many edges missing the point stay a positive distance away. Of the incident rays at most one can lie in the open sector, and a seam there changes the color.

Fix $k$ in $0,2,4,6,8$. At a marked point $x$ use two bits, $a(x)$ for such a change in sector $k$ and $b(x)$ for a change in the opposite sector $k+10$. The first looks forward and the second looks back. Charge one cut at $x$ in either of the following cases.

* $a(x)=1$ and $b(x)=0$. The cut starts at $x$.
* $b(x)=1$ and there is no other marked point $q$ with $a(q)=1$ and $x-q$ strictly in sector $k$.

Two charges cannot belong to the same maximal cut. Of two points on that cut, the earlier one has a forward ray along the cut and the later one has a backward ray. This rules out both tests at the later point. A forward ray from an unrelated point might prevent a charge, which is harmless for a lower bound.

Reflection takes these five pairs of sectors to the other five. All the charged cuts therefore have distinct uncharged mirrors. The sum of charges is at most $X/2$.

## Finite tests

Begin with the 53 points of <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Gaps.md>. From the ray of index zero at each point, allow one turn or inverse turn and free reflections, retaining rays with at least one bank in the pentagon. At the 73 resulting points use all twenty rays. They are interior points, and all their side lines have label 2. Include the 669 original axis rays from the depth-nine test in `rays.py`. This gives 2,129 rays.

On each bank of a tested ray the four possible tile memberships sum to one when the bank lies inside the pentagon. The variables for membership in $T$ are shared at matching inverse images. Two banks have different colors precisely when some color occurs on just one of them. This comparison along each ray tests for a seam. The same comparison across each open sector gives the bits used above. When $Y=0$, identify memberships across every side ray in the new sample.

On each line sort the seam bits in order, backward before forward at the same position. A zero between two ones separates cuts, so the number of runs of ones is a lower bound. Count the full mirror once separately. The tests place upper limits on these runs and on the sector charges. The following four combinations are impossible.

| Test | $E$ at most | $X$ at most | $Y$ at most | Clauses | Proof steps |
|:--|--:|--:|--:|--:|--:|
| `two` | 21 | 18 | 8 | 61,141 | 41,137 |
| `axis21` | 21 | 24 | 0 | 50,680 | 42,122 |
| `axis23` | 23 | 18 | 0 | 50,217 | 42,782 |
| `axis25` | 25 | 16 | 0 | 50,532 | 68,281 |

**Cuts.** If 64 suffice, then $E+X+Y\le41$. With $Y>0$ we get $E\le19$, $X\le18$, $Y\le8$, excluded by `two`. With $Y=0$ we have $E\le25$. For $E\le21$ use $X\le24$. For $E=23$ or $25$ use $X\le18$ or $16$, respectively. These are the three remaining tests.

**Strokes.** We first rule out 18 strokes using only the four tests above. If 18 suffice, then $Y=0$ since $6+7+4+2=19$. There are six or seven axis strokes. Six give $E\le21$ and leave at most five strokes for the new directions, so $X\le20$. Seven give $E\le25$ and $X\le16$. The tests `axis21` and `axis25` exclude both possibilities.

## Why 19 strokes also fail

Suppose 19 strokes suffice and there is one family of new directions. Seven strokes are reserved for $B$. If $Y>0$ the remaining minima use the entire budget, with six strokes for $E$, two for $Y$ and four for $X$. Then $E\le21$, $Y\le8$ and $X\le16$, excluded by `two`.

So $Y=0$. With six axis strokes, $E\le21$ and $X\le24$, excluded by `axis21`. With seven or eight axis strokes we use two more tests.

| Test | Axis strokes at most | Strokes at new angles at most | $E$ at most | $X$ at most | Clauses | Proof steps |
|:--|--:|--:|--:|--:|--:|--:|
| `seven` | 7 | 5 | 25 | 20 | 58,121 | 106,369 |
| `eight` | 8 | 4 | 29 | 16 | 68,007 | 101,932 |

Both tests use the original 53 points before extending to 73, together with the same 669 axis rays. Use the same seam charges as before, and also count strokes on the axis lines in the template by the preimage test of <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Rays.md>. The tests differ in how they use the new directions.

### Seven axis strokes

All five pairs of sectors being counted must agree on the angle $\theta$. Suppose a backward ray at $x$ shares a cut with a forward ray at $q$. In sector $k$ the vector $x-q$ has angle $18k+\theta$ degrees. Rotating it by $z^{-3k/2}$ gives a line of angle $\theta$ modulo 180°, since $k$ is even.

Write the rotated vector as $A+Bz$ with $A,B$ real in $\mathbb Q(\sqrt5)$. The ratio $B/A$ identifies the line direction exactly, since $1,z$ form a real basis and the open sector excludes $A=0$. The checker assigns a bit to each of the 18 ratios found among the possible pairs. At most one bit may be set. An earlier forward ray may now prevent a charge only if the corresponding bit is set as well. The direction need not occur among the 18 ratios. In that case all bits can be zero.

### Eight axis strokes

In this case count the strokes in the new directions themselves. For each tested sector containing a seam ray, at least one of the four preimage sectors must contain a template stroke leaving the preimage point. A marked stroke forces seam rays at all tested images. It can be drawn only if it fits inside the pentagon in all four placements.

The candidates and their turns have side label 2. They cannot be on the pentagon boundary, which has side label 4, so testing the base suffices for this local fit. There are 49 candidate preimage points. At each, mark the sectors where a stroke leaves the point. Use the same rule for charging ends and backward rays on these marks, with all ten opposite pairs. There is no division by two here, since the template need not be symmetric. Each charge needs a separate stroke. The test excludes a budget of four such strokes.

## Verification

Run `python3 -B exact/facing.py` from the repository root. It reconstructs the first four formulas and checks their LRAT certificates by unit propagation without a solver. Run `python3 -B exact/facing.py --cnf two` to export one of the formulas. The tests in `python3 -B exact/test_facing.py` compare the charges with actual run counts for 5,120 patterns along a line.

Run `python3 -B exact/nib.py` to check the two remaining certificates and `python3 -B exact/test_nib.py` to test the direction labels and preimages. Use `python3 -B exact/nib.py --cnf seven` or substitute `eight` to export either formula.

If you use this result, please credit OpenAI Codex and Cinna Davis and cite <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Facing.md>.
