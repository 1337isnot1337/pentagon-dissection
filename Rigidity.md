# How far can the seams move?

**OpenAI Codex and Cinna Davis**

The 168-cut drawing is isolated. **Every sufficiently close, different drawing needs at least 171 cuts on at least 82 interior lines.** This includes changes in the four isometries, the slopes, the contacts and the number of pieces. In the same sense, changing the 182-cut drawing requires at least 184 cuts on at least 86 lines.

These are local statements. They leave open the possibility of a much shorter construction elsewhere.

![The 168-cut drawing separated into 119 cuts linked to the outside and 49 cuts linked to the mirror, then combined.](https://raw.githubusercontent.com/1337isnot1337/pentagon-dissection/main/figures/Rigidity.png)

## The neighborhood

Fix the regular pentagon. Each color is a finite union of nondegenerate closed polygons. Name the colors to match the reference. The distance for the **cut** result is the maximum of the four Hausdorff distances. Every point in a color must be near some point of the same color in the other drawing, in both directions. For the **line** result it suffices that the area changing color is small. Moving a whole small triangle far away illustrates the difference between the two tests.

A cut ends at a gap. Distinct cuts on a common straight line count just once in the line column. The five sides cost nothing.

| Reference | Cuts now | Cuts required nearby | Lines now | Lines required nearby |
|:--|--:|--:|--:|--:|
| 168 | 168 | **171** | 79 | **82** |
| 170 | 170 | 172 | 76 | 78 |
| 170b | 170 | 172 | 78 | 81 |
| 172 | 172 | 174 | 87 | 90 |
| 180 | 180 | 183 | 87 | 90 |
| 182 | 182 | **184** | 84 | **86** |
| 187 | 187 | 189 | 84 | 86 |
| 198 | 198 | 201 | 86 | 87 |
| 200 | 200 | 203 | 86 | 89 |
| 208 | 208 | 211 | 91 | 92 |

“Required nearby” applies only to a different drawing. Each entry asserts a positive neighborhood exists. We do not compute its radius or claim sharpness.

## First fix the motions

Suppose one entry fails. Take a sequence of counterexamples converging to the reference in the specified sense. The cut count is bounded even for the line test. On each line, the other supporting lines and the five sides split the interior of the pentagon into a bounded number of intervals on which adjacency is constant.

Take one color as the template. Pass to a subsequence along which its three isometries to the other colors converge. Their linear parts are orthogonal and their translations bounded. The limiting isometries map the reference template to its three copies. This follows directly for Hausdorff convergence. For area convergence, apply each isometry to the fixed reference template. The resulting indicators converge in area since the polygonal boundary has area zero. The difference from applying it to the varying template also tends to zero. Equality almost everywhere suffices, since each color is the closure of its interior.

Each reference template has trivial symmetry. To check this, on each line cancel oppositely directed coincident boundaries of the cells of one color. Record every point where the signed boundary multiplicity changes. This finite point set is intrinsic, since reversing orientation changes signs without moving the jumps. Measure squared distances to its mean. The checker finds three noncollinear points each with a unique distance. Every self-isometry fixes those three points.

Thus the limiting motions are exactly $I,S,R,SR$ where, for $z=e^{2\pi i/5}$,

$$
S(w)=\bar w,\qquad R(w)=z^2 w+(1-z^4)/4.
$$

For bounded cut count the [orientation theorem](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Orientations.md) gives a finite set of linear parts. These must eventually equal their limits. The [equal-turn theorem](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Mirrored.md) gives a pairing by a pentagon mirror. For the displayed linear parts it must pair $I$ with $S$ and $R$ with $SR$. Indeed for the other pairing the mirror phases would have to be both $z^2$ and $z^{-2}$. The [center bound](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Pentagram.md) now leaves finitely many centers, including all finite relabelings. Hence the full motions eventually equal their limits.

## Four copies of a short interval

Make a graph on the old cuts and the five sides. For the line test merge all nodes on a common line. Every exposed straight interval of the template has four images. Join their nodes in all pairs. This rule requires positive length, even at a crossing. Initially mark the five sides and the mirror. They must stay on their old lines. Indeed the mirror inside the pentagon is always a seam, since any color filling a disk centered there would overlap its distinct reflected partner.

For a sequence of new drawings pass to subsequences to fix the counts and take limits of all segments or all lines, respectively. Supporting lines meeting a compact pentagon have convergent subsequences. Include the five outside sides or their lines. We need two observations.

1. In the cut test a segment with a nontrivial limit lies along one old cut or one side. Each point of a limiting interior seam belongs to two distinct old colors, by closedness and Hausdorff convergence, passing to a subsequence of labels at that point. Along an open side interval there cannot be two colors on the outside boundary except at finitely many junctions. So an interior cut cannot have a positive-length limit on an outside side. Segments shrinking to points can be put aside.
2. Each old node receives at least one object in the limit. For cuts, the limiting segments cover each old seam. Otherwise a disk crossing it away from junctions would eventually have a single color. For lines the same disk argument uses convergence in area. A finite collection of transverse lines cannot cover any open interval. Each old side also receives the unchanged outside object.

Assign a new object to a node if its limit is a positive subsegment of that node, or its limit line is that node in the line test. If there are at most $d$ extra objects, at most $d$ nodes receive more than one. Call these nodes **split**. We consider $0\le d\le2$.

A mark on a node means that at least one assigned object lies **exactly on the old line** for all sufficiently large indices. A marked node that is not split can pass its mark to every neighbor. To see this, choose a point of the corresponding open boundary interval away from the finitely many junctions, limiting endpoints, collapsed segments and transverse limiting lines. The same exclusions may be made in all four images. The unique assigned object at the marked node has to span this point locally in the cut test. A small disk there meets no other boundary apart from the fixed line. The two incident colors must agree with the old ones by convergence. At an outside side use the one interior color. Thus a short fixed subinterval belongs to the boundary of the specified copy. The other three images lie on their exact old lines too. At each image some assigned object must cover an interval there, as claimed.

## How many nodes can lose their marks?

Split nodes occur in mirror pairs or are fixed individually by $S$. A split node can receive a mark but we do not transmit a mark through it. For a proposed set of split nodes, start at the outside and the mirror and propagate until no more nodes can be marked. In the cut test a side cannot split. In the line test we do allow an interior support to approach an outside line.

There is one extra rule if the mirror splits. The mirror itself is always present, and any other support tending to it must have a distinct reflected partner. A different reflection-invariant line would be perpendicular to it. In the cut test the whole mirror is a single cut. Thus splitting the mirror uses both extra objects.

In that case some other axial node is also marked. On an interval of the mirror a color occupies one of the two banks. Taking the corresponding boundary interval to a copy from the other turn pair gives a line in a different axial direction, fixed exactly by the known motions. The number of interval endpoints is bounded, so one can use intervals of length bounded below, passing to a subsequence. All objects apart from the two extra ones are already needed to cover the old nodes. Hence the additional line belongs to an old axial node. In every example in the table, all the axial nodes are reachable from the mirror in the original graph. We allow **any** one of them other than the mirror as the new starting node.

For example, the 168-cut graph has 119 cuts reachable from the sides and 49 from the mirror. For zero, one and two extra cuts, the largest numbers left unmarked are respectively $0,0,1$. On merging into lines the two groups have sizes 54 and 25. The corresponding worst cases are $0,0,2$. For 182 the groups have sizes 105 and 77, or 53 and 31 on merging. No nodes remain unmarked for zero or one extra object.

## Why a few missing marks do no harm

Let $U$ be the number of unmarked nodes. Choose one fixed-line object for each marked node. There are at most $U+d$ remaining objects. In particular there are at most $U+d$ distinct supports outside the finite set of old lines. This counts even collapsed cuts and lines with no old counterpart.

On the **new** supports, including the outside, join lines related by $S$, $R$ or $R^{-1}$. If $U+d<6$, every component has to meet an old line.

* All the old directions in these examples are parallel to a side or to a pentagon mirror. A different direction forces [at least sixteen lines](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Directions.md) outside those two families.
* A component disjoint from the old lines contains neither the outside nor the mirror. The [small component arguments](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Shore.md) exclude any such group of at most five side lines or at most five axial lines. These arguments use only the lines of that component. Any line that can supply one of the two colors along a seam is linked by the stated transformations and therefore already belongs to it. The local contradictions transport a nonempty bounded seam to itself by a nonzero translation.

Starting from the old lines, words in three fixed motions of bounded length now give **finitely many** possibilities for every support. Indeed a shortest path never repeats a line, and the total number of lines is bounded. Their arrangement has finitely many cells, so only finitely many drawings can occur, since every cell inside the pentagon has one color and taking closures recovers the tiles. A sequence from this finite list converging to the reference must eventually equal it. This contradicts our choice of different drawings.

The checker applies $U+d<6$ for each $d=0,1,2$ in order. In the 168-cut example even $d=2$ passes for both counts. In the 182-cut example $d=1$ passes for both. This proves the table. The two conclusions can be used simultaneously in a sufficiently small Hausdorff neighborhood, since no interior point away from the old boundaries can change color in the limit.

## Reproduce the check

Run from a checkout of <https://github.com/1337isnot1337/pentagon-dissection> using Python 3.10 or newer.

```sh
python3 -B exact/rigidity.py
python3 -B exact/test_rigidity.py
```

The [checker](https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/rigidity.py) uses exact coordinates. It reports the number of interior objects, the sizes of the outside group, mirror group and remainder, the three worst missing counts and the certified increase. It also reports the 185-cut drawing as a control. In that case 26 cuts on 23 interior lines are out of reach even without splits, so the argument above gives no increase.

OpenAI Codex developed the local test for the simplification problem proposed by Cinna Davis. The starting construction is from <https://github.com/dtq1997/polygon-dissection>. If you use these results, please credit OpenAI Codex and Cinna Davis and cite <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Rigidity.md>.
