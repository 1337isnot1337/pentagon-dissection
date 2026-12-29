# At least seven cuts in a regular pentagon

**OpenAI Codex and Cinna Davis**

The [extended calculation](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Larger.md) raises the lower bound to nine cuts.

Let $P$ be a regular pentagon centered at the origin with vertices the fifth roots of unity. We allow each of the four congruent tiles to be a finite union of nondegenerate closed polygons. Their interiors are pairwise disjoint and their union is $P$. A cut is a maximal straight segment of the interior seams, continuing through crossings but stopping at gaps.

**Every such drawing needs at least seven cuts.** Suppose there were at most six. Then at most eleven distinct lines carry the boundary edges of the four tiles, including the five sides. The following test works directly with lines. It allows two disjoint segments on a line to count as one, so rejection remains valid under the stated convention for cuts.

The calculation reaches 435 assignments of source lines to their four images. **All 435 force the pentagon's apothem to be zero.** The test uses no assumption on the number or shape of the components of a tile.

## One pair of placements

Use the four placements $I,H,B,C$ of a common tile $T$. We may choose $H$ to be a nonidentity pentagon symmetry by <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Shared.md>. Group placements $g$ by their pentagons $g^{-1}P$. No class has three members by <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Triple.md>. A class of four is impossible and two classes of two give a common mirror by <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Classes.md>. The common mirror case needs at least eleven cuts by <https://github.com/1337isnot1337/pentagon-dissection/blob/main/ShortMirrors.md>.

We therefore need only the classes $\{I,H\},\{B\},\{C\}$. Write $\zeta=\exp(2\pi i/N)$ where $N=10m$ is the least multiple of ten that contains all the phases as $N$-th roots of unity. The bound at <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Orientations.md> gives $m\le17$ for six cuts. Each linear part is

$$
L_i(w)=\zeta^{g_i}w\quad(\sigma_i=+1),\qquad
L_i(w)=\zeta^{g_i}\bar w\quad(\sigma_i=-1).
$$

There are four families. Let $S$ denote conjugation and let $Z$ be multiplication by the first or second power of $\zeta^{2m}$. Reflect the coordinates to reverse a pentagon rotation when needed, or rotate them to put the chosen mirror along the real axis. Choose the reference in the majority orientation when the counts are unequal.

| Family | $H$ | Signs of $I,H,B,C$ |
|---|---|---|
| 0 | $Z$ | $+,+,+,-$ |
| 1 | $Z$ | $+,+,-,-$ |
| 2 | $S$ | $+,-,+,+$ |
| 3 | $S$ | $+,-,+,-$ |

Here are the initial exclusions.

* With three direct copies, some relative direct phase has even order. Four direct copies are impossible. Both facts follow from <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Reflections.md>. An opposite pair among three direct phases is excluded by <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Opposite.md>.
* With two direct copies, the angle between them and the angle between the two indirect copies cannot agree up to sign. Otherwise <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Mirrored.md> gives a common mirror. If every linear part preserves the pentagon, <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Dihedral.md> gives the same conclusion.
* For each odd multiple $k$ of five below $N$, take the sums $a,b$ of the $k$-th powers of the direct and indirect phases respectively. The signed-length equation in Section 3 of <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Orientations.md> gives $aY+b\bar Y$ equal to a nonzero real number. If $|a|=|b|$ then $\bar a=b\ne0$. For three direct copies the equality of moduli means some pair of direct powers is opposite. For two direct copies it means the two pairs of powers have equal unsigned turns. A nonzero sum of two unit complex numbers determines the unordered pair. These tests therefore use just congruences modulo $N$.

## Reducing repeated descriptions

Write $b=g_B$ and $c=g_C$. Minimality of $N$ gives $\gcd(m,b,c)=1$. In the rotation families, conjugation by a pentagon rotation adds a common multiple of $2m$ to all indirect exponents. Normalize $0\le c<2m$. In families 1 and 2 we can exchange $B,C$. In family 3 use $ST$ as the new reference, then exchange the remaining labels to swap their exponents.

We also apply $\zeta\mapsto\zeta^u$ for units $u$ modulo $N$ congruent to $1$ modulo five. In the mirror families we also use units congruent to $-1$ modulo five. Keep a least exponent pair under these operations.

We need only the invariance of the tests under this relabeling. We do not assume that conjugation produces a new geometric dissection. It carries the directions and their opposites to the relabeled directions and their opposites. The cyclic order of the pentagon sides is preserved or reversed. Each direction has an arbitrarily chosen normal. If the relabeling changes this choice by a sign, reverse the ordered list of parallel lines in that direction and the signs of the corresponding lengths. We can use the original real lengths with these changes of sign. All equations for offsets have coefficients in $\mathbb Q(\zeta)$. A nonzero minor, or the statement that one row belongs to the span of others, is preserved by the field automorphism. The tests make no comparison of the sizes of algebraic coordinates after conjugation.

## Which directions can occur?

Identify normals that differ by tenth roots of unity. For each source direction connect its class to the classes of its four images, keeping one component, the one containing the normals of the pentagon. Each source contributes all four images to this component or none. All normals in the component are of the form $-\zeta^d$ since the five outside normals have this form and the placements and their inverses preserve the list.

Unoriented directions have indices modulo $5m$ and their classes have indices modulo $m$. Write $V$ for the target directions in the component. It contains the five side directions. For a source index $d$ put

$$
J(d)=\{g_i+\sigma_i d\bmod 5m : i=0,\ldots,3\},\qquad
X(V)=\{d:J(d)\subseteq V\}.
$$

The identity is a placement, so $X(V)\subseteq V$. Grow $V$ from the side directions by adjoining $J(d)$ whenever one of its classes meets a class already present. Retain at most eleven directions. Connectivity allows us to reach every possible $V$. If a side direction lacks even one possible placement or an interior direction lacks two distinct placements, only branch on adding an inverse image for that direction. This is necessary because every open interval of seam away from junctions separates two different tiles.

Two more tests apply first to $X(V)$ and then to every proposed subset $X$ of actual source directions.

1. In the real linear system of Section 1 of <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Orientations.md>, set the angle variable of $H$ to zero. Start with value zero in the exterior class and propagate vertex values using the two remaining variables for $B,C$. Two independent consistency equations are necessary. Otherwise there is a nonzero solution, contrary to that result. Adding possible source directions preserves the necessary rank because the original edges are still present.
2. For each source direction take the total length facing its chosen normal minus that facing the opposite normal. Each of the four placements sends this signed length to a target direction, negating it precisely when the transported normal is reversed. Add the contributions. Along interior seams they cancel, so the required sums are zero except in the five outside directions, where they are one in side-length units with the outward sign. Check consistency by integer elimination. Adding possible sources cannot destroy a solution, since their signed lengths may be set to zero.

## Which lines can carry these directions?

Give each target direction a positive number of parallel lines, at most eleven in total. An outside direction includes the supporting line of the pentagon side. Give each actual source direction at least one line and no more than the smallest count among its images. Order each list by signed offset using the outward normal in side directions. The final line in such a list is the pentagon side.

For a given placement and direction choose a subset of the target list with size equal to the number of source lines. The matching is forced. If the normal is preserved it follows the order, and if the normal is reversed it reverses the order. Test the following facts.

* Every outside line receives at least one incidence, every inside line at least two. A source line sent outside by any placement has all its boundary intervals facing one way. The signs must agree at every exterior occurrence. An inside line receiving only such incidences must have both signs.
* A source line is sent to the outside by $I$ precisely when it is by $H$. Two distinct classes can share at most one outside source line. Indeed if two equal regular pentagons in the source frame have two common oriented supporting sides, their normal sets agree and their centers are the same intersection of two inward parallel offsets.
* A tile cannot be the only contributor along two pentagon sides, since then it contains the endpoints of a diagonal. At least two corners have a single tile on both incident sides in a neighborhood of the corner. Both tests follow from <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Diameter.md>.
* Repeat the signed-length equations on individual lines. A source line sent to the outside has strictly positive length at most one in the prescribed orientation. Test these inequalities whenever elimination fixes its signed length.

The two elimination steps have integer columns of $\ell^1$ norm at most four. The augmented right side has Euclidean norm $\sqrt5$. The minors in fraction-free elimination are bounded by $4^{11}$ by the determinant bound from column lengths. For a fixed coordinate the back substitution uses the determinant of a nonsingular pivot submatrix as common denominator, so a numerator is also a minor. Free coordinates may simply be set to zero for that bound. The implementation only tests a pivot coordinate when every later coordinate occurring in its equation is already fixed. This can skip some forced coordinates, which merely weakens the filter.

### A shorter traversal of the same cases

The direct traversal lists target multiplicities first, then source multiplicities, then all placement assignments. A faster implementation chooses the source counts first and builds each target direction's ordered list independently. It keeps only lists that can be joined with the others. Here are the extra pruning rules.

* With $n=|V|$, if a source direction $x$ has $a$ lines, each of its $|J(x)|$ target directions needs at least $a$ lines. Thus $n+(a-1)|J(x)|\le11$. The total source count is at most eleven because $I$ is a placement.
* In a target direction let $r$ be the sum of the four incoming counts, allowing a zero count. The target count is at least the largest incoming count. It is at most $\lfloor(r+e)/2\rfloor$, where $e$ equals one for a side direction and zero otherwise. This follows from counting incidences.
* Whenever a direction has a single source line and its signed length is fixed by the direction equations, use that length in each target list. An incidence with wrong sign, zero length or length exceeding one cannot occupy an exterior slot. An equation with every term fixed must already hold.
* If one source line supplies a whole side by itself, it cannot contribute to a different side alongside other incidences. Its length is one and the other incidences have strictly positive lengths.
* When joining partial lists, apply already determined exterior membership and sign conditions immediately. Stop if the remaining directions' separate minimum counts exceed the available line budget.

Both traversals retain exactly the same 435 distinct signed-length records in this calculation.

## The offset test

Let $u_B,u_C$ denote the translations of the two singleton placements. On the target lines introduce signed offsets $d_j$. The source lines are already among the target lines by the identity placement. If $i$ carries line $j$ to line $k$, with target normal $n_k$ and normal sign $s$, impose

$$
d_k=s d_j+\operatorname{Re}(\bar n_k u_i).
$$

For $H$ the translation is zero. All five exterior offsets equal the apothem $h$.

### Direct calculation with integer polynomials

Retain every offset as a separate variable and calculate in $\mathbb Z[X]/(\Phi_N)$ throughout, where $\Phi_N$ is the cyclotomic polynomial. For each translation $u$ use $x=\operatorname{Re}(u)/2$ and $y=\operatorname{Im}(u)/(2i)$. In an equation with normal $-\zeta^v$ the translation then contributes

$$
-(\zeta^v+\zeta^{-v})x-(\zeta^v-\zeta^{-v})y.
$$

Eliminate a variable by cross-multiplying two equations and subtracting. Reduce polynomial coefficients by the monic cyclotomic polynomial after multiplication. The quotient embeds into the field $\mathbb Q(\zeta)$, so a nonzero leading coefficient permits this elimination without losing any constraint. Removing a common nonzero integer factor from a row does not change its solutions.

Reduce the row for $h=0$ against the resulting pivot rows. A zero remainder proves that equality is forced. In all 435 cases the remainder is zero. This alone finishes the exclusion. As a positive control, the implementation accepts the line incidences of the known 168-cut tiling when the second pair is allowed. With two singleton classes required, it correctly detects the equality of the last two classes in that example.

### An independent calculation using five unknowns

For a cross-check we also used a different elimination and arithmetic. The five unknowns are

$$
h,\quad -u_B/2,\quad -\bar u_B/2,\quad -u_C/2,\quad -\bar u_C/2.
$$

In each connected component of the line graph, propagate the offsets from a root. An outside line fixes its root at $h$. Otherwise an offset has the form $\pm d_{\rm root}$ plus a linear form in the five unknowns. A cycle reversing the sign fixes twice the root offset. If there is no such cycle, the free root terms cancel in every equation. Substitute the doubled offsets back into all the equations.

Reject rank five, a forced zero apothem, or forced coincidence of distinct parallel supports. In the last test, compare offsets only when any free root terms cancel. Reject forced equality of two distinct classes as well. For example, if $L_C L_B^{-1}$ preserves the pentagon, the equation $u_C=L_C L_B^{-1}u_B$ would make $B^{-1}P=C^{-1}P$.

### Exact arithmetic for the offset test

Evaluate at a primitive $N$-th root modulo a prime $p\equiv1\bmod N$. A nonzero determinant there is nonzero over $\mathbb Q(\zeta)$, because the evaluation is a homomorphism on $\mathbb Z[\zeta]$. This identifies independent pivot rows. To prove that another row belongs to their span, take the pivot submatrix and adjoin the proposed row and each remaining column in turn. Verify that all these larger determinants vanish **in characteristic zero**. Missing an independent row at the modular step can only weaken this test.

Expand a determinant as a polynomial $f(X)$ modulo $X^N-1$. For $0\le k<N$ check

$$
\sum_{a\in(\mathbb Z/N)^\times}\zeta^{-ka}f(\zeta^a)=0.
$$

These are the discrete Fourier coefficients of a list supported on primitive roots. Their joint vanishing implies $f(\zeta)=0$ by invertibility. For a power $X^j$ the required sum is an integer, obtained by summing over all $N$-th roots and subtracting the sums for all proper divisor orders.

In a spanning tree with at most eleven nodes a root path has at most ten steps. A coefficient of a translation variable has at most ten powers along a path, and at most twenty-one in the formula fixing twice a root. Each doubled offset therefore has coefficient norm at most $41$, and a residual equation at most $84$. The determinant has order at most five, so its coefficient norm is at most $5!\,84^5$. Multiplication by at most $170$ for the trace still fits signed 64-bit arithmetic.

## Counts

These are counts of search records. Different descriptions can give the same geometry.

| Stage | Count |
|:--|--:|
| Phase representatives passing the first tests | 10,779 |
| Target direction sets visited | 291,428 |
| Enough possible placements in each direction | 5,430 |
| Two independent angle equations | 1,360 |
| Consistent signed lengths by direction | 180 |
| Proposed source direction subsets passing the same tests | 1,311 |
| Support multiplicities with enough incidences in total | 23,703 |
| Ordered line assignments with enough incidences on each line | 187,662,906 |
| Assignments passing the exterior, sign and corner tests | 75,287 |
| Consistent signed lengths by line and admissible fixed lengths | 435 |
| Assignments passing the offset test | **0** |

Among the 180 direction sets, 37 have $N=10$, 120 have $N=20$, and 23 have $N=30$. They use 170 distinct phase representatives.

The faster traversal visits 1,281 source multiplicity lists having options in all directions. It builds 170,828 individual target lists, makes 341,514 partial joins and reaches 21,011 complete assignments. Of these 5,422 reach the line-length calculation. Among the resulting 435 records, 419 have $N=10$ and 16 have $N=20$.

## Reproduce the calculation

From the repository root, use Python 3.10 or later and a C++17 compiler with support for `unsigned __int128`. The [source files](https://github.com/1337isnot1337/pentagon-dissection/tree/main/exact/Compass) need no extra libraries. Keep assertions enabled.

```sh
mkdir -p build
c++ -std=c++17 -O3 -ftrapv exact/Compass/directions.cpp -o build/directions
c++ -std=c++17 -O3 -ftrapv -DCOMPASS_SAVE_SIGNED exact/Compass/fast.cpp -o build/fast
build/directions > build/directions.txt
build/fast < build/directions.txt > build/lines.txt
wc -l build/directions.txt build/lines.txt
python3 -B exact/Compass/offset_check.py build/lines.txt exact/168.json
```

Expect 180 direction records and 435 line records. The checker should report `('zero apothem', 435)` and accept the 168-cut control. With `-DCOMPASS_SAVE_SIGNED`, the C++ counter labeled `geometry` includes every record passed to Python.

For an independent traversal and the optional five-variable calculation, continue with

```sh
c++ -std=c++17 -O3 -ftrapv exact/Compass/supports.cpp -o build/supports
build/supports < build/directions.txt > build/second.txt
LC_ALL=C sort build/lines.txt > build/first.sorted
LC_ALL=C sort build/second.txt > build/second.sorted
cmp build/first.sorted build/second.sorted
c++ -std=c++17 -O3 -ftrapv -DCOMPASS_GEOMETRY exact/Compass/supports.cpp -o build/cross-check
build/cross-check < build/directions.txt > build/survivors.txt
test ! -s build/survivors.txt
```

OpenAI Codex developed the line tests and the exact replay for the lower-bound problem proposed by Cinna Davis. If you use the calculation, please credit OpenAI Codex and Cinna Davis and cite <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Compass.md>.
