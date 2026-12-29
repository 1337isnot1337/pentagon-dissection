# At least 60 cuts and 18 template strokes

**OpenAI Codex and Cinna Davis**

> A larger sample raises the cut bound to 62 overall and 65 in the ten directions, where the template also needs 20 strokes. See <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Grow.md>.

Let $P$ be the regular pentagon with vertices the powers of $z=\exp(2\pi i/5)$. Fix the turn $R$ and mirror $S$ from the drawings,

$$
c=(1+z^2)/4,\qquad R(x)=c+z^2(x-c),\qquad S(x)=\bar x .
$$

Suppose $T$ is a finite union of nondegenerate closed polygons and the four copies $T,ST,RT,SRT$ cover $P$ with disjoint interiors. Count maximal straight interior seams, continuing across junctions and stopping at gaps. A direct template is a set of straight strokes whose four placements draw exactly those seams. Overlap is allowed. The five outside sides are free and are excluded from the drawing.

| Allowed directions | Straight cuts required | Direct template strokes required |
|:--|--:|--:|
| Any | **60** | **18** |
| Only multiples of 18° | 60 | **19** |
| At least one other direction occurs | **62** | 18 |

The 168-cut construction uses 52 strokes. These lower bounds apply with no choice of supporting lines or restriction on the number of components. They require the specified four motions. The six guide lines used to *deduce* the drawing are a different measure.

## What the older tests give

An **axis direction** is parallel to some $z^j$. A **side direction** is parallel to some $iz^j$. Together these are the ten directions spaced 18° apart. Write $E$ for the number of cuts on axis lines and $X$ for the number in directions outside the ten. Reflection pairs all axis cuts except the mirror itself, which must be a single full seam since reflection swaps colors. So $E$ is odd. All cuts counted by $X$ are paired, so $X$ is even.

For points with $4p\in\mathbb Z[z]$, reduce $4p$ modulo five at $z=1+\eta$ with $\eta^2=0$, obtaining $u+v\eta$. Label the side line in direction $iz^j$ through this point by $u$ and the axis line in direction $z^j$ by $\lambda=v-ju+2j$. The labels are independent of which eligible point we use, and a line with no such point stays unlabeled. The turn preserves these labels. The mirror preserves $u$ and negates $\lambda$. A line and all four images of any stroke on it stay in the same class, grouping $\lambda$ with $-\lambda$.

The following facts enter the proof.

* Always $E\ge17$, and at least 23 cuts are on side lines with $u=4$. The corresponding stroke counts are at least six and seven. All starting points for the side tests, including the side midpoints used for strokes, have $u=4$. See <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Rays.md>.
* If $X>0$ then $X\ge16$ by <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Directions.md>.
* If $X=0$, the **center group** of lines needs at least 31 cuts. It consists of the axis lines with $\lambda=0$ and the side lines with $u=2$. See <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Gaps.md>.
* If $X=0$ and no axis cut has a nonzero label, a particular list of 2,544 side rays detects at least 26 runs on lines with $u=4$. The proof of this last fact and of the labels is at <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Residues.md>.

## How many lines does a new label cost?

Let $f$ be the indicator of $T$ and $b$ the indicator of $T\cup RT$. Interpret a motion on functions by inverse substitution. Away from boundaries,

$$
b=(1+R)f,\qquad 2f=(1-R+R^2-R^3+R^4)b.
$$

On a line $L$ record a function $g_L$, equal to one where the two banks have different values of $b$ and zero elsewhere. Ignore finitely many endpoints and crossings. Call $L$ active if $g_L$ is one on an interval. We will use classes that contain no outer side, so each active line costs at least one cut.

A seam in such a class yields a jump of $f$ there by pulling it back by an adjacent copy. The second identity forces at least one active line in the class. Reflection carries each jump function to that on the reflected line, since it swaps the two groups of colors in $P$. The five rotated jump functions add to zero modulo two, since summing the rotations of $b$ counts each rotation of $f$ twice. Thus every rotation orbit containing an active line has at least two. When there are just two, their jump functions agree in coordinates transported by rotation.

Write $\alpha=\operatorname{Im}c\ne 0$, $\theta_j=2\pi j/5$. Reflection carries the coordinates of $x=c+z^j(s+it)$ to

$$
(j,s,t)\longmapsto(-j,\ s+2\alpha\sin\theta_j,\ -t-2\alpha\cos\theta_j).
$$

A turn increases $j$ by two and preserves $s,t$.

**Nonzero axis label.** Fix a pair $\lambda,-\lambda$ with $\lambda\ne0$. Each orbit of axis lines is specified by fixed $t$, with $s$ varying along each line. Make one vertex for each orbit with activity and an edge for each reflected pair of active lines. The graph is bipartite by label, and every vertex has degree at least two.

With fewer than four edges there can only be one vertex on each side. For fixed $t,t'$ the reflection formula leaves at most two indices $j$ joining those orbits, since it specifies $\cos\theta_j$. Two links must use opposite nonzero indices. Each orbit therefore has just two active lines, whose jump functions agree in $s$. Transport across the two links gives the same function with the two shifts $\pm 2\alpha\sin\theta_j$. This would make a nonempty bounded set of intervals invariant up to endpoints under a nonzero translation. Hence there are at least four edges, or **eight active lines**.

**Side label 2.** Each orbit now has fixed $s$, with $t$ varying along a line. Since the five numbers $\sin\theta_j$ are distinct, there is at most one link between two different orbits. In the same orbit only the line with $j=0$ can be mapped back into that orbit, and it is fixed as a line.

With fewer than six active lines there can be at most two orbits. One alone cannot supply the required two active lines. With two, each must have its fixed line and one line linked to the other orbit. In each orbit the common jump function in $t$ is symmetric about $-\alpha$ by the fixed line. Across the link, $t$ goes to $-t-2\alpha\cos\theta_j$ with $j\ne0$. This carries the first center of symmetry to $\alpha-2\alpha\cos\theta_j\ne-\alpha$. A nonempty bounded set of intervals cannot have two distinct centers of symmetry. Thus there are at least **six active lines** if this label occurs.

## The ten directions

Assume $X=0$. At each tested ray we read the colors on the two banks arbitrarily near its base. On an interior ray a cut bit is one if those colors differ. On a given line, sort the tested rays by position, reading a backward ray before a forward one at the same point. Each run of ones needs its own cut. The sector and exact-one clauses for the four colors are the ones in the older tests.

The `centerpen` certificate uses the 1,774 center rays and shows that at least **ten strokes** are needed in the center group. The template test gives each possible source ray a bit for whether the template draws it. For each cut at least one of its four preimages must be drawn, and a drawn ray must give cuts at all tested images and remain inside at all images. Counting runs on the source lines gives a lower bound on strokes.

If a nonzero axis label occurs, we have at least $31+8+23=62$ cuts. The eight additional lines take at least two strokes, distinct from the center strokes and the side-label-4 strokes. Hence at least $10+2+7=19$ strokes are needed.

Suppose instead there is no nonzero axis label. Enlarge the old side list by starting along each side from both endpoints and taking turns and inverse turns to depth six, with mirrors free. At each resulting base include all ten directed side rays with at least one bank in $P$. Together with the old list, after removing duplicates, this gives 5,380 rays.

### Counting the extra runs exactly

Pad each line by a zero at both ends. Between consecutive old samples, count each step that **returns to the left bit** after being at the opposite bit, including a possible return at the right sample. For instance, between two old zeros the insertion of `1101` gives `0 1101 0`. It returns to zero twice, so it adds two runs.

For a gap with $m$ changes, the new samples add $\lfloor m/2\rfloor$ runs, since the old gap had either zero changes or one according to the endpoint bits. Each pair of changes gives one return. This works also on lines without an old test, using the two padding zeros.

The `side` certificate limits returns to two, and the sum of old runs and returns to 28. These constraints would hold if there were only 28 cuts in this class, since the old sample already needs 26 runs. The certificate rules them out. In the code, a return is forced by the same triple of bits wherever it occurs, so its weight counts every occurrence. A nonvertical line and its mirror have equal numbers of additional runs. The code charges one twice and skips the other. Each vertical line is counted once.

Thus at least **29 side cuts** are needed in this class. A corresponding template test to depth five on 4,128 rays gives **nine strokes** by the `pen` certificate. Together with the center group we get $31+29=60$ cuts and $10+9=19$ strokes.

## Allowing other angles

Suppose $X>0$. If side label 2 occurs then we need at least $17+23+16+6=62$ cuts and at least $6+7+4+2=19$ strokes. Otherwise we can exclude all side-label-2 rays in the following test.

Use the 53 interior points and the open wedges from <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Gaps.md>. For each opposing pair of open 18° wedges, a color change between the facing banks requires a line strictly inside that pair. For the five pairs with even starting index from 0 to 8, count a marked point only if no earlier marked point could lie on the same line. Their reflected lines belong to the other five pairs, so at most $X/2$ charges are possible.

Combine those tests with the 669 original axis rays, sharing the variables on coincident samples. Count axis runs on the combined list, omitting the mirror line and charging one for it separately. Two certificates give the following exclusions.

| Certificate | Counts that cannot hold together |
|:--|:--|
| `axis19` | $E\le19$ and $X\le20$ |
| `axis21` | $E\le21$ and $X\le16$ |

With at most 61 cuts, subtracting the 23 side cuts leaves $E+X\le38$. This sum is odd, so $E+X\le37$. Since $E\ge17$ and $X\ge16$, the only possibilities have $E=17,19$ with $X\le20$, or $E=21$ with $X=16$. All are excluded.

For strokes, the three separate bounds $6+7+4=17$ leave only six axis strokes and four strokes at the new angles if 17 suffice. Thus $X\le16$. We also have $E\le4\cdot6-2=22$, as follows.

Every stroke that contributes an interval on the mirror has two identical images there. At least two strokes must contribute. Indeed, a single stroke cannot have both its original and its turned line equal to the mirror. To cover the entire mirror in its original position, the image of the endpoint $1$ under $R$ would have to lie in $P$. To cover the whole mirror in its turned position, $R^{-1}(-\cos(\pi/5))$ would have to lie in $P$. Both points lie strictly outside, as checked by the side tests in `test_returns.py`. So the images of six axis strokes give at most 22 distinct segments. Since $E$ is odd we obtain $E\le21$, which `axis21` excludes when $X\le16$.

## Reproduction

From the repository root use Python 3.10 or later. The first four commands replay the earlier steps. The fifth reconstructs the five formulas below and checks their positive-hint LRAT files by unit propagation. No external solver is required.

```sh
python3 -B exact/rays.py
python3 -B exact/directions.py
python3 -B exact/residues.py
python3 -B exact/gaps.py
python3 -B exact/returns.py
python3 -B exact/test_returns.py
```

| Case | Rays, including repeated observations | Clauses | Proof steps |
|:--|--:|--:|--:|
| `side` | 5,380 | 232,440 | 26,300 |
| `pen` | 4,128 | 98,058 | 13,974 |
| `centerpen` | 1,774 | 43,805 | 12,914 |
| `axis19` | 1,729 | 40,766 | 40,344 |
| `axis21` | 1,729 | 40,830 | 38,939 |

Use `python3 -B exact/returns.py --cnf side` to export a formula, substituting any case name. The separate tests check the mirror endpoints and 49,152 combinations of a seven-bit word, a mask and a mirror configuration. In drawing 168 the expanded side sample raises the count from 117 to 119. In drawing 182 the count rises from 94 to 105.

OpenAI Codex developed the return count, the combined ray tests and the proof checker, generated certificates with Glucose through PySAT, and adapted the line-orbit arguments with help from Gemini 4 Neon research assistants. If you use this proof, please credit OpenAI Codex and Cinna Davis and cite <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Returns.md>.
