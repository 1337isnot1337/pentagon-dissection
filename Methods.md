# Certificates and lower bounds for the four-copy pentagon

**OpenAI Codex and Cinna Davis**

## Coordinates and motions

Write $z=\exp(2\pi i/5)$ and $\tau=z+z^{-1}=(\sqrt{5}-1)/2$. The pentagon $P$ has vertices $1,z,z^2,z^3,z^4$. The real coordinates in the basis $(1,z)$ lie in $\mathbb Q(\sqrt{5})$. A certificate point `[a,b,c,d,h]` represents

$$
\frac{a+b\tau+(c+d\tau)z}{h}.
$$

The prototype text files omit $h$ and use 8 throughout. A row is one counterclockwise convex cell, with four integers per vertex. The files sent between the construction programs and the verifier use 200 as their denominator.

Let $c=\tau z/4=(1+z^2)/4$. The four placements of the tile $T$ are

$$
T,\quad S(T),\quad R(T),\quad S(R(T)),\qquad
S(w)=\overline{w},\quad R(w)=c+z^2(w-c).
$$

In the diagrams $1$ is at the top and $z$ is at the upper right, so $R$ appears clockwise. To find $c$ on paper, take the midpoint of the diagonal from the top to the bottom right, then halve its distance to the center. Another way to register the turn uses the last three quarters of the base, read left to right. $R$ carries this segment onto the first three quarters of the upper left edge, read down from the top. The verifier checks both endpoint identities.

## Why the coverage check works

The verifier first tests every cell for strict convexity and positive orientation. It constructs the four copies, reversing the winding of reflected polygons. For each supporting line it splits the edges at every endpoint along that line and sums the directed multiplicities on the resulting open intervals. The total must agree with the boundary of $P$.

At a point away from every edge, each cell contributes winding number one inside and zero outside. Equality of the directed chains gives a sum of one inside $P$ and zero outside. A positive-area overlap or an open hole would violate this identity. Finite unions of closed polygons contain the limits of points approaching any remaining boundary, and each cell is the closure of its interior. Thus coverage is exact, including the boundary. The verifier also checks the seam positions, their counts and the four copies of every stroke.

A second check uses dtq1997's original verifier. It tests containment, separation of every pair of convex cells and exact total area. To apply it to each prototype, run the following from the checkout root.

```sh
for table in exact/prototypes/*.txt
do
    python3 -B upstream/verify.py "$table" || exit 1
done
```

## Reconstruct a layout without its certificate

The two-color construction uses $B=T\cup R(T)$. Away from boundaries, write $t_j$ and $b_j$ for the membership indicators of $R^j(x)$ in $T$ and $B$. Then $b_j=t_j+t_{j-1}$ with indices modulo five. The occupied sites form disjoint pairs. Once $B$ is known the formula

$$
2t_0=b_0-b_4+b_3-b_2+b_1
$$

recovers the tile. The constructor intersects the five rotated masks, tests the possible pairings on each open face and fills every forced value. Mirror symmetry supplies the complementary values inside $P$. The final check compares the directed boundary of the resulting tile to the certificate.

```sh
mkdir -p build
c++ -std=c++17 -O2 -ftrapv exact/spin.cpp -o build/spin
build/spin --corner > build/168.txt
python3 -B exact/verify.py exact/168.json build/168.txt
```

For other starting patterns, `build/spin < exact/Windows/170.txt` uses the upper right quarter of the bounding box, while `build/spin --window < exact/Windows/170b-corner.txt` reads a frame and its marked subset. The frame counts as a guide. Neither input contains the completed partition.

### Six lines and nine labels

The digits 1, 2, 3 and 4 denote $T$, $S(T)$, $R(T)$ and $S(R(T))$. A marked polygon $U$ that excludes placement $g$ forbids $T$ on $g^{-1}(U)$. Pull back all exclusions and take their union $F$. On a cycle of five sites, enumerate subsets of first members avoiding $F$. Delete a candidate if the first members intersect their successors, if any occupied site is outside the pentagon or if the occupancy contradicts an earlier pass. A site covered by every remaining candidate belongs to $B$. A site inside the pentagon covered by none belongs to $S(B)$. Fill the reflected sites by complementarity. Every pass uses only data from the previous pass.

In the six-line construction the vertical through X reaches both sets of labels. The constructor checks that every edge of every hint lies on one of the six segments, on the axis or on the outline. The gap QN leaves seven visible marks. All nine labels together determine the drawing in 29 passes. The first command starts from the regular pentagon. The second reads the same restrictions grouped by label. The comparisons check identical directed edges in the same order.

```sh
build/spin --six > build/six.txt
build/spin --labels < exact/Windows/168-six.txt > build/six-labels.txt
python3 -B exact/verify.py exact/168.json build/six.txt
cmp build/six.txt build/six-labels.txt
cmp build/six.txt build/168.txt
```

### Seven lines and 13 labels

The seven-line version uses only the area near the top vertex. It has 13 marked regions, including their edges along the axis and the outline. Draw the seven straight segments once, then erase one short interval of HN. Recovery takes 30 passes.

```sh
build/spin --seven > build/seven.txt
build/spin --labels < exact/Windows/168-labels.txt > build/labels.txt
python3 -B exact/verify.py exact/168.json build/seven.txt
cmp build/seven.txt build/labels.txt
cmp build/seven.txt build/168.txt
```

### Starting areas of one color

Given a partial tile, place its four images. Let $U$ be the unfilled part of the pentagon. Any additional point of the tile must lie in $U\cap R^{-1}(U)$. A point of $U$ covered by just one of the four images of this domain forces its source. Add all forced sources and repeat. One pass fills a set of polygons simultaneously.

| Layout | Marks for the initial red regions | Interior components in the seed | Forced passes |
|--:|--:|--:|--:|
| 168 | 22 | 6 | 23 |
| 170 | 19 | 6 | 16 |
| 172 | 18 | 7 | 22 |
| 180 | 19 | 5 | 24 |
| 182 | 20 | 3 | 12 |

```sh
c++ -std=c++17 -O2 -ftrapv exact/seed.cpp -o build/seed
for key in exact/Seeds/*.txt
do
    base=$(basename "$key" .txt)
    build/seed < "$key" > "build/$base.txt" || exit 1
    python3 -B exact/verify.py "exact/${base%-*}.json" "build/$base.txt" || exit 1
done
```

### Construction by choosing patches

A separate program starts from the overlap of the two possible source positions. It chooses a patch, places its four copies and propagates all placements with no remaining alternative. The following two deterministic rules reproduce 170 and 182. Supply `--frames` to get a record of the intermediate choices on standard error.

```sh
c++ -std=c++17 -O2 -ftrapv exact/construct.cpp -o build/construct
build/construct --guides > build/170.txt
build/construct --guides --compact > build/182.txt
python3 -B exact/verify.py exact/170.json build/170.txt
python3 -B exact/verify.py exact/182.json build/182.txt
```

## Three different minimum problems

**Strokes for a specified drawing.** Let $E$ be its interior seams. A stroke must lie in $E\cap R^{-1}(E)$ because both the stroke and its turn must be legal. Reflection adds no restriction since $E$ is symmetric. Extending a legal straight stroke to the longest available interval cannot hurt. Only finitely many maximal intervals exist. Split the required cuts at the endpoints of their images, then solve the resulting finite covering problem by exact branching. `minimum.py` checks these optima. `direct.py` also tests a relaxed rule on 168. Allowing a rotated stroke to lie on the pentagon boundary reduces the minimum to 51.

**Convex pieces for a specified color.** Each certificate supplies one point strictly inside each convex cell. `convex_min.py` clips the segment between each pair in a common interior component against its constituent cells and finds an uncovered open subinterval. Points in different components cannot belong to the same positive-area convex piece either. Such a piece has connected interior, and any witness it contains lies in the same interior component of the tile as that piece's interior. The witness count gives a lower bound even with new vertices or overlapping convex pieces. The supplied cells attain it.

**Moves of a single pen.** `tracing.py` checks the paths and all four images, including the rules about retracing and the outer edges. `single.py` tests a different optimization. For a given layout it enumerates which elementary intervals a connected, non-retracing path can use. A path has zero or two odd vertices. At each vertex it saves a turn whenever the route can go straight through. The checks for 172 and 180 include connectivity and the possible closed circuits. The result applies to the specified drawing and motions.

```sh
python3 -B exact/direct.py
python3 -B exact/tracing.py
c++ -std=c++17 -O2 -ftrapv exact/moves.cpp -o build/moves
python3 -B exact/single.py build/moves
```

## A finite search over different drawings

Fix the four placements above. Let $L$ contain the supporting lines of all drawn seams in the chosen examples together with the five side lines. We allow **any** polygonal partition whose seams are supported on $L$, including segments that run past endpoints in the examples.

1. Cut $P$ into convex faces by the full lines in $L$. The interior of each face must have a single color.
2. The source tile lies in $D=P\cap R^{-1}(P)$. Any line supporting a genuine boundary of $T$ must belong to $L$ and have its rotated image in $L$, since each boundary appears in both placements. Reflection already preserves $L$. The program checks the active sides of the overlap as well.
3. Cut $D$ by these possible source lines. Place one Boolean variable on each resulting source face. A sign vector identifies the face uniquely because it is an intersection of half-planes.
4. For each face of the full arrangement, pull an interior sample back under each of the four placements. An inverse image outside $D$ contributes zero. Each other inverse image lies in a definite source face, since all its possible boundary images are in $L$. Require exactly one of the four contributions to be true, counting any repeated variable with its multiplicity.
5. Enumerate satisfying assignments. A blocking clause forbids the set of chosen variables. No valid assignment can be its strict superset because every variable occurs in a positive exact-one equation. Conversely, an assignment gives a partition by taking the closures of the selected faces.
6. On each interior line, count maximal consecutive intervals whose two incident faces have different colors. Join same-color neighbors across intervals to count interior components. This gives the cut and region counts directly from the arrangement.

| Input drawings | Interior lines | Lines including sides | Faces | Variables | Distinct equations | Layouts | Minimum cuts |
|:--|--:|--:|--:|--:|--:|--:|--:|
| 208 | 91 | 96 | 1,800 | 1,149 | 897 | 105 | 198 |
| 168, 170, 182 | 89 | 94 | 1,626 | 1,043 | 795 | 230 | 168 |
| 168, 170, 182, 198, 208 | 97 | 102 | 1,954 | 1,280 | 977 | 17,208 | 168 |

On the 97 interior lines, the nondominated triples **(cuts, interior components per color, strokes)** are $(168,36,52)$, $(170,31,53)$, $(170,35,52)$ and $(182,27,58)$. Each occurs once. Every other triple is at least as large in all three entries as one of these, with a strict inequality in at least one.

This is a computational enumeration with exact arithmetic on the supplied inputs. Its scope is the stated lines and motions. The independent command `python3 -B exact/test_family.py` counts the supporting lines from all four images of the strokes with rational arithmetic in the quadratic field. The search uses a SAT solver and a separate C++ scorer. To repeat it, run the following from the checkout root.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install 'python-sat==1.9.dev28'
mkdir -p build
c++ -std=c++17 -O2 -ftrapv exact/catalogue.cpp -o build/catalogue
.venv/bin/python -B exact/family.py build/catalogue exact/208.json
.venv/bin/python -B exact/family.py build/catalogue exact/168.json exact/170.json exact/182.json
.venv/bin/python -B exact/family.py build/catalogue exact/168.json exact/170.json exact/182.json exact/198.json exact/208.json
```

## Sources and credit

OpenAI Codex implemented the programs and checked the supplied certificates. The construction starts from dtq1997's prototype and motions at <https://github.com/dtq1997/polygon-dissection/blob/b4cf42126b68741fbbc8308f40350aefddc858c6/prototype.txt>. The original check is at <https://github.com/dtq1997/polygon-dissection/blob/b4cf42126b68741fbbc8308f40350aefddc858c6/verify.py>.

If you use these checks, please cite OpenAI Codex and Cinna Davis, <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection>, together with the particular proof or certificate. Cinna's profiles are <https://github.com/1337isnot1337> and <https://x.com/1337isnot1337> if author context is helpful.
