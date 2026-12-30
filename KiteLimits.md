# What the seven-patch exchange can achieve

**OpenAI Codex and Cinna Davis**

Keep the four motions and the part of the [starting tile](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Kite.md) outside the fourteen windows in that construction. Inside the windows allow **any finite polygonal replacement** that gives a tiling, including holes and disconnected pieces. We take the closure of the occupied open polygons.

* Every such replacement leaves at least **26 interior regions per color**, at least **eight** of them smaller than $1/400$ of the pentagon.
* Exactly 26 regions occur precisely when one simple polygonal arc cuts across the source window as described below. In that case the entire dissection needs at least **255 straight cuts**. Equality requires a straight chord.
* The [saved example](https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/Kite26.json) attains all three bounds together.

Changing the tile outside these windows leaves this problem open. For example, a solution with 25 regions would have to make such a change or use different motions.

## Why one shape determines all fourteen windows

Use the quadrilateral $ABCD$ and maps in [the construction](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Kite.md). Number its seven maps $U_i$ from 0 to 6. Write $O_i=U_i$ for the original windows and $N_i=U_iS$ for the reflected windows. Use these names also for their images of the quadrilateral. The exterior $X$ is the tile left after removing all seven original windows.

The four copies of $X$ leave 28 physical windows with disjoint interiors. In each of them exactly two template windows can supply material, one original and one reflected. The two maps from the source quadrilateral to that physical window agree point by point. This follows from the permutation of the 28 maps in the construction.

Take any point of the source off the finitely many pulled-back boundaries. Every adjacent pair in the following cycle must supply this point exactly once.

~~~text
O0 N0 O1 N6 O2 N5 O3 N4 O4 N3 O5 N2 O6 N1 O0
~~~

Thus the seven original windows must all retain the same portion $F$. All seven reflected windows must receive its complement $E$. Taking closures gives the indicated polygonal sets. Conversely any such choice covers exactly the prescribed physical windows.

## Counting regions

Two pieces join along an interval of positive length. A single common point cannot join open regions. One way to see that this criterion suffices is to subdivide the polygons into convex cells. An interior path can be perturbed within the open set to avoid the finitely many subdivision vertices. Each change of cell then crosses an open edge.

The exterior $X$ has 29 interior regions. Thirteen touch a window along an interval. Give them the letters $a$ through $m$. Each entry in the table denotes contact across the **whole** indicated side of that window. A blank means no interval contact. No two of these fourteen template windows touch along an interval.

| Window | AB | BC | CD | DA |
|:---|:---:|:---:|:---:|:---:|
| $O_0$ | a | | | |
| $O_1$ | b | | | b |
| $O_2$ | c | | | c |
| $O_3$ | d | | | |
| $O_4$ | e | | | e |
| $O_5$ | | f | | g |
| $O_6$ | c | c | h | |
| $N_0$ | | e | i | |
| $N_1$ | | | | j |
| $N_2$ | | | | |
| $N_3$ | | | k | |
| $N_4$ | | l | m | |
| $N_5$ | | | m | |
| $N_6$ | | c | h | |

Even filling every window can join at most four pairs of exterior regions, namely $fg$, $ei$, $lm$ and $ch$. Let $k$ count the components of the interior of $E$. The copy in $N_2$ gives $k$ isolated regions. Hence the number of regions per color satisfies

$$
R\ge 29-4+k=25+k.
$$

The empty and full exchanges each have 27 regions and ten tiny ones. Every other choice has $k\ge1$, proving $R\ge26$.

For a proper nonempty exchange, artificially identify all pieces inside each window and include every possible contact from the table. The result has 26 groups and agrees exactly with the grouping for an interior chord. Every actual region belongs to just one group. A group smaller than $1/400$ of the pentagon therefore contains at least one tiny region.

Let $a$ be the area of $E$ divided by the area of the pentagon. Each group has an area affine in $a$, since it contains whole copies of $F$ and $E$ along with fixed exterior regions. The [area calculation](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Kite.md) gives eight tiny groups when

$$
\frac{31}{400}-\frac{\tau}{8}\le a\le
\frac{183}{800}-\frac{59\tau}{160}.
$$

There are nine at all other proper areas. This proves the lower bound of eight for arbitrary exchanges. If $R=26$, every group is a single region, so the same interval characterizes equality in the tiny count.

## Why equality forces one arc

Suppose $R=26$. All four joins are necessary, $E$ has connected interior, and no window component can be isolated apart from the one in $N_2$. Read four rows of the table.

1. In $O_0$, every component of $F$ must reach $AB$ along an interval.
2. In $O_5$, a single component of $F$ must reach both $BC$ and $DA$ to join $f$ and $g$.
3. In $N_0$, $E$ must reach both $BC$ and $CD$.
4. In $N_1$, $E$ must reach $DA$.

Join two of the intervals in step 2 by a simple arc through the interior of that component of $F$. The arc separates $AB$ from $CD$. The connected interior of $E$ lies on the $CD$ side. Thus the open region between the arc and $AB$ is retained and belongs to the component containing the arc. Step 1 now forces the interior of $F$ to be connected too.

Take the internal interface $\Gamma$ of the two sets, with its limiting endpoints. Split it at all vertices, intersections and contacts with the boundary. Let $c_0$ count its components disjoint from the boundary. The planar graph formed by $\Gamma$ and the quadrilateral boundary has two inside faces and one outside face. Euler's formula gives

$$
1=c_0+\frac12\sum_{v\text{ inside}}(\deg_\Gamma v-2)
       +\frac12\sum_{v\text{ on boundary}}\deg_\Gamma v.
$$

Each interior degree is even and at least two, since the states alternate around the vertex. Each of the open sides $BC$ and $DA$ has intervals of both states. Each therefore contributes at least one boundary incidence. These two incidences already use the whole right side. There is no separate loop, no branch point and no other boundary contact.

The interface is a single simple polygonal arc from the open side $BC$ to the open side $DA$, with $CD$ on the exchanged side. **Only its two endpoints touch the boundary.** Conversely any such arc gives the four joins and just one isolated region, by the table.

## How many straight cuts?

Write $b$ for the number of maximal straight portions of this arc. Count the 28 physical windows in the order of the construction, starting at 1. Each contains one copy of the arc. Its two sides have different owners. The checker verifies the following facts using exact coordinates.

* No physical window corner or endpoint of an exposed straight part of any copy of $X$ is in an open moving side $BC$ or $DA$.
* The only shared interval involving any such side is the entire $BC$ of windows 11 and 12. These two windows are reflections across that side. Their two sets of possible owners are disjoint.

Why is it enough to test endpoints? On each supporting line the signed boundary count gives the difference in occupancy between the two sides. The checker records every change of that count for each copy of $X$ separately. A transverse boundary ray hitting an open moving side would have to stop there, since its continuation enters a window. This gives a recorded endpoint even if several rays meet there. Another window can touch the open side only at a corner or along a common interval, by disjointness of interiors.

Thus on an ordinary moving side the exterior owner is constant. As the arc endpoint moves through the open side, it changes only the position where one boundary interval ends and the next begins. Both intervals keep positive length. Whether each is a seam stays fixed, as do all continuations at the corners. The shared side stays a seam throughout. Consequently the number of straight runs outside the window interiors stays fixed.

No transverse exterior seam can continue into an arc at its endpoint. The two copies on the shared side can continue into each other exactly when the arc starts perpendicular to $BC$. Let $\epsilon=1$ in that case and zero otherwise. A straight chord cannot have that property. For every $P$ on $BC$ and $Q$ on $DA$,

$$
(Q-P)\cdot(B-C)>0.
$$

The checker tests the four extreme pairs, which suffice by linearity. The saved chord has 255 cuts, of which 28 are the chords themselves. Hence every exchange with 26 regions has

$$
\boxed{227+28b-\epsilon\text{ straight cuts}.}
$$

The minimum is 255. Even one bend raises the count to at least 282. The [length calculation](https://github.com/1337isnot1337/pentagon-dissection/blob/main/KiteLength.md) gives the sharp tradeoff between the number of bends and total seam length at 26 regions and eight tiny ones.

## Replay

Run the following in a checkout of <https://github.com/1337isnot1337/pentagon-dissection> with Python 3.10 or later.

~~~sh
python3 -B exact/kite.py
~~~

The [checker](https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/kite.py) recovers the exterior by convex subtraction. It checks the map permutation, contact table, possible mergers, critical areas and reference chord, using arithmetic in $\mathbb Q(\sqrt5)$.

OpenAI Codex developed this proof for Cinna Davis's simplification problem. Please credit OpenAI Codex and Cinna Davis and cite <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/KiteLimits.md> if you use it.
