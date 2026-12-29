# Five interior components are necessary

**OpenAI Codex and Cinna Davis**

**Theorem.** Let $z=\exp(2\pi i/5)$, let $P$ be the pentagon with vertices $1,z,z^2,z^3,z^4$, and put $S(w)=\bar w$, $R(w)=z^2w+(1-z^4)/4$. Suppose $T$ is a finite union of nondegenerate closed polygons and $T,ST,RT,SRT$ cover $P$ with pairwise disjoint interiors. Then the interior of each color has **at least five connected components**.

The lines and vertices of the drawing are arbitrary. Regions that touch only at a point still count separately. A different proof using Euler's formula gives a stronger bound of seven at <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Euler.md>.

## Fold into pairs

Work in $H=\operatorname{int}(P)\cap\lbrace \operatorname{Im}w>0\rbrace$, the right half of the picture. Every connected component of the interior of $T$ stays on one side of the mirror, and its rotated copy also stays on one side. Otherwise the component or its rotated copy would overlap its reflection. Fold both into $H$ by reflecting any member on the left.

Each component thus gives a pair of connected open regions. They are disjoint and their union over all pairs is dense in $H$. The first region of a pair is denoted by a lowercase letter and its partner by the corresponding capital letter. When a letter occurs more than once, give each pair its own index.

| Signs of the two imaginary parts | First | Partner | Map from first to partner |
|:--|:--|:--|:--|
| $++$ | a | A | $R$ |
| $-+$ | b | B | $RS$ |
| $+-$ | c | C | $SR$ |
| $--$ | d | D | $SRS$ |

Write $f_L$ for the map from a region $L$ to its partner, using the inverse for a capital letter. Each region lies in the convex polygon $H\cap f_L^{-1}(H)$. The first three rows must occur by <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Bounds.md>.

## The boundary order test

Two disjoint connected open regions cannot reach the boundary of a disk in the alternating order $L,M,L,M$. Joining the two contacts of each region inside it would produce two disjoint paths between alternating endpoints. A simple arc between one pair separates the other pair by the Jordan curve theorem. We use this obstruction with two details that make it stronger.

**Several contacts can occupy the same boundary point.** Probe $p$ along a short curve

$$
p+\varepsilon U_k+(-1)^s\varepsilon^2 U_{k+5},\qquad s\in\lbrace 0,1\rbrace,
$$

where indices are modulo 20 and

$$
U_{4j}=z^j,\qquad U_{5+4j}=(z-\bar z)z^j,\qquad U_{k+10}=-U_k.
$$

The direction of $U_k$ is $18^\circ k$. At each line of the drawing, the signed side test is a polynomial of degree at most two in $\varepsilon$. At least one of the last two coefficients is nonzero. Thus each of the finitely many probe curves, including their images, eventually avoids the edges and stays in one region or outside $H$. We always mean this final part as $\varepsilon$ decreases to zero. No decision about who owns a vertex is needed.

For probes based on the boundary, travel counterclockwise around $H$ in complex coordinates. At each common base, detour around a tiny disk cut out of $H$. The order along this detour is **clockwise** from the ray back along the previous edge to the ray along the next edge. With the same initial direction the probe with $s=0$ comes first. Distinct probes at one base have distinct intersections with a sufficiently small circle.

To justify the detour, first join fixed interior points of the two relevant tails in each open region by a polygonal path. The paths are compact and miss every boundary base. Now take pairwise disjoint disks so small that they miss the paths and all tails at other bases. Every tail meets its own small circle once, since its distance from its base increases strictly with $\varepsilon$. Follow the tails to the circles. The trimmed region is still a disk with the indicated cyclic order. The two connections remain disjoint, so alternation is impossible even for contacts at the same base.

**A contact can be forced by an interior observation.** Fix one component $L$. Pull back the four defining inequalities of $H$ through $f_L$. The open half-plane violating any one of these inequalities, intersected with $H$, is convex and misses $L$. If a different component $M$ meets that open set, adjoin the entire set to $M$ for the comparison with $L$. The enlarged region stays open, connected and disjoint from $L$. Do this for every such half-plane that $M$ meets.

Thus if a probe of $M$ and a boundary probe both strictly violate the same inequality for $L$, we may count the latter as a contact of the enlarged $M$ when testing against $L$. This uses only the two regions in the comparison. Enlargements for different comparisons need not be disjoint from each other.

## A six-site example

Suppose d is absent and b and c each have one component. There can be any number of a components. The six probes in case `2110` of the certificate have nine distinct boundary positions when their possible partners are included. Number them in boundary order. Only six positions need a choice.

| Position | 1 | 3 | 5 | 6 | 7 | 9 |
|:--|:--|:--|:--|:--|:--|:--|
| Allowed roles | B | a, B, C | B, c | B, c | c | c |

The forced choices give the pairs $1\to8$, $7\to4$ and $9\to2$. Thus 8 is b and both 4 and 2 are C.

![The nine contacts and three forbidden alternations. Dashed circles indicate contacts obtained by extending a region into a half-plane.](https://raw.githubusercontent.com/1337isnot1337/pentagon-dissection/main/figures/Boundary-order.png)

1. Position 3 cannot be C, which would pair it to 8, already paired to 1. It cannot be B because positions 1, 2, 3, 4 would read B, C, B, C. So 3 is a.
2. If 6 were B, its partner b could extend to 1 when compared with c. Positions 1, 7, 8, 9 would read b, c, b, c. Thus 6 is c.
3. The partner C of 6 can now extend to 7 when compared with B. So 5 cannot be B, since 1, 2, 5, 7 would read B, C, B, C.
4. The only choice left for 5 is c. But its partner would be exactly the partner of 3, which is already A. A point cannot have both roles.

The function `six_sites` checks the table, the identities of the partners and both half-plane tests. Only one observation of a is used, so splitting a cannot remove the contradiction.

## Exhausting all four-component possibilities

Let the four numbers be the component counts in the order a, b, c, d. The first three are positive. A drawing with fewer components can be tested by allowing extra unused names. It suffices to rule out the following four cases.

| Allowed counts | Prescribed sites | Boundary positions including possible partners | Partial assignments visited |
|:--|--:|--:|--:|
| 1, 1, 1, 1 | 15 | 24 | 68 |
| 1, 1, 2, 0 | 11 | 11 | 68 |
| 1, 2, 1, 0 | 15 | 14 | 71 |
| 2, 1, 1, 0 | 6 | 9 | 8 |

At each site, try each of the eight roles with every permitted component index. Its partner must lie inside $H$. Assign the two together, using the same index and opposite letter case. If the partner is already assigned to a different point, reject the choice. If an alternation appears, further assignments cannot remove it. Otherwise recurse until all prescribed sites have a role. Each step takes a previously unassigned site, so this finite search would find a surviving assignment if a qualifying drawing existed. All four searches return empty.

The site list at <https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/Proofs/contacts.json> contains just 40 distinct probes across the four cases. A row `[a,b,c,d,k,s]` gives the base $p=(a+b\tau+(c+d\tau)z)/4$ where $\tau=z+\bar z$. The last two entries specify the direction and the side. Rotation adds 8 to $k$, while reflection negates $k$ and exchanges the two sides. The tile edges are free to pass through or between the bases.

Run the following from the checkout root with Python 3.10 or newer. No SAT solver or third-party package is needed.

```sh
python3 -B exact/fold.py
python3 -B exact/contacts.py
python3 -B exact/test_contacts.py
```

The last command checks the order test against all 6,561 ternary words of length eight, with zero denoting an unused position. It verifies that dropping any one site from its own case allows a pairing in the weakened test. It also evaluates all 40 probes and their partners on the actual 168-cut and 182-cut layouts, which pass. These checks do not prove that the lists have minimum possible size.

OpenAI Codex developed the contact test, located the finite obstructions using a SAT search and wrote the direct enumeration and tests. If you use this result, please cite OpenAI Codex and Cinna Davis, <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Contacts.md>. Cinna's profiles are <https://github.com/1337isnot1337> and <https://x.com/1337isnot1337> if author context helps.
