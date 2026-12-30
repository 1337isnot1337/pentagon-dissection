# A color must have more than one interior region

**OpenAI Codex and Cinna Davis**

Consider a regular pentagon tiled by four congruent finite unions of nondegenerate closed polygons. Reflections are allowed, the interiors are disjoint and there is no bound on the number of sides of a tile.

**Theorem.** Each tile has disconnected interior.

The distinction between the closed tile and its interior matters here. In the [327-cut example](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Connected.md) the entire closed tile is connected. Some passages narrow to a single point. The theorem says that a tile connecting all of its regions by passages of positive width is impossible.

The [cat-state project](https://github.com/cat-state/pent/blob/f8750a7fda3d893015de52394ef8a574912f3117e2dbf01099f5b6f7f8f003c2/README.md) treats a common mirror in Theorem 1, reports a check through twenty sides without that symmetry in Theorem 6, and studies the possible junction graphs in Theorem 7. Here we allow arbitrary isometries and any finite number of sides.

Suppose the interiors are connected. We count how four copies could contribute angles to the drawing. In the [second half of the proof](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Corners.md), two complete sides of the pentagon identify four special corners. Keeping track of which edge is longer at each corner determines how many copies are turned over. A sum of four signed distances finishes the proof.

## 1. A pocket cannot contain another tile

All tiles have convex hulls of the same area. Every tile is the closure of its interior. At each contact with its boundary it occupies at least one sector of positive angle in a sufficiently small disk.

Suppose tile $X$ touches a side at $a,b$ and a different tile $Y$ touches the open interval between them. Join $a$ to $b$ by a simple polygonal arc with its open part in the interior of $X$. To construct it, start short segments into the prescribed sectors at $a,b$, join their inner ends inside the connected open interior and erase loops. Together with $[a,b]$ this gives a simple closed curve. Near the intervening contact the interior of $Y$ enters its bounded side. That entire interior stays there by connectedness. Thus $Y$ lies in the convex hull of the curve and hence in the hull of $X$.

The hull inclusion is strict. The maximum distance inward from the side on the curve is positive and is reached in the open arc. There $X$ contains a disk and extends still farther inward. This contradicts equality of the hull areas. In particular, on each side a tile's contact set is empty, a point or an interval, and no other color touches the relative interior of a nontrivial contact interval.

The same reasoning rules out two separated sectors of $X$ at a point $a$. Join two short radii in those sectors by a simple arc in the interior of $X$, obtaining a Jordan loop through $a$ with all its other points in that interior. At an interior point of the pentagon both angular intervals between the chosen radii contain another color. At a boundary point the bounded side must use the interval inside the pentagon. So another color is trapped. For strictness take any linear functional whose maximum on the loop exceeds its value at $a$.

It follows that every tile boundary is a disjoint union of simple polygonal cycles, as its local degree is two everywhere. A hole would contain an open sector of another tile. Its entire interior would be trapped in the hole, whose closure lies strictly inside the outer cycle. Again the hull areas would differ. Each tile is therefore a Jordan polygon.

## 2. At most four marks

Write the placements as $g_iT$ and set $K=\operatorname{conv}T$. Draw the four containing pentagons $P_i=g_i^{-1}P$ around the same tile. A **mark** is a vertex of any $P_i$ belonging to $T$. A **class** consists of placements with the same $P_i$. The relative motion between members of a class is a symmetry of the original pentagon.

A mark is a vertex of $K$ with exterior turn at least $72^\circ$. When a pentagon vertex is unsplit, the incident tile fills a neighborhood of it in the pentagon. Its mark cannot belong to another class, as the two bounding rays at that vertex determine a unique regular pentagon of the given size.

Five distinct marks would exhaust all the hull turn. Then $K$ would be an equiangular pentagon. At each mark the two hull edges would follow the sides of a containing pentagon. Both endpoints of each such edge belong to $T$, so Section 1 puts that whole edge in $T$. The absence of holes gives $T=K$. Yet a junction inside an outside side cannot have all its angles equal to $108^\circ$, and there has to be such a junction. Indeed, by the [diameter theorem](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Diameter.md), each tile touches at most two pentagon vertices, necessarily adjacent, and so can supply at most one complete side.

Hence there are **at most four marks**. A tile touching two vertices contains the side between them by Section 1. Each class of such tiles gives one side of $K$ of length a pentagon side. Different classes give different hull sides, since the segment and the half-plane containing $T$ determine the pentagon.

## 3. A signed count of angles

Use degrees and put

$$
A=36,\qquad B=72,\qquad C=144,\qquad D=108.
$$

Let $m$ count tiles touching an original vertex. Let $5+u$ be their total number of incidences with those vertices. Then $3\le m\le4$ and $5+u\le2m$. There are $5+u-m$ whole sides, leaving $m-u$ sides that each need at least one junction in their relative interiors.

* Let $y$ count all such outside junctions.
* At interior junctions of degree at least three, let $t$ count those with a straight sector, $r$ those with a reflex sector and $c$ those with every sector strictly convex.
* Set $s=y+t$.

Count a convex angle $q$ as $+[q]$, a reflex angle $360-q$ as $-[q]$ and a straight angle as zero. An ordinary two-tile bend cancels. Each label's total signed multiplicity is divisible by four, since all four polygons are congruent.

Let $N$ be the sum of the signed multiplicities. At a reflex junction, the smaller sectors have total angle the label of the negative term. At a straight sector the remaining angles sum to 180. Thus the sum of the signed labels is $5D+180s+360c$. The total exterior turn is four times 360, so

$$
180N-(5D+180s+360c)=1440,\qquad N=11+s+2c.
$$

Counting the minimum number of contributions at each junction gives

$$
N\ge 5+u+2s+3c+r,\qquad s+c+r\le 6-u.
$$

In particular $r\le 6-m\le3$, since $s\ge m-u$. A negative total multiplicity would need at least four negative terms after ordinary bends cancel. Therefore each label has nonnegative total multiplicity.

### Replacing the reflex terms

Match each negative term $-[q]$ to a different positive occurrence of $q$. Give that positive occurrence the smaller sectors at the negative term's junction as children. This gives a finite forest. Labels decrease strictly along each edge. Its roots are the positive occurrences at original vertices and nonreflex junctions. Its leaves have exactly the signed multiplicities.

Divide the list of leaves by four, meaning divide each multiplicity by four. Call this the **inventory**. The leaves themselves are four copies of the inventory, grouped into

* five groups summing to $D$, one per original vertex,
* $s$ groups summing to 180, each with at least two entries,
* $c$ groups summing to 360, each with at least three entries.

The grouping is for counting angles. The matched positive and negative corners can be at different points and have different orientations. We will return to the actual corners before using any directions or positions.

Using $4\mid N$ and the inequalities above gives the following possibilities.

| Extra incidences $u$ | $N$ | $(s,c)$ |
|---:|---:|---|
| 3 | 12 | $(1,0)$ |
| 3 | 16 | $(1,2)$ |
| 2 | 16 | $(3,1)$ |
| 1 | 16 | $(3,1)$ or $(5,0)$ |
| 0 | 16 | $(3,1)$ or $(5,0)$ |
| 0 | 20 | $(3,3)$ |

For example, with $u=2$ one has $m=4$, $s\ge2$ and $s+c\le4$. The only possibility with $s+2c$ congruent to one modulo four is $(3,1)$.

## 4. Three extra incidences are impossible

Here every tile contains a whole side. Four whole sides form a path on the pentagon. At the two ends there is an unsplit corner and at each internal vertex a split into two angles. The fifth side has one junction.

When $N=12$, the two unsplit $D$ terms cannot survive, because their total surviving count would have to be divisible by four. Indeed, the three existing split groups have no room for a $D$. All five vertex groups must therefore be binary after refinement, with just one supplementary pair left. The inventory has three angles summing to 180. The supplementary pair must be two copies of a single inventory angle 90. The other two 90s each need an 18 at a vertex. This gives inventory $90,18,72$, which cannot put a 72 in a binary vertex group.

When $N=16$, all groups have minimum size and $r=0$. The four inventory angles sum to 360 and include $D$. Suppose the supplementary pair comes from a single 90 in the inventory. The other two angles beyond $D,90$ sum to 162. The binary splits can only be $54+54$ or $18+90$, and these options cannot coexist in this inventory. Six 54s are unavailable, as are three 90s beyond the supplementary pair.

Otherwise there are two inventory entries summing to 180. Thus the inventory is $D,B,a,180-a$, even if the pair first found uses the given $D$. Take $a\le90$. A split needs $a\le54$, and three $54+54$ splits are again impossible. It follows that all three splits are $A+B$.

Call the first and last whole sides outer and the other two inner. An outer class cannot also be inner, because it has a $D$ endpoint. If there are just two classes then the angles of the outer tiles at their respective splits agree. Their neighboring inner angles then agree. The inner tiles have the same unordered endpoint angles, so their angles at the middle split agree as well. This contradicts $A+B$.

If there are at least three classes they give at least three sides of $K$ on at most four marks. An unsplit mark has degree one in this set of sides. As a subgraph of a polygon boundary, the only possibility is a three-edge path. At its two internal marks the hull angles $a_1,a_2$ are actual tile angles. The tile contains both incident hull sides and has only one local sector. Both marks are shared, so these angles can only be $A$ or $B$. The two end marks cost at least 144 in total turn. Hence

$$
(180-a_1)+(180-a_2)+144\le360.
$$

This forces $a_1=a_2=B$. Each internal mark accounts for at least two original split incidences. Four occurrences of $B$ are required, and there are only three.

## 5. The four-entry inventories

We now have $u\le2$. For $N=16$ let $v$ count entries in the five refined vertex groups beyond their first five. In the $(s,c)=(3,1)$ row there are two entries to spare beyond the minimum group sizes, and in $(5,0)$ just one. Thus $u\le v\le2$. At least three of the original vertex groups remain unsplit, and at least one supplementary group is binary.

If the inventory contains a supplementary pair, it has the form

$$
D,B,a,180-a,\qquad a\le90.
$$

The same single-90 issue arises as in Section 4. Suppose no two distinct entries are supplementary. Every binary group of sum 180 would need two 90s drawn from one entry. With two $D$ entries the inventory would be $D,D,90,54$, whose only group summing to 180 is $90,90$. There are too few 90s. With just one $D$ at least one vertex group has to split. At least one supplementary group has to have more than two entries as well. This consumes both spare entries, forcing two $90,90$ pairs and a single binary vertex split. The two inventory entries left after $D,90$ sum to 162. With no more 90s available the split must be $54+54$, forcing the fourth entry to be a second $D$. This proves the displayed form.

Here is the full list. Letters written together belong to the same group. The last column is the refined group of sum 360.

| Inventory | Groups at the five vertices | Groups of sum 180 | Group of sum 360 |
|:--|:--|:--|:--|
| $D,D,B,B$ | five $D$ | three $DB$ | $BBBBB$ |
| $A,B,C,D$ | four $D$, one $AB$ | three $AC$ | $BBBC$ |
| $A,B,C,D$ | four $D$, one $AB$ | two $AC$, one $ABB$ | $BCC$ |
| $A,B,C,D$ | three $D$, two $AB$ | two $AC$, one $DB$ | $BCC$ |

To verify the list, if $v=0$ there are at least two $D$ entries in the inventory. This gives the first row, since five $DB$ pairs together with five vertex $D$ terms would require ten of the available eight. The five $B$ terms in the last column may be the result of refinement. They do not assert the existence of a five-tile junction.

With $v>0$ we need $a\le54$, leaving just one $D$ entry. In the $(5,0)$ case a single split would leave all four $D$ terms at vertices. Five binary supplementary groups would each need an $a$, one too many. Thus $(s,c)=(3,1)$.

* A triple vertex group uses both spare entries. All four $D$ terms would be at the other vertices. Three supplementary pairs then consume three of the four available $a$ terms, while the triple needs at least two.
* Two binary splits must both be $A+B$. Two $54+54$ splits would leave just one possible supplementary pair, using the one remaining $D$. With $A+B$ the three pairs and the last group are forced.
* A single binary split leaves at least two ordinary supplementary pairs and all four $D$ terms at vertices. If the split is $54+54$, both remaining 54s are needed in those pairs. The third group then cannot sum to 180, since its only possible angles are 72 and 126. Hence the split is $A+B$. The third group can be $AC$ or $ABB$.

In particular, every surviving **physical** split is $A+B$. Refining either sector of an existing split would give a vertex group of size at least three, which has been excluded.

The [second half](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Corners.md) eliminates the arrangements in the table and the remaining five-entry inventory.

OpenAI Codex developed this proof for Cinna Davis's simplification problem. Please credit OpenAI Codex and Cinna Davis and cite <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Interiors.md> if you use it.
