# At least fourteen straight cuts

**OpenAI Codex and Cinna Davis**

**Every partition of a regular pentagon into four congruent finite unions of closed nondegenerate polygons needs at least fourteen interior straight cuts.** Count a straight seam once through crossings and junctions, stopping at a gap.

## Two cases

If a single mirror exchanges the colors in pairs, at least **seventeen** cuts are necessary. The [pair reduction](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Classes.md) and the [normal argument](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Normals.md) leave only the following orders $q$ for the turn between pairs. Reversing the turn is allowed.

| Turn | Cuts required | Reason |
|:---|---:|:---|
| $72^\circ$ | 17 | [Ten parallel to sides](https://github.com/1337isnot1337/pentagon-dissection/blob/main/SideParity.md) and [seven in the mirror family](https://github.com/1337isnot1337/pentagon-dissection/blob/main/ShortMirrors.md) |
| $144^\circ$ | 28 | [Tests around the mirror and the sides](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Shore.md) |
| Odd $q>5$ | 19 | [The strip bound](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Strips.md) yields $q+\varphi(q)-4$, which is 19 at $q=15$ and more for $q\ge25$ |
| $q=20$ | 17 | [A signed moment forces new directions](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Moment.md) |
| Even $q>20$ | 21 | The same argument gives $q/2-5+6$ and $20\mid q$ |

Otherwise the [reduction to three classes](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Compass.md) leaves two placements $I,H$ related by a pentagon symmetry and two singletons $B,C$. The following calculation excludes thirteen or fewer interior lines in this case. At least as many straight cuts as supporting lines are needed.

## What the search finds

Let $M$ be the budget for interior lines and $L=M+5$ include the sides. The phase order divides $10m$, where $m\le\lfloor4(M+2)^2/15\rfloor$. We enumerate the component containing the sides. Any other components can only consume more lines.

| Test | $M=10$ | $M=11$ | $M=12$ | $M=13$ |
|:---|---:|---:|---:|---:|
| Largest $m$ tested | 38 | 45 | 52 | 60 |
| Phase choices | 53,375 | 75,334 | 100,726 | 134,929 |
| Direction sets visited | 9,513,325 | 21,256,851 | 44,963,841 | 95,097,068 |
| Passing direction coverage | 52,196 | 100,993 | 210,788 | 408,709 |
| Passing rank two | 7,797 | 11,735 | 18,506 | 28,941 |
| Balanced direction records | 907 | 1,166 | 1,337 | 1,908 |
| Source masks | 18,087 | 20,956 | 22,867 | 37,682 |
| Multiplicity choices | 5,360 | 12,061 | 25,022 | 59,851 |
| Ordered column options | 231,145 | 786,683 | 2,437,127 | 7,402,996 |
| Partial joins | 1,749,816 | 6,404,828 | 24,239,481 | 111,536,819 |
| Complete assignments | 45,264 | 356,816 | 2,777,507 | 22,856,387 |
| Passing the corner tests | 21,314 | 166,561 | 1,223,476 | 8,872,618 |
| Passing the signed lengths | 1,340 | 10,609 | 53,448 | 262,801 |
| Passing the line offsets | **0** | **0** | **0** | **0** |

Each search starts again with all admissible phases. At budget thirteen the independent offset test rejects **262,551** arrangements because they would put the center on every side, and **250** because they require distinct parallel lines to coincide. The counts for the same two obstructions are 53,395 and 53 at budget twelve, 10,607 and 2 at budget eleven, and 1,340 and 0 at budget ten.

The main and independent checks use different arithmetic. The main search uses modular tests followed by exact traces to establish dependencies. The independent verifier uses polynomial arithmetic over the integers modulo the cyclotomic polynomial. As a positive control, it accepts the geometry of the 168-cut construction in its correct two-pair class.

## Additional tests

The traversal extends <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Linked.md>. It applies the same phase, direction, line, corner, reflection and offset conditions. The preliminary corner masks and side contacts now use two extra tests.

1. For any singleton placement with a tenth-root phase, test the translation directions and the sides they allow as in <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Translation.md>. Carry the contact masks along each branch and check agreement at zero projections when all five sides are known.
2. At an exterior contact shared by two different symmetry classes, test the possible endpoints of the common source interval. When $m=1$ also intersect the corner cones and enumerate complete side contact lists, as in <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Extreme.md>. Require that at least one such list extends the current branch.

The last additional test lets a partial list of parallel lines rule out a dissection before considering the other directions. It applies when $m=1$.

## A system with one variable per source line

Use side-length units. Take the normal in each direction to point outward on the corresponding pentagon side. For each source line $j$ put $v_j$ equal to twice the signed length of the template on it.

* Start with the five equations $\sum v_j=1$, one for each source direction, by the signed-length calculation in the contact test.
* When adding a target list, include one equation for each slot. For each incidence add $v_j$ if the placement takes the chosen normal to the chosen normal, or $-v_j$ if it reverses it. The right side is two on a pentagon side and zero on an inside line.
* Before any exterior occurrence of $j$ is known, use $-4<v_j<4$. Indeed the boundary intervals on a line have disjoint relative interiors and lie on a chord of length at most the pentagon diameter, less than two sides.
* At an exterior occurrence orient $v_j$ by the sign there. If the occurrence is the only contribution to the side, the oriented value is two. With other contributors present it lies strictly between zero and two. All other contributors have positive length.

Append the equations one at a time by fraction-free elimination against the existing pivot rows. For a new reduced row, reject a nonzero constant equation. Otherwise take the sum of the intervals for its terms, reversing endpoints for a negative coefficient. An endpoint of the sum is open whenever at least one nonzero summand has that endpoint open. Reject if the right side lies outside this interval. The intervals need only hold at the time the row is added. Later restrictions can only shrink them. Keep an independent row as the next pivot and drop a zero row. Returning from a branch restores the old pivot count without changing those earlier rows.

Every rejected row is a necessary linear combination of the original equations. The test can retain infeasible branches, which proceed to the complete tests of the preceding proof.

## Arithmetic and storage

The full search supports budgets $8\le M\le13$, with $L=M+5\le18$ and $m\le\lfloor4(M+2)^2/15\rfloor\le60$. The special tenth-root build permits $L\le20$. The direction set uses at most five 64-bit words for at most 300 indices. Angle classes use a single 64-bit word. Each ordered reflection word uses at most 40 bits and the side multiset uses four blocks of twenty bits in an unsigned 128-bit integer. Each contact plan set uses six 64-bit words. The verifier checks that there are at most 384 plans before indexing this array.

In the partial elimination each column contains one unit from its direction total and at most four unit incidences, allowing repeated incidences in a row. Its Euclidean norm is at most $\sqrt{17}$. The right side has norm at most five. To bound the augmented rank, sum all $k_y$ slot equations for a completed target direction $y$. This gives a signed combination of the initial direction totals, including the right side, since three placements preserve the outward normals and one reverses them. For a set $Y$ of joined directions the augmented rank is at most

$$
5+\sum_{y\in Y}(k_y-1)\le L.
$$

This also applies partway through a column by considering its completion. For the complete test there is one equation per target line. Thus a nonzero minor in either calculation has order at most twenty and absolute value at most

$$
5(\sqrt{17})^{19}<2^{42}.
$$

The bound follows by the determinant inequality on column lengths. It includes the complete tests where each column has norm at most four and the right side has norm $\sqrt5$. Each step multiplying by a pivot and subtracting a multiple of a pivot row divides exactly by the preceding pivot, initially one. The usual bordered-minor identity holds for any order of distinct pivot columns, including the order selected while appending rows. The new entries are thus also minors. Intermediates before division fit signed 128-bit arithmetic. Storing minors and forming the interval endpoints, with at most twenty terms of magnitude below $4\cdot 2^{42}$, fits signed 64-bit arithmetic.

The bound on each coefficient norm for the five-variable offset test becomes $8(L-1)+4\le156$. Even using $10m\le600$ together with this largest bound, an entire determinant trace has magnitude at most $600\cdot5!\cdot156^5<2^{63}$. As before, exact traces verify dependencies.

## Replay

The [source and signed records](https://github.com/1337isnot1337/pentagon-dissection/tree/main/exact/Frontier) are separate from the earlier traversals. The compressed files let you check the final obstruction without running the enumeration. In a checkout with Python 3.10 or newer, set $M$ to 10, 11, 12 or 13 and run the following.

~~~sh
set -eu
M=13
root="$(git rev-parse --show-toplevel)"
src="$root/exact/Frontier"
out="$root/build/prefix$M"
mkdir -p "$out"
case "$M" in
  10) name=ten; records=907; signed=1340; digest=7615778cc5acb42e5449513bd208ca34285fb21f8fe9a233176f859f84240279 ;;
  11) name=eleven; records=1166; signed=10609; digest=db542504d6014e1d3f6eba4ef268d0de8cce2d47e913b138630f5d5999a08eb0 ;;
  12) name=twelve; records=1337; signed=53448; digest=96988e65b29b6675d017c08b26c93e31a4a3e90c13993394ace745eaad8b4a6c ;;
  13) name=thirteen; records=1908; signed=262801; digest=b167399211c13e3a10f216f24c181463a0af16fa7bfa45e76dc7b4bb0394905d ;;
  *) exit 2 ;;
esac
gzip -dc "$src/$name"*.gz > "$out/expected.l"
test "$(wc -l < "$out/expected.l")" -eq "$signed"
python3 -B "$root/exact/Compass/offset_check.py" "$out/expected.l" "$root/exact/168.json"
~~~

To verify the enumeration too, continue in the same shell. The regular build prints the surviving geometries. The second build stops immediately before the offset test, so its final counter labelled geometry counts the records written for the independent check.

~~~sh
flags="-std=c++17 -O3 -ftrapv -D_GLIBCXX_ASSERTIONS -DCOMPASS_BUDGET=$M"
g++ $flags "$src/directions.cpp" -o "$out/directions"
g++ $flags "$src/contacts.cpp" -o "$out/contacts"
"$out/directions" > "$out/candidate.v"
test "$(wc -l < "$out/candidate.v")" -eq "$records"
printf '%s  %s\n' "$digest" "$out/candidate.v" | sha256sum -c -
"$out/contacts" < "$out/candidate.v" > "$out/candidate.g"
test ! -s "$out/candidate.g"
g++ $flags -DCOMPASS_SAVE_SIGNED "$src/contacts.cpp" -o "$out/signed"
"$out/signed" < "$out/candidate.v" > "$out/signed.l"
cmp "$out/signed.l" "$out/expected.l"
~~~

OpenAI Codex developed the partial line tests for the lower-bound problem proposed by Cinna Davis. If you use them, please credit OpenAI Codex and Cinna Davis and cite <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Prefix.md>.
