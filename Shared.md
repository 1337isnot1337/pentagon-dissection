# Two of the tiles are related by a symmetry of the pentagon

**OpenAI Codex and Cinna Davis**

**Theorem.** Let $g_1T,\ldots,g_4T$ tile a regular pentagon $P$ with disjoint interiors. Each $g_i$ is a plane isometry and $T$ is a finite union of nondegenerate closed polygons. For some two different indices,

$$
g_j g_i^{-1}P=P.
$$

Thus one color goes to another either by reflection across an axis of the pentagon or by a turn of 72° or 144° in either direction about its center. This holds for every number of cuts. The theorem concerns one pair. It does not say that the whole picture has a symmetry.

## Bring the four pentagons back to the same tile

Use side length one. Set $K=\operatorname{conv}(T)$ and $P_i=g_i^{-1}P$. We have $K\subseteq P_i$ for all four indices. Two of the $P_i$ being identical is exactly the desired conclusion. **Suppose they are all different.**

Whenever a tile contains a pentagon vertex, mark the corresponding point of $T$ in this common frame. It is a vertex of $P_i$ and an extreme point of $K$. The angle of $K$ there is at most 108°, so each distinct mark costs at least 72° of exterior turn. There are at most five distinct marks.

A pentagon vertex is *unsplit* if just one tile contains it. That tile fills a neighborhood of the vertex inside $P$, since the other three tiles are closed. Its mark has the full 108° angle in $K$. Two different pentagons $P_i$ and $P_j$ cannot share such a mark. They would have the same corner and the same two bounding rays, determining the entire unit regular pentagon. In fact any mark shared by two placements costs **strictly more** than 72° of exterior turn.

We use two facts proved at <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Diameter.md>. A tile cannot contain both ends of a diagonal, and at least two pentagon vertices are unsplit. In particular, a tile contains at most two vertices, which must be adjacent if there are two. In that case the segment joining their marks is a whole unit side of $K$. Indeed it lies on a supporting side of $P_i$, which ends at the two marks. Different placements give different unit sides because the side and its inward half-plane determine $P_i$.

## If any pentagon vertex is split

There are more than five incidences between tiles and vertices. Some mark is repeated. Its strict turn bound leaves room for **at most four distinct marks**.

* **One split vertex.** The four unsplit vertices already use four marks. The split vertex needs another.
* **Two split vertices.** Three marks belong to unsplit vertices. All incidences at the split vertices must use the only remaining mark $x$. There are at least four such incidences and each placement can send $x$ to just one vertex. So all four placements use $x$. The three unsplit marks now each require a unit side of $K$ ending at $x$. A polygon has only two sides there.
* **Three split vertices.** At least eight incidences are needed, so each tile contains two vertices. Four distinct unit sides would have all their ends among at most four marks. They must form a cycle, since the degree at each mark is at most two. At an unsplit mark two unit sides then meet at 108°. Their far ends are a pentagon diagonal apart, impossible because they are points of $T$.

## If all five vertices are unsplit

Now the five distinct marks exhaust the exterior turn. $K$ is a pentagon with all angles 108°, and $T$ fills a neighborhood of every vertex inside $K$. All sides of $K$ have length at most one. At each vertex a containing $P_i$ fits the two incident rays exactly.

Call a placement **active** if it covers an original vertex of $P$. Each active $P_i$ has the same set of outward side normals as $K$, since the normals agree at one corner and advance by 72°. There are either four active placements with vertex counts $2,1,1,1$ or three with counts $2,2,1$.

A side of $K$ has length one precisely when its two ends belong to the same placement. For the forward implication, the pentagon aligned at one end must also have a vertex at the other. That point is in $T$, so the placement covers the other vertex as well. Consequently $K$ has either four or three **short** sides, of lengths $1-d_U$ with $d_U>0$.

![An equiangular hull inside three unit pentagons, and the displacement of a 108-degree mark between two short sides.](https://raw.githubusercontent.com/1337isnot1337/pentagon-dissection/main/figures/Shared.png)

### Which sides can contribute?

Each short side $U$ of $K$ occurs twice on the outside of the drawing, once anchored at each end by its active placement. Here an occurrence refers to the whole supporting side of the hull. The tile itself may have gaps along it.

To see that these are all the active contacts, fix $U$. The two $P_i$ at its ends are translates of one another along the line of $U$. Their sides on the line of $U$ are the two possible extreme positions of a unit interval containing $U$. Any aligned pentagon touching $U$ strictly between these positions has all its other supporting lines strictly clear of $K$. Indeed its support numbers are strict convex combinations of the two end values in every other normal direction, because no other side is parallel to $U$. It cannot be active. A unit side has only one possible position.

Thus on a side of $P$ whose ends belong to different tiles, the two active occurrences come from short sides of $K$, one at each end. If both ends belong to one tile, there is just the corresponding unit side. A fourth, inactive placement, if present, can have at most **one** contact along a positive length of a side. Such a contact would align the normals, and the placement would be strictly between the two extreme positions just considered.

An unaligned inactive placement might touch several sides at isolated points. None can land on a pentagon vertex, since that would be a vertex of its hull and hence a point of the tile, making the placement active. Each such contact is at a vertex of its hull, with the full 108° wedge of the tile there. We account for these contacts below.

## A mark that has to move right

Lay a side horizontally with the inside above it. At each point along it inspect the inward ray making an angle of 108° with the positive horizontal direction. Record $+1$ if moving from left to right across that ray just inside the side enters the tile, $-1$ if it leaves, and zero otherwise. Equivalently compare the two adjacent angular sectors, taking the right indicator minus the left indicator. Write $J_U$ for this finitely supported list of numbers on a side $U$ of $K$, measured from its chosen starting end and extended by zero elsewhere.

The lists add under tiling since the indicators add in the open sectors. For the whole pentagon the only nonzero entry is $+1$ at the left end. At a point contact of an unaligned placement the two bounding rays lie strictly between 0° and 180° and are 108° apart. Neither ray can be at 108° or 72°. The contact contributes zero to either test.

We can choose either way of reading a side, always placing its interior above it. Once the starting endpoint, the direction towards the other endpoint and the interior half-plane have been matched, both readings give the same test even for a reflected placement.

Make a graph with one vertex for every short side of $K$. Join two whenever their occurrences are anchored at opposite ends of the same side of $P$. Each vertex has degree two, one incidence per endpoint. Loops and parallel edges are allowed. The graph is a union of cycles.

Consider a cycle in which no side of $P$ has an extra positive-length occurrence. Direct the cycle and orient each short side from the endpoint used on entering its vertex to the endpoint used on leaving it. For a step $U\to V$, read the side of $P$ from the end belonging to $V$ toward the end belonging to $U$. Both short sides now point forward. $V$ starts at zero and $U$ starts at $d_U$. Thus at every real $x$,

$$
J_V(x)+J_U(x-d_U)=\mathbf 1_{x=0}.
$$

Start with $J_U(0)=1$, since the left corner is full. A nonzero entry at $t\ge0$ forces the opposite entry on the next side at $t+d_U$. The position increases by at least the smallest positive deficit on every step. In finitely many steps it exceeds one. All lists vanish there, a contradiction.

## Can an extra interval stop the argument?

Only the three-active case has a spare placement. If it contributes along a side with a single active tile, all cycles of short sides still give the preceding contradiction. Otherwise its one extra occurrence breaks one cycle. There can be no other cycle, so deleting that link leaves a path through the three short sides. Name them $A,B,C$ in path order. The removed link has occurrences of $A,C$ and one further short side $D\in\lbrace A,B,C\rbrace$.

Use two quantities for a side $U$ of $K$.

* $L_U$ is the length of $T$ on the side. It is positive since both ends have full neighborhoods.
* $H_U$ is the sum of its 108° entries minus the sum of its 72° entries, with the latter defined by the same crossing rule. It is an integer since a finite union of polygons has only finitely many jumps. Reading the side backwards exchanges the two angles and negates both lists, so $H_U$ is unchanged.

Both quantities add along an outside side. Intervals of different tiles on the boundary cannot overlap in positive length, since away from their finitely many vertices both tiles would fill the same inward half-disk. For the whole side of $P$ the values are $L=1$ and $H=2$, the latter from $+1$ on the left and $-1$ on the right.

For either quantity $X$, with corresponding total $b$, we therefore have

$$
X_A+X_B=b,\qquad X_B+X_C=b,\qquad X_A+X_C+X_D=b.
$$

In particular $X_A=X_C$. If $D=B$, the length equations force $L_A=0$. If $D=A$ or $D=C$, the integer equations give $3H_A=2$. Every case is impossible.

This proves that two pulled-back pentagons coincide, as claimed. The two placements are distinct because their images have nonempty, disjoint interiors. Their relative isometry is therefore one of the nine nonidentity symmetries of $P$.

In a search we may make the first tile the reference, rotate the entire drawing by a pentagon symmetry and exchange the two tiles if needed. This leaves just **three choices for the second placement**. With $z=\exp(2\pi i/5)$ and a vertex at 1, these are $x\mapsto \bar x$, $x\mapsto zx$ and $x\mapsto z^2x$.

OpenAI Codex derived the proof and drew the figure. If you use this result, please credit OpenAI Codex and Cinna Davis and cite <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Shared.md>.
