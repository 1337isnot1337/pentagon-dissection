# Four cuts cannot work

**OpenAI Codex and Cinna Davis**

**Every dissection of a regular pentagon into four congruent polygonal sets needs at least five straight interior cuts.** A nonconvex corner already forces at least six. These bounds allow arbitrary placements and disconnected sets. For the particular four placements of the 168-cut example, the stronger bound is 65. See <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Facing.md>.

Count a straight cut once as long as it continues without a gap, even across a junction. Count only the seams between different tiles, excluding the pentagon outline. A tile is a finite union of nondegenerate closed polygons. We require disjoint interiors. All components of a tile move together under one isometry, which can include a reflection.

## A test you can do by hand

Here are four cuts giving four triangles and four quadrilaterals. That looks promising if each tile is to have one of each. Can we make the tiles congruent by sliding the ends of the cuts?

![An unsuccessful subdivision with four triangles and four quadrilaterals. The numbers at the five pentagon vertices are all 2. Every other junction has weight zero.](https://raw.githubusercontent.com/1337isnot1337/pentagon-dissection/main/figures/Weights.png)

The answer is no while the junctions keep this form. Assign a weight to each corner of each tile. If several sectors of one tile meet at a point, count each sector separately. Flat sectors have weight zero. Here are the weights for convex corners, with angles in degrees.

| Angle | $(0,36)$ | $36$ | $(36,72)$ | $72$ | $(72,108)$ | $108$ | $(108,144)$ | $144$ | $(144,180)$ |
|:--|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Weight | 2 | 0 | 1 | 2 | 0 | 2 | 3 | 0 | 2 |

Work modulo four. Two supplementary angles have total weight zero. A single angle of 108° has weight two, and **every split of 108° into two positive angles also gives two**. For instance, a split at 36° gives weights 0 and 2, and a split at 54° gives 1 and 1.

It follows that the following three conditions cannot hold together, **regardless of how many cuts there are**.

* Each pentagon vertex has at most one cut ending there.
* Each point inside a pentagon side has at most one cut ending there.
* Every interior junction is an ordinary crossing of two cuts or a T where one cut ends on another.

Indeed, all the angles away from the original vertices can be paired into supplementary pairs after ignoring flat sectors. The total is $5\cdot 2=10\equiv2\pmod4$. Four congruent tiles give four identical lists of corner weights, so their total must be zero modulo four.

One consequence is that five cuts cannot produce sixteen regions in a solution. To achieve the maximum of sixteen, all ten pairs must cross separately in the interior, leaving only distinct tips on the boundary. The same test excludes the maximum for every positive number of cuts.

## Counting the ends of cuts

Write $M$ for the number of cuts, and $R$ for the number of reflex sectors (angles greater than 180°) in **one** tile. Then

$$
2M\ \ge\ 8R+3,\qquad M\ \ge\ 4R+2.
$$

First, at least three ends of cuts must be on the outer boundary, counting multiplicity. With at most two, the boundary splits into at most two arcs each belonging to one tile, including the arc endpoints by closure. One tile contains at least three of the pentagon vertices and hence a pair of nonadjacent vertices.

That pair attains the diameter. The only pairs at this distance in the pentagon are endpoints of diagonals. In fact squared distance from a fixed point is strictly convex, so each endpoint of a maximizing pair must be an extreme point. Congruence now gives at least eight incidences between tiles and pentagon vertices. At a pentagon vertex with $t$ incident cuts there are at most $t+1$ incident tiles. We need at least three ends there in total, a contradiction.

Next, both rays bounding a reflex sector must end their cuts at its tip. A straight continuation would enter the sector. The four copies give $4R$ such sectors, all at distinct interior points since two angles greater than 180° cannot fit around one point. They cost $8R$ more ends.

### What remains with at most five cuts

There are no reflex sectors. Each component of a tile's **interior** is the interior of a convex polygon, which we call a cell. Two cells of the same tile may touch at a point.

Here is one way to justify convexity in the presence of such contacts. Keep just the points of an open component at distance greater than $\varepsilon$ from its complement. For small enough $\varepsilon$, its new boundaries have only convex corners. Indeed, choose disjoint small disks around the finitely many vertices. Inside a smaller disk each sector shrinks by moving its two sides inward, since it is an intersection of half-planes. Along the remaining edge portions the offsets are straight. With $\varepsilon$ sufficiently small the only interactions are those at the indicated sectors. Each resulting component is a polygonal interior with no reflex corners, so has no holes and is convex. Any two points of the original component have a path in it with positive clearance. Taking $\varepsilon$ smaller than that clearance puts them in one convex component, so the segment between them was inside too.

A cell cannot contain three pentagon vertices. In units of the area of a triangle on three consecutive vertices, the two possible triangle areas are $1$ and $\varphi=(1+\sqrt5)/2$. This follows from the diagonal to side ratio. The pentagon has area $2+\varphi$, so the area of one tile is less than $1$. In particular at least three **distinct** points on the outer boundary must have tips, by the same arc argument.

## From straight cuts to a finite list

Let $F$ count the cells in the whole pentagon. It is a positive multiple of four. Extending the cuts to full lines and adding one line at a time gives

$$
F\le 1+M+\binom M2.
$$

So for $M\le 4$, only four and eight cells need checking. Eight requires at least four cuts. Each tile consists of a single convex polygon or two convex polygons.

At an interior meeting $v$ of cuts let $p_v$ count the cuts continuing through it. Then

$$
F=1+M+\sum_v (p_v-1).
$$

Indeed, the seam graph together with the boundary is connected. A detached component would have a vertex on its convex hull with an exterior sector larger than 180°, or an unsupported end. Subdividing at all meetings gives $M+\sum_v p_v$ internal edges. In Euler's formula the outer vertices and outer edges cancel, giving the displayed count.

We use `exact/small.py` to enumerate these subdivisions and test the directions of their sides. It never chooses coordinates for a junction. Below are the details of the enumeration so that one can check what it covers.

### 1. Place the junctions along each cut

* `events` lists the continuing cuts and the ending cuts at each interior junction. At least two cuts meet. If none continues, at least three end, since two ending rays would leave a reflex sector or form one straight cut. No pair can meet twice and no cut has more than two ends. Leave at least three tips for the boundary.
* The target sum of $p_v-1$ is $F-1-M$. Each positive unit needs at least one previously unused pair of cuts. Each negative unit needs at least three pairs. These give the two early exits in `generate`. Even when the target sum is reached, the search continues to include more junctions. Equivalent lists under renaming the cuts need only be considered once.
* `line_orders` orders all the through junctions between the two ends of each cut. Missing ends become distinct boundary tips for now. With two boundary tips the order can be reversed by swapping the names of the tips. With one or two interior ends we fix which end starts the cut.

### 2. Walk around the cells

Imagine shortening the cuts by an arbitrarily small distance at the pentagon boundary, so tips at a common point become distinct. Equivalently, intersect the drawing with a slightly smaller concentric pentagon. The interior meetings stay put. Each connected component of the shortened graph still has a tip on the new boundary.

* `rotations` lists counterclockwise cyclic orders of the outgoing rays at each interior meeting. Among the continuing cuts the first half of the order is repeated with opposite signs. The terminating rays can be inserted anywhere. If all rays end, every cyclic order is tried.
* `rotations_on_graph` walks with the incident face on the left, taking the predecessor of the returning ray at each meeting. At a temporary tip it turns back. For each connected component on its own all tips must be on the same outside walk. Euler's formula for the separate planar graphs gives a second check.
* `outsides` reverses each such clockwise outside walk to obtain the order of its tips on the counterclockwise boundary. Tips from two disjoint connected components cannot alternate, because paths joining the respective pairs would intersect. We therefore insert one cyclic list into a gap of another, trying all rotations, gaps and orders of insertion. This includes every nonalternating arrangement. To see it, fix the first component. Every other component lies in one of its gaps. Within each gap the intervals from first to last tip of the other components are nested or disjoint, and a nested interval lies in one gap of the enclosing component. Insert the outer intervals first.
* `layout` now walks the actual cells, using the next tip on the boundary instead of turning back. A step between two consecutive tips stands for a boundary gap, possibly of zero length in the original drawing.

### 3. Restore the pentagon boundary

`real_gaps` tries all choices of positive gaps with at least three distinct boundary sites. A chain of zero gaps merges the incident tips at a single point. Distinct tips of one cut cannot coincide. Every pair meeting at this point is charged against the same one-meeting limit as before.

`borders` distributes the five pentagon vertices. Each positive gap can have zero, one or two vertices strictly inside, since a cell cannot contain three. Each distinct tip site either is a pentagon vertex or lies in the interior of a side. If a total of $b$ tip sites coincide with pentagon vertices, insert $5-b$ vertices into positive gaps.

The number of sides of each cell is known even before deciding **which** $b$ sites are vertices. Count the turns at interior junctions and count one turn per step across a boundary gap. For a positive gap add one more turn and all vertices strictly inside it. This counts both ends of each positive gap and just one turn at a zero gap. Each side count must occur a multiple of four times.

`expand` writes the full list of edges, recording even a junction along a straight side. A convex cell has a simple boundary and contains at most two pentagon vertices. The pair consisting of its side count and its number of diameter pairs must occur with multiplicity divisible by four, by congruence.

### 4. Group the cells into tiles

With four cells there is just one grouping. With eight, `colorings` matches the first cell to each possible partner. The pair becomes the reference tile. In each subsequent pair both orders are allowed, so we know which component corresponds to which. Matching cells need equal side counts and diameter counts.

Two cells in one tile can have at most a point in common. A shared interval would join their interiors in the union. A point contact is recorded in both boundary walks, even when one cell has a straight angle there. The contact count and the number of diameter pairs in the whole tile must agree for the four pairs.

### 5. Test the directions exactly

Orient each cell boundary counterclockwise. Measure directions in units of 36°, modulo ten. The outside edges have directions $0,2,4,6,8$. Give cut $j$ a free **real** variable $x_j$ in its chosen direction, and $x_j+5$ in reverse. Merge straight continuations along each cell.

For one copy let $s$ be $+1$ for a direct motion and $-1$ for a reflection followed by a direct motion. Each corresponding pair of sides gives a congruence

$$
d_{\rm destination} - s\,d_{\rm source} = \theta \pmod{10}.
$$

A reflected cell is traversed in reverse order with each side reversed. Try both signs and all cyclic shifts in each matched cell. The shifts can be different, but **the sign and angle must be the same for both components** of a tile. Subtract the first equation for the placement from each of the others to eliminate $\theta$. The remaining variables are shared across all three comparisons with the reference.

`add_rows` uses the integer Euclidean algorithm in the pivot column, swapping rows and subtracting integer multiples. These are reversible operations on congruences. A row with no variables and a nonzero constant modulo ten is impossible. Otherwise a triangular system is solvable over the real circle by back substitution, since multiplication by any nonzero integer maps the circle onto itself. No division of a congruence by a nonunit is used.

The test ignores many other requirements, including matching lengths and the relative position of two cells. That can only let extra candidates through.

## Reproduce the count

From the repository root use Python 3.10 or later. The two files use only the standard library.

```sh
python3 -B exact/test_small.py
python3 -B exact/small.py
```

| Cuts | Cells | Encodings | With a grouping | Groupings tested | Surviving |
|--:|--:|--:|--:|--:|--:|
| 2 | 4 | 8 | 8 | 8 | 0 |
| 3 | 4 | 260 | 260 | 260 | 0 |
| 4 | 4 | 84 | 84 | 84 | 0 |
| 4 | 8 | 88,498 | 22,490 | 115,258 | 0 |
| 5 | 4 | 0 | 0 | 0 | 0 |

Different encodings can describe the same subdivision. The program prints the first five columns and stops with an error if a grouping satisfies the direction equations. It does not need the angle weights from the picture. The tests include 24 orderings of a valid five-piece fan, and a five-color example with one triangle and one trapezoid per color. Both direct and reflected matches are checked against their known angles.

**This excludes every drawing with four or fewer cuts.** The last row is an additional check for a tile with one convex component. The two remaining cases at five cuts, eight and twelve cells, are resolved at <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Five.md>.

### Why a single convex polygon cannot work at any cut count

Theorem 3 at <https://github.com/cat-state/pent/blob/07b02046532323e819f6824550a95b96f740164ebcf9af0abfe159313a600a7a/README.md> also rules out four congruent convex polygons using Z3. Here is how the subdivision count above gives this result.

If there are just four convex cells, each pair has at most one shared edge. The intersection is convex and no third cell can meet the open part of a common interval, since the first two already fill both half-disks there. Thus there are at most six internal edges. The table covers up to five cuts, so it remains to consider six cuts with six internal edges.

In this case none of the cuts continues through a meeting. Euler's formula gives three interior vertices. Each has degree at least three. With at least three tips at the boundary this uses all twelve ends, so the three interior vertices are trivalent. At least three edges must join pairs of them, hence they form a triangle. There is no room for any further edge inside that triangle. The four congruent cells would all be triangles, with twelve corners in total. Yet the interior vertices supply nine genuine corners and the pentagon supplies at least five more.

## Credits

Gemini 4 Neon research assistants contributed the reflex-sector count, the diameter argument and a supplementary-angle obstruction. OpenAI Codex derived the weight table, enumerated the plane subdivisions, wrote the direction test and ran the checks. If you use this result, please credit OpenAI Codex and Cinna Davis and cite <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Small.md>.
