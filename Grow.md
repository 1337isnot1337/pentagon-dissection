# At least 65 cuts along the ten directions

**OpenAI Codex and Cinna Davis**

Let $z=\exp(2\pi i/5)$ and take the regular pentagon with vertices $1,z,z^2,z^3,z^4$. Put $c=(1+z^2)/4$, $R(x)=c+z^2(x-c)$ and $S(x)=\bar x$. Suppose a finite union of polygons $T$ gives four copies $T,ST,RT,SRT$ covering the pentagon with disjoint interiors.

Count each maximal straight interior seam once, continuing through crossings and stopping at gaps. A direct template draws the seams by placing each straight stroke under the four maps. Strokes may overlap. The five outer sides are excluded.

**If every cut direction is a multiple of 18°, the drawing needs at least 65 cuts and the template needs at least 20 strokes.** For arbitrary directions the bounds are at least 62 and 18, using the other-angle case of <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Returns.md>.

## Combining the counts

As in <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Residues.md>, at a point $p$ with $4p\in\mathbb Z[z]$ evaluate $4p$ at $z=1+\eta$ modulo five with $\eta^2=0$. Write the result as $u+v\eta$. On a line parallel to $iz^j$ the side label is $u$. On a line parallel to $z^j$ the axis label is $\lambda=v-ju+2j$. The labels are independent of the eligible point on that line. A line with no eligible point remains unlabeled.

Group the axis lines with $\lambda=0$ together with side lines of label 2, forming the center group. The placements preserve this group. They also preserve the side lines of label 4 and the group of axis lines with nonzero label. Thus a single cut or stroke can contribute to only one of these counts.

| Lines in the drawing | Center group | Side label 4 | Nonzero axis label | Total |
|:--|--:|--:|--:|--:|
| Some axis cut has nonzero label | 34 | 23 | 8 | **65 cuts** |
| Same case, template | 11 | 7 | 2 | **20 strokes** |
| No such axis cut | 34 | 32 | 0 | **66 cuts** |
| Same case, template | 11 | 10 | 0 | **21 strokes** |

The first case uses the unconditional side tests at <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Rays.md> and the eight-line argument at <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Returns.md>. The other numbers come from four new certificates.

## Larger samples

Each test looks at the two banks of a short ray from a specified point. On each bank the four possible tile memberships sum to one. Inside a sector between successive multiples of 18°, the color is constant near the base because no edge can enter its interior arbitrarily close to the base. This lets the tests identify the two memberships facing each other across that sector. The side tests also identify sectors across an axis ray with a forbidden nonzero label.

Along any given straight line, a run of cut bits separated from another by a zero needs a different cut. Count strokes in the same way using template bits. A stroke covering a tested ray must give a cut in every tested image and must stay in the pentagon at every placement. Each cut ray needs at least one of its four preimages drawn. Untested positions are free. See the detailed tests at <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Sectors.md>.

Use a turn or inverse turn as one step and allow mirrors at no cost. Keep a ray if at least one bank lies inside the pentagon. Take all further steps only from retained rays.

* For **center cuts**, start with the center sample of 1,774 rays. Also start horizontal rightward rays at the 53 points of <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Gaps.md> and take up to five steps. At every base from either list, add all retained rays on lines of the center group.
* For **center strokes**, do the same with the three new starting points $1/2,\tau/4,-(1+\tau)/4$, where $\tau=z+z^{-1}$. Use up to eight steps.
* For **side cuts**, start with the 5,380 rays of the depth-six side test. Extend from both ends of the pentagon sides, pointing along the sides, to depth seven. At every resulting base include every retained ray parallel to a side. If there were at most 31 cuts here, the extra rays could add at most two runs, since the old rays already require 29. Use the return count of <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Returns.md> to impose both limits.
* For **side strokes**, take the extension to depth eight and count runs in the source template.

## Verification

Run `python3 -B exact/grow.py` at the repository root after the tests in <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Returns.md>. Use `python3 -B exact/grow.py --cnf center` or substitute another test name to export a formula. The verifier checks the supplied LRAT steps by unit propagation in Python. It uses no solver or sample solution.

| Case | Rays | Clauses | Proof steps |
|:--|--:|--:|--:|
| `center` | 4,374 | 202,793 | 37,020 |
| `centerpen` | 4,054 | 99,005 | 28,568 |
| `side` | 6,776 | 302,964 | 44,403 |
| `sidepen` | 8,720 | 199,421 | 43,156 |

If you use this result, please credit OpenAI Codex and Cinna Davis and cite <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Grow.md>.
