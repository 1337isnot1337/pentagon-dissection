# Eight interior regions are necessary

**OpenAI Codex and Cinna Davis**

Suppose one color has seven separate interiors. Give each a different name, even when two are the same color and touch at a point. Two red samples can now force two changes of color. If they lie in different red regions, walking from one to the other along a small circle must take us out of red and back into it.

We prove that, for the four motions in the drawings, **each color needs at least eight connected components of its interior**. The proof combines a count of these changes with tests for paths that would have to cross. It allows arbitrary cut directions and positions. The number of components after adding the boundaries is a different question.

Let $z=\exp(2\pi i/5)$, let $P$ be the regular pentagon with vertices the powers of $z$, and fix

$$
S(w)=\bar w,\qquad R(w)=z^2w+(1-z^4)/4.
$$

We assume $T$ is a finite union of nondegenerate closed polygons and that $T,ST,RT,SRT$ have disjoint interiors and union $P$.

## A budget of 26

As in <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Euler.md>, fold the pairs of regions into the open half-pentagon $H$ where the imaginary part is positive. An interior component of $T$ and its rotated copy both miss the mirror because of the two reflected copies. Reflect either member lying on the other side into $H$.

Each original component gives two regions in $H$. If the first has name $a_i$, its mate has name $A_i$, and likewise for the other three letters. The index $i$ distinguishes pairs with the same letter. The following maps take a lowercase region to its uppercase mate. A capital letter uses the inverse.

| Signs before and after rotation | Letters | Map |
|:--:|:--:|:--|
| $++$ | a, A | $R$ |
| $-+$ | b, B | $RS$ |
| $+-$ | c, C | $SR$ |
| $--$ | d, D | $SRS$ |

The first three types must occur by <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Bounds.md>. A putative solution with seven components has one of **35 multiplicity lists**. For example 2311 means two a pairs, three b pairs, one c pair and one d pair. A smaller solution can be padded by allowing unused names.

Draw the seams and the boundary of the half-pentagon as a planar graph. There are at most 14 inner faces. Euler's formula gives a total of at most $2\cdot14-2=26$ for the sum of degree minus two at the vertices. Subdivide any circular components of the graph into edges. Every vertex contributes a nonnegative amount.

We use the 721 samples at 90 points defined at <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Pinches.md>. Each sample is a short parabolic arc approaching its base. It eventually stays in a single open region because it meets each of the finitely many straight edges only finitely often. A chosen name assigns the corresponding mate to the transformed arc, whether or not that arc is in the original sample list.

Compare consecutive samples around the boundary and around each interior base, closing each list cyclically. On the boundary take short detours into $H$ around common bases. Count zero for the same name, one for different colors, and two for different names of the same color. The four color classes of letters are $(a,c)$, $(b,d)$, $(A,B)$, $(C,D)$. To move between distinct components of one color along a small circle we must pass through an open sector of another color. A circle sufficiently small at a base crosses just the incident straight rays, one at a time. Along the boundary the detours can also be made transverse to every branch at unobserved boundary vertices.

The sum of the boundary count and the excess over two at each interior base, ignoring negative excesses, is therefore at most 26. Only the original 721 samples are needed for this count.

## Which side of a path?

For this test include all possible mates based on the boundary, even if they will receive no name. Order these sites together with the original boundary samples, cutting the cyclic order at a fixed position. For a name $C$ with at least two actual contacts, connect its first and last contacts by a simple arc through $C$. At every other site, record whether its position falls strictly between these contacts in the linear list. With fewer than two contacts, all bits for this test are zero.

The arc separates the trimmed disk into two sides. Each other region $D$ stays on one side. In particular, all its boundary bits agree. A strict inclusion of the contact interval of $D$ inside that of $C$ rules out the reverse inclusion. The encoding allows a side bit for a region with no boundary contacts as well. When both names have at least two contacts the two strict inclusions cannot both hold, and when either has fewer we may set all its own test bits to zero.

There are two more sources of equalities.

* At an interior base all the observed regions other than $C$ are on the same side. If any other region approaches the base then the base is outside the open set $C$. The compact arc through $C$ misses the base and a small disk around it.
* Let $f_C$ map $C$ to its mate. Pull back any of the four side inequalities of $H$ by $f_C$. The part of $H$ on the wrong side of that inequality, **including equality**, is convex and disjoint from $C$. All boundary probes strictly violating that inequality and all interior bases violating it weakly are on the same side of the arc.

For the last test, if a base lies on the pulled-back line the arc still avoids the base itself. Nearby probes of the other regions inherit its side. One can justify all these comparisons before trimming by joining fixed points on the relevant tails within their regions, and joining points in each excluded convex set by segments. Choose the arc through $C$ to miss the interior bases in question. Take the boundary disks small enough to avoid the finitely many compact connecting paths, extending their ends along the tails to the disks. If two crossing paths would result, their disjointness before trimming gives a contradiction. The order along the detours is detailed at <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Contacts.md>.

## Crossing tests

We need two further rules involving small circles. Work on the sphere, viewing the exterior of the trimmed half-pentagon as one more disk. Take the same positive orientation around every disk. This means counterclockwise for an interior circle in complex coordinates and **clockwise** around the trimmed half-pentagon. Reversing every orientation gives the same tests.

**Three names at two circles.** Three distinct regions reaching two circles must have opposite cyclic orders there. Join their contacts through the respective open regions. Cutting the annulus between the two circles along the first path gives a disk. If the orders agreed, the remaining two paths would connect alternating boundary points, which is impossible.

![Three regions fit between two circles when their cyclic orders are opposite. The same order forces crossing paths.](https://raw.githubusercontent.com/1337isnot1337/pentagon-dissection/main/figures/Order.png)

**Four contacts at one circle.** Suppose contacts $a,b,c,d$ occur in this cyclic order. A path from $a$ to $c$ may use one region, or it may join two regions through a second small disk that both reach. A path from $b$ to $d$ has the same options. If the paths use disjoint sets of names and different intermediate disks, they would be disjoint. This contradicts alternation on the first circle.

In these tests, every disk used by a path has contacts from at least two names. Its base cannot be interior to any one region. Join the finitely many selected tails through the open regions before taking the disks sufficiently small. The compact connecting paths then avoid the disks, so the only extra connections inside them are the ones deliberately made for the second test. The exterior can serve as an intermediate disk. The tests do not require every contact at a junction to have been observed.

## What the checker does

For each of the 35 multiplicity lists, form a Boolean formula. Each possible pairing of two samples gets one variable shared at its ends. Every required sample must have a partner and no sample can have two. Each selected pair chooses exactly one index. A type with multiplicity zero cannot be selected. To remove equivalent ways of numbering pairs of regions, require the first use of index $i$ to precede that of index $i+1$ in a fixed list of possible sample pairs. This is always achieved by renaming the regions of that type.

The score uses a bit for a change of name and an extra bit forced by distinct regions of the same color. Threshold bits for the number of changes implement the budget of 26. A scan from each end of the boundary list tells whether a position has a contact of a given name before it and after it. Equalities on the resulting side bits implement the path tests.

The basic clauses suffice for 27 lists. For the other eight lists, the file <https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/Proofs/regions/planar.txt> records 81 short lists of incompatible choices. Each line starts with the multiplicities, followed by at most eight variable numbers. The checker reconstructs the selected contacts, checks one of the two crossing obstructions on those contacts alone, then forbids that combination.

Finally the checker verifies each contradiction by reverse unit propagation with explicit clause references. To check a proposed clause it assumes all its literals false. Each cited earlier clause must force a single literal until the last one gives a contradiction. The last clause proved must be empty. There are **54,936 proof steps** in total.

Run from the repository root using Python 3.10 or later. The first command replays all 35 proofs. The second runs just one case. The third exports that case in DIMACS format, and the fourth exercises the local rules and checks the encoding with actual assignments from the 182- and 168-cut drawings.

```sh
python3 -B exact/weave.py
python3 -B exact/weave.py 3121
python3 -B exact/weave.py --cnf 3121 > case-3121.cnf
python3 -B exact/test_weave.py
```

The certificates rule out seven regions per color for the stated motions. Layout 182 has 27, leaving the minimum between **8 and 27**. For a tile that is connected after adding its boundary the separate estimate at <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Pinches.md> gives at least nine.

A Gemini 4 Neon research assistant suggested using the cyclic orders of the incidence graph. OpenAI Codex combined the geometric tests, wrote the encoding and checker, generated the certificates with Glucose via PySAT, and drew the figure. If you use this result, please credit OpenAI Codex and Cinna Davis and cite <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Regions.md>.
