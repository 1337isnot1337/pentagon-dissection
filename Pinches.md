# How point contacts limit a pentagon dissection

**OpenAI Codex and Cinna Davis**

Allow each color to connect across corners, even when its interior has several separate regions. For the motions in these drawings, a color with eight interior regions would still split into **at least two pieces** after all point contacts count. The separate lower bound of eight on the number of interiors is at <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Regions.md>.

Let $k$ count the connected components of the interior of one color and $c$ the connected components of that color including its boundary. We prove

$$
k+c\ge 10.
$$

In particular, **a connected tile needs at least nine interior regions**. This is a necessary condition. We do not know whether nine suffice.

## Setting

Fix $z=\exp(2\pi i/5)$, the regular pentagon $P$ with vertices $1,z,z^2,z^3,z^4$, and the two isometries

$$
S(w)=\bar w,\qquad R(w)=z^2w+(1-z^4)/4.
$$

Let $T$ be a finite union of nondegenerate closed polygons. Suppose the four colors $T,ST,RT,SRT$ have disjoint interiors and cover $P$. The cut directions and positions are arbitrary.

## Count sectors and colors separately

Draw the seams and the outside edges of $P$ as a planar graph. Insert vertices at every endpoint, bend, crossing and junction. Subdivide any isolated cycle. At a vertex $v$, let $m$ be the number of sectors inside $P$ and $d$ the number of distinct colors among them. Read the sectors on a small circle or, at the boundary, on the arc inside $P$. A sector runs from one seam or outside edge to the next.

| Location | Ordinary score | Distinct score |
|:--|--:|--:|
| Interior vertex | $m-2$ | $d-2$ |
| Boundary vertex | $m-1$ | $d-1$ |

![Three four-way crossings with ordinary score two and distinct scores two, one and zero](https://raw.githubusercontent.com/1337isnot1337/pentagon-dissection/main/figures/Pinches.png)

Write $A$ and $B$ for the respective sums over the whole drawing. Both scores are nonnegative at each vertex. In the interior a genuine seam has at least two incident colors. The ordinary score is precisely the degree minus two. There are $4k$ inner faces and the exterior. If the planar graph has $g$ components, Euler's formula gives

$$
A=2E-2V=8k-2g\le 8k-2.
$$

The difference at a vertex is $m-d$. For each color that occurs there, this counts its sectors after the first.

Consider just one color. Its closed set is the union of the closures of its $k$ interior components. Each closure is connected. Starting with $k$ separate labels, identify the labels of all closures that meet at a point. Distinct closures can meet only at vertices. A common open edge would have the same color on both sides, joining the interiors across that edge. All identifications together leave $c$ groups, since this is a finite union of compact sets.

If the color occupies $s>0$ sectors at a vertex, at most $s$ different closures can meet there. This vertex can reduce the group count by at most $s-1$. Thus the extra sectors of one color sum to at least $k-c$. Applying this to all four colors gives

$$
A-B\ge 4(k-c),\qquad B\le 4k+4c-2.
$$

This argument also covers holes, repeated contacts between the same regions and vertices with many incident sectors.

## What can be observed in one half?

Work in $H$, the part of the pentagon above the real axis in complex coordinates. In the drawings this is the right half. Its four corners are $1,z,z^2$ and the midpoint $L$ of the opposite side. Write $D=[L,1]$ for the mirror. It is a seam because reflection swaps the colors in two pairs.

For the ordinary score, use the half-pentagon graph as in <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Euler.md>. It has $2k$ inner faces, so its ordinary score is at most $4k-2$.

For the distinct score, use the symmetry of the **whole** graph. Off $D$, each vertex has a separate reflected copy. On $D$, let $r$ count which of the two mirror pairs are present on the upper side. In the full pentagon exactly $2r$ colors meet there. This contributes $2r-2$ to $B$ in the interior of $D$ and $2r-1$ at either endpoint. Remove one unit at each endpoint and divide by two. The resulting budget is

$$
(B-2)/2\le 2k+2c-2.
$$

It counts $r-1$ everywhere on $D$, including both endpoints. Away from $D$ it counts the distinct score in the upper half.

## Two tests on the same samples

We use the 90 bases and the 627 infinitesimal samples in the seven-region proof. At boundary bases we also need the colors immediately before and after the detour. We add the missing samples tangent to each boundary edge, with the second-order term pointing into the half-pentagon. There are **721 samples** in all. Each sample is inside an open region for all sufficiently small positive parameters. The quadratic perturbation prevents a sample curve from lying on any fixed straight edge.

The matching test in `euler.py` assigns one of eight letters to each sample. As before, a letter determines a unique partner and the partner has the opposite case. The physical colors in the upper half are

| Letters | Color | Mirror pair |
|:--|:--|:--|
| a, c | $T$ | first |
| b, d | $ST$ | first |
| A, B | $RT$ | second |
| C, D | $SRT$ | second |

**Ordinary test.** Around each interior base, count cyclic changes of letter and discard the first two changes, or all of them if fewer. On the detoured boundary, count every change, including the return to the start. A change between different letters of the same physical color counts twice. The two samples are in different interior components of that color because a connected region and its partner stay on fixed sides of the mirror. A curve crossing the seams transversely away from vertices must therefore leave the color and return. The sampled total is at most the ordinary score of the half-pentagon.

**Distinct test.** Count only the following observations.

* At an interior base, count distinct physical colors in the samples and subtract two, stopping at zero.
* At an outer boundary base off $D$, count distinct physical colors and subtract one. At a base on $D$, count distinct mirror pairs and subtract one.
* Between successive boundary bases, compare the last tangent sample at the first base with the first tangent sample at the next. Charge one if the physical colors differ on an outside edge, or if the mirror pairs differ along $D$.

Every corner is a base. The last comparison is therefore on a single edge. A tangent sample follows the sector next to that edge, since the first displacement along the edge is of order $\varepsilon$ and the displacement into the polygon is of order $\varepsilon^2$. A changed color or pair forces a contributing vertex in the open gap. The gaps are disjoint and exclude the bases. This proves that the distinct test costs at most $(B-2)/2$.

## The finite contradiction

If $k+c\le 9$ then $k\le 8$. The two tests on a valid dissection must simultaneously score at most **30** and **16**. The checked formula has 9,118 variables and 45,570 clauses. Its 6,032 proof steps rule out that combination.

Each candidate matched pair has one Boolean variable. Every sample has exactly one partner, and no point can be used by two pairs. For each comparison the clauses force a change bit when the selected labels differ. For an extra change or an observed color, a conjunction of the relevant selected variables forces its bit. Threshold counters add the bits and discard the free units at each base. Setting all these bits to their actual values satisfies every implication, so a legitimate drawing within the two budgets would give a satisfying assignment.

## Check the proof

Run these commands at the root of the checkout with Python 3.10 or newer. They use only the standard library.

```sh
python3 -B exact/pinches.py
python3 -B exact/test_pinches.py
```

The first program rebuilds the clauses and checks the supplied ordered unit-propagation hints. Use `--cnf` to export the formula. The second checks the tangent directions, copy labels and scores on two actual drawings. Their ordinary and distinct scores on these samples are 60 and 30 for layout 168, and 62 and 34 for layout 182. The proof file is at <https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/Proofs/pinches.lrat.gz>.

A Gemini 4 Neon research assistant suggested separating repeated sectors from distinct colors in the Euler count. OpenAI Codex developed the bound for arbitrary numbers of closed components, designed the simultaneous tests, generated the contradiction with Glucose via PySAT and wrote the proof checker. If you use this result, please credit OpenAI Codex and Cinna Davis, and cite <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Pinches.md>.
