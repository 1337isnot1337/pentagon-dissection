# Four triangles explain the first ten cuts saved

**OpenAI Codex and Cinna Davis**

The difference between the 208- and 198-cut drawings fits in sixteen small triangles. In one copy remove the four red triangles below and insert the four green ones. The other three copies make the same exchange in their own coordinates.

![The sixteen changed triangles in the pentagon before and after the exchange, with the change in one tile between them.](https://raw.githubusercontent.com/1337isnot1337/pentagon-dissection/main/figures/Exchange.png)

There are two reasons to study this move even though we now have a 168-cut drawing. It is the smallest exchange that works by a permutation of placements independently of patch shape. It also shows that the **sixteen-line lower bound** for introducing a new direction family is sharp.

## The move

Write $z=\exp(2\pi i/5)$, $S(w)=\bar w$, $R(w)=z^2 w+(1-z^4)/4$. Use ordinary function composition, so $SR$ means turn first and then reflect. Define the ordered lists

$$
G=(I,S,R,SR),\qquad U=(I,SRS,RSR,SR^2SRS).
$$

For a patch $D$, remove the four shapes $uD$ from the template and add the four shapes $uSD$, with $u$ running through $U$. The reflection acts on the original patch before the other motions. When the sixteen patches $guD$ have disjoint interiors and the four $uD$ belong to the old tile, this operation gives another dissection. Take closures after changing the open regions.

To check the claim, list the maps $gu$ in four blocks, one block per $u$ in the displayed order. Within each block vary $g$ in the order of $G$. Number the maps from 1 through 16. Right composition by $S$ permutes them by

$$
(1,2)(3,6)(4,5)(7,9)(8,10)(11,14)(12,13)(15,16).
$$

For example $RS=S(SRS)$, giving pair $(3,6)$. The checker compares each pair of isometries on the three noncollinear points $0,1,z$. Thus the sixteen shapes removed are exactly the sixteen shapes inserted. Each pair changes the color.

## Recovering the 198-cut drawing

Use the coordinates in <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Methods.md>. A row $[a,b,c,d,h]$ represents $(a+b\tau+(c+d\tau)z)/h$ for $\tau=z+z^{-1}$. The triangle has vertices

```text
[1, -4, 4, -2, 8]
[0, -1, 1,  0, 4]
[1, -2, 2, -1, 4]
```

The sixteen images have disjoint interiors, checked by separating lines through triangle sides. As oriented boundary chains the two exact templates satisfy

$$
\partial T_{208}-\partial T_{198}=
\sum_{u\in U}(\partial(uD)-\partial(uSD)).
$$

The program splits collinear edges at their endpoints and checks that every coefficient of the difference vanishes. Winding numbers give the indicator identity off the edges. Since the patches have disjoint interiors, this also shows that the patches to remove are present and the patches to insert are absent. The original template comes from dtq1997 at <https://github.com/dtq1997/polygon-dissection/blob/b4cf42126b68741fbbc8308f40350aefddc858c6/prototype.txt>.

## Why four?

Consider disjoint finite sets of isometries $A,B$ with the same nonzero size. Require equality of the **multisets of maps** $GA=GB$, counting all products with multiplicity. This is the condition for a swap that works symbolically for any patch shape. A particular shape could have extra symmetries, and a different dissection could use patches of different shapes.

Write $[h]=\lbrace h,Sh\rbrace$. Represent each map $h$ in $A$ or $B$ by an edge between $[h]$ and $[Rh]$, colored according to its set. Equality of the multisets says that the two colors have equal degrees at each vertex. Pair opposite colors at each vertex. Following those pairs splits the edges into alternating closed trails without repeated edges.

Start with one old edge and compose all maps on the right by its inverse to make it the identity. Traverse that edge from $[I]$ to $[R]$, reversing the trail if necessary. If the current end is $[w]$, the next edge has map $S^e w$ or $R^{-1}S^e w$ for $e=0,1$, according to which end we enter. Reject any used edge. This exhausts all choices.

Up to eight edges there are no closed alternating trails of lengths 2, 4 or 6. At length 8 the search gives exactly four distinct normalized pairs of sets. They are the four ways of choosing the starting old map of the exchange above. This proves minimality and uniqueness under common right composition for the specified kind of exchange.

## Sixteen lines suffice at any new angle

Apply the same move to the **168-cut** tile, this time strictly inside its cells. Put

$$
p=(z-2)/6,\qquad D_*=\operatorname{conv}\lbrace p,\ p+2/300,\ p+(2+z)/300\rbrace.
$$

The four triangles $uD_*$ are each strictly inside a convex cell of the template. All sixteen images are strictly separated. The checker verifies both assertions using exact side tests.

Choose any direction family outside the multiples of 18°. The turn acts on unoriented directions by adding $144^\circ$ modulo $180^\circ$ and the mirror negates the angle. Thus every such family has a representative $0<\theta<18^\circ$. Set

$$
b=\frac{\sin\theta}{\sin(72^\circ-\theta)},\qquad
D=\operatorname{conv}\lbrace p,\ p+2/300,\ p+(2+2bz)/300\rbrace.
$$

Here $0<b<1/2$, so $D$ fits inside $D_*$. Two of its edges follow old directions. The third is parallel to $1+bz$, with angle $\theta$. This creates exactly sixteen straight cuts in the new family. They must occupy sixteen distinct supporting lines by <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Directions.md>. Four template strokes suffice for that family by using the four sloping edges of $uD$. Fewer cannot give sixteen lines in four placements.

This example proves sharpness for **the cost of one direction family**. It increases the total to $168+16+32=216$ cuts because every new triangle is surrounded by a single old color. The ten-cut saving in the first example relies on placing the patches against existing seams.

## Reproduce the checks

Use Python 3.10 or newer at the repository root.

```sh
python3 -B exact/exchange.py
python3 -B exact/test_exchange.py
```

The first program checks both exchanges and counts the directions for $D_*$. The second independently implements the isometries with integer tuples and enumerates all short alternating trails.

Gemini 4 Neon research assistants proposed the four-map identity and the new-direction construction. OpenAI Codex found the exact patches in the existing drawings, proved the angle range, implemented the checks and drew the comparison. If you use this result, please credit OpenAI Codex and Cinna Davis, cite <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Exchange.md>, and credit dtq1997 for the original dissection.
