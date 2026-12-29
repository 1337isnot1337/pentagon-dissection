# A continuous family of centers for the 72° turn

**OpenAI Codex and Cinna Davis**

This first example uses a single affine formula. A [larger family](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Fan.md) now covers the entire allowed sector in 14 steps.

A 72° turn works at every point of a short line segment of centers. The template changes continuously as the center moves. At each setting all four copies are congruent. For comparison, the [144° case](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Centers.md) has only finitely many possible centers for any fixed cut budget.

![The moving-center construction with the same three details magnified at the two endpoints](https://raw.githubusercontent.com/1337isnot1337/pentagon-dissection/main/figures/Interval.png)

**Move the center.** Download the [self-contained viewer](https://raw.githubusercontent.com/1337isnot1337/pentagon-dissection/main/Interval.html) and open the file locally. The black dot marks the rotation center. Drag the small rectangle to magnify any part of the drawing. The initial view shows the junction in the top row above.

## The interval

Let $z=e^{2\pi i/5}$, $\varphi=(1+\sqrt5)/2$, and $P$ be the regular pentagon on the fifth roots of unity. Fix

$$
m=12-4\varphi,\qquad
\frac{4\varphi-5}{2}\le x\le19\varphi-30.
$$

For every real $x$ in this closed interval, let $S$ be complex conjugation and $R$ the 72° turn about $(-z^3-x)/m$. There is a finite union $T$ of polygons for which $T,ST,RT,SRT$ have disjoint interiors and cover $P$.

The endpoints are about $0.7360679775$ and $0.7426457862$. The difference $(34\varphi-55)/2$ is positive. The center lies above the real axis and its distance to the origin decreases strictly throughout the interval, since $\operatorname{Re}(-z^3)=\varphi/2>19\varphi-30$. Thus no symmetry of $P$ identifies two of the centers. This example lies in the [exceptional residue class](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Seventy.md) $m/4=\sqrt5/\varphi$.

## Reading the certificate

The [coordinates](https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/Interval.json) describe the template after scaling the whole picture by $m$. Its four placements are obtained by $1,S,R,SR$ with $R(p)=zp+C-zC$ and $C=-z^3-x$. The arrays for $m$ and the interval specify $a+b\varphi$ and $(a+b\varphi)/c$ respectively. With $D=20$, the vertex row $[a,b,c,d,e,f,g,h]$ represents

$$
\frac{a+b\varphi+(c+d\varphi)x+
       \big(e+f\varphi+(g+h\varphi)x\big)z}{D}.
$$

Each cell lists zero-based vertex indices in counterclockwise order. There are 2,070 vertices and 728 convex cells. The checker uses only integer operations. It does not depend on the search or on a floating point reconstruction.

## Why the certificate works

First consider the open interval. Every edge has a constant direction, one of the 20 multiples of 18°. To verify this, rotate the edge through the powers of $z$ until its coordinates $A+Bz$ give $B=0$ or $2A+(\varphi-1)B=0$ identically in $x$. The rotated edge is then real or purely imaginary. The sign of $A$ in the first case, or $B$ in the second, fixes its orientation. The checker requires the affine expression to have weakly matching signs at the two endpoints and to be nonzero at one of them. Hence the edge keeps that orientation throughout the open interval.

Each cell turns strictly left through less than 180° at every step, with total turning 360°. This proves strict convexity. Indeed, projecting perpendicular to any directed edge, the remaining edges first increase the leftward distance and then decrease it back to zero, with a possible plateau at the maximum. Every vertex other than the endpoints is strictly on the left.

Now take all four copies of every cell and orient them counterclockwise, reversing the reflected paths. Subtract the boundary of $mP$. For each directed edge record $+1$ at its start and $-1$ at its end. The key is the **affine point and the unoriented direction**. The checker verifies that every sum is zero, using the entire affine expressions.

For any chosen $x$, specializing the affine expressions can combine keys and preserves these zero sums. Along any supporting line, count directed traversals in one direction minus traversals in the other. Its jumps along that line are exactly the recorded sums. It starts at zero and thus vanishes on every open subinterval between vertices. This proves cancellation of the directed boundary, including partial overlaps and subdivisions.

Winding numbers now give coverage with multiplicity one inside $mP$ and zero outside, off the finitely many edges. Every cell is counterclockwise and convex, so its winding there is just its indicator. Taking closures gives exact coverage and the interiors are disjoint. Divide by $m$ to return to $P$.

At an endpoint, take the convex hull of each cell's limiting vertices. The cells converge to these polygons or to segments or points, and all four finite unions still cover $mP$. No two limiting polygons have overlapping interiors. A small disk in such an overlap would remain in both corresponding polygons for nearby parameters, by continuity of their support functions. The finitely many degenerate cells may be discarded. The remaining closed union contains the dense complement of these segments and points in $mP$, hence all of $mP$. Degeneration is preserved by isometries, so this discards the same cells in each of the four copies.

## Counts for this family

| Position | Maximal straight cuts | Interior support lines | Nondegenerate cells per color | Regions per color |
| --- | ---: | ---: | ---: | ---: |
| Left endpoint | 2,226 | 214 | 727 | 348 |
| Open interval | 2,230 | 214 | 728 | 347 |
| Right endpoint | 2,230 | 214 | 726 | 347 |

For each edge direction, sort the supporting lines at the midpoint of the interval, then sort all the endpoint coordinates on each line. Adjacent entries in each sorted list have the same weak order at both endpoints. Their differences are affine, so no order changes on the open interval. Identical affine entries are grouped first. A single sweep at the midpoint therefore gives the counts throughout the open interval. At the two endpoints repeat the sweep after grouping coincident lines and points.

On each open span the sweep keeps the signed edge count of each cell. If two different colors occur, the span is an interior cut. Adjacent cut spans merge even through a crossing. If two cells of one color occur instead, join them when counting regions. An isolated contact at a vertex does not connect regions. A degenerate cell has zero directed count on every open span and makes no contribution.

## Verify the family

Run the [geometry checker](https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/interval.py) and the [counting program](https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/interval_counts.py) in a checkout of <https://github.com/1337isnot1337/pentagon-dissection>. Both use only the Python standard library.

```sh
python3 -B exact/interval.py
python3 -B exact/interval_counts.py
```

OpenAI Codex found the moving family and checked the affine identities for the simplification problem proposed by Cinna Davis. If you use this construction, please credit OpenAI Codex and Cinna Davis and cite <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Interval.md>.
