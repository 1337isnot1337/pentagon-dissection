# At least 58 straight cuts

**OpenAI Codex and Cinna Davis**

> **Update.** Counting additional runs in each gap raises the bound to 60 cuts. See <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Returns.md>.

Let $z=\exp(2\pi i/5)$, let $P$ be the convex hull of the five powers of $z$, and take

$$
S(x)=\bar x,\qquad R(x)=z^2x+(1-z^4)/4.
$$

**Theorem.** If $T$ is a finite union of nondegenerate closed polygons and $T,ST,RT,SRT$ cover $P$ with disjoint interiors, their seams need at least **58 straight interior cuts**. Count maximal straight runs, continuing through a junction or crossing but stopping at a gap. The five outside sides are free. The theorem allows any cut directions and positions.

The 168-cut drawing uses these same motions. The bounds leave a gap of 110 cuts. Here is the argument for ruling out 57.

| Directions and lines used | What forces the bound |
|:--|:--|
| All directions are multiples of 18°, with a nonzero axis label | At least 31 center cuts, 23 side cuts and 4 other cuts |
| All directions are multiples of 18°, without a nonzero axis label | At least 31 center cuts and 27 side cuts |
| Some direction lies strictly between multiples of 18° | At most 57 cuts would leave exactly 17 axis cuts and 16 cuts in the new directions. Tests at 53 points contradict those counts. |

## Two observations about lines

Call directions parallel to $z^j$ **axis directions** and those parallel to $iz^j$ **side directions**. Together they form the ten directions spaced 18° apart.

The points used for line labels satisfy $4p\in\mathbb Z[z]$. Reduce $4p$ modulo five by putting $z=1+\eta$ with $\eta^2=0$, giving $u+v\eta$. On the side line through $p$ in direction $iz^j$ use the label $u$. On the axis line through $p$ in direction $z^j$ use $\lambda=v-ju+2j$. The proof at <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Residues.md> shows that the labels are constant along a line wherever defined. The turn preserves both, and reflection preserves $u$ and negates $\lambda$. The five exterior lines have $u=4$. A line without any such point remains unlabeled.

**Parity.** There are an odd number of axis cuts, and an odd number on the axis lines of label zero. In each count all cuts pair under reflection except the full mirror interval itself. Indeed, no color is fixed under reflection. Every point of the open mirror interval must lie on a seam, and no other axis line is invariant under reflection.

**A side line of label 2 costs at least three cuts of that label.** To see why, let $f$ be the indicator of $T$ and $h$ that of $T\cup RT$. Acting on functions by inverse substitution gives, away from edges,

$$
h=(1+R)f,\qquad 2f=(1-R+R^2-R^3+R^4)h.
$$

If there is such a cut, pull a short subinterval back by the placement of one adjacent color. There is a jump of $f$ on a line of that label. Thus there must be a jump of $h$ on at least one line in its rotation orbit. Call a line with such a jump active. Each active line of label 2 carries an interior seam, since no outer side has this label. Each rotation orbit with any active lines has at least two. Indeed the sum of the five rotated indicators $h$ is twice the sum for $f$, so the jumps cancel modulo two. Reflection also preserves activity because it interchanges the two groups of colors.

Suppose there were only two active lines of this label. Both would belong to one rotation orbit. Write $c=(1+z^2)/4$ for the center of $R$. The five lines of the orbit can be written

$$
\operatorname{Re}(z^{-j}(x-c))=t,\qquad j=0,1,2,3,4
$$

with one fixed real $t$. Only the line with $j=0$ could be invariant under reflection. If the two lines are interchanged, their indices must be $j$ and $-j$ with $j\ne0$. This would require $\operatorname{Re}(z^{-j}c)=\operatorname{Re}(z^{j}c)$, impossible since $\operatorname{Im}c\ne0$ and $\sin(2\pi j/5)\ne0$. This proves the claim.

## How to use an exact count

The ray tests at <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Rays.md> compare two nearby points on opposite banks of a ray. With both points inside the pentagon, the bit is 1 exactly when the colors differ. Sort the bits along each supporting line, with the backward ray first at a shared point. The number of runs of ones is a lower bound on the cuts on that line.

Suppose the measured total already equals the available number of cuts in a group. Add any further tests on those lines or on other lines in that group. Insert a zero at each end of each list. **Between consecutive old bits the new list must be monotone.** In fact, twice the number of runs is the number of changes in the padded list. Inserting bits can only increase this number or leave it unchanged. Equality requires every gap to keep its original number of changes, either zero or one.

The checker uses two clauses per step in a gap. If the old left bit is zero, forbid a step from one to zero. If it is one, forbid a step from zero to one. For a line with no old observations this forces all the new bits to zero.

## When all cuts follow the ten directions

The center group consists of axis lines with $\lambda=0$ and side lines with $u=2$. It needs at least 30 cuts by <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Residues.md>. Assume it has just 30. By parity some side cut of label 2 must occur. The three-cut observation then leaves at most 27 axis cuts in this group. The **split** certificate rules out these two simultaneous upper bounds using the 1,774 original center rays. Thus at least **31** are needed.

If a seam uses an axis line with nonzero label, the rotation and reflection argument of the same reference gives at least four cuts on such lines. The original side ray test requires 23 cuts on lines with $u=4$. This yields $31+4+23=58$.

Otherwise the side test of that reference gives 26 runs on lines with $u=4$. If these are all the available cuts of that label, the monotonicity rule applies. Start along the five sides from both ends, take turns and inverse turns to depth four with mirrors free, and collect the resulting base points. At each of them test all ten directed side rays with at least one bank inside. Adding these rays increases the list from 2,544 to 3,260. The **sides** certificate rules out keeping the original count. This yields $31+27=58$.

## When a cut uses another angle

Assume at most 57 cuts. The original ray bounds give 17 on axis lines and 23 on side lines with $u=4$. The argument at <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Directions.md> gives at least 16 lines at other angles. The number of cuts at these other angles is even by reflection. The axis count is odd. These two counts must therefore be exactly 16 and 17. There is no room for the three cuts required by any side line with $u=2$.

Take the points of <https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/Proofs/junctions.json> with $u=2$ and $v=0$, and add their mirrors. This gives 53 distinct interior points. Test all 20 directed rays at each point. The side bits are zero. The axis bits must obey the monotonicity rule relative to the original 17-run test.

At any of these points, compare the two banks facing each other across an open wedge of 18°. When their colors differ, a seam must leave the point strictly inside the wedge. This follows from polygonality, even if several rays of seam occur between the two banks.

![A hypothetical slanted cut through three of the test points, its reflection, and an enlarged 18-degree wedge used to count the cut once](https://raw.githubusercontent.com/1337isnot1337/pentagon-dissection/main/figures/Wedges.png)

Number wedges counterclockwise, with wedge $k$ starting at $18k$ degrees. For each even $k$ from 0 through 8, mark a point if there is a change in wedge $k$ or its opposite $k+10$. Charge a marked point $p$ only if no other point $q$ marked for that pair has $p-q$ in wedge $k$.

Each charge requires a different supporting line. If two charges used the same line, they would use the same wedge pair and one point would precede the other. The rule can undercount, since it drops a charge even if the earlier point only *might* share the line. The mirror of every charged line belongs to an odd wedge pair, so it costs another line. With 16 cuts available, there can be at most eight charges. The **free** certificate rules this out, finishing the proof.

## Replaying the proof

Use Python 3.10 or later from the checkout root. No SAT solver is needed. The first three commands verify earlier bounds. The fourth reconstructs the new formulas and checks the positive-hint LRAT certificates. The last runs additional tests.

```sh
python3 -B exact/rays.py
python3 -B exact/directions.py
python3 -B exact/residues.py
python3 -B exact/gaps.py
python3 -B exact/test_gaps.py
```

| Case | Rays | Clauses | Proof steps |
|:--|--:|--:|--:|
| split | 1,774 | 117,495 | 15,655 |
| sides | 3,260 | 104,152 | 14,829 |
| free | 1,729 | 47,415 | 8,949 |

Use `python3 -B exact/gaps.py --cnf free` to export a formula. The other case names work in place of `free`. The tests check all 16,384 pairs of seven-bit lists and masks, and 343 slanted pairs of points. In the 168-cut drawing the extra side tests raise the visible count from 117 to 119. In the 182-cut drawing it rises from 94 to 102.

OpenAI Codex derived the parity and wedge arguments, generated the three certificates using Glucose through PySAT, wrote the checker and drew the figure. If you use this proof, please credit OpenAI Codex and Cinna Davis and cite <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Gaps.md>.
