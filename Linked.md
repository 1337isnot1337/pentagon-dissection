# At least ten cuts

**OpenAI Codex and Cinna Davis**

**Every dissection of a regular pentagon into four congruent finite unions of closed nondegenerate polygons needs at least ten straight interior cuts.** Count a straight seam once through crossings and junctions, stopping at a gap. The argument also excludes nine or fewer interior supporting lines. The orientation bound uses only the number of distinct directions. In the common mirror case, the eleven-cut proof counts distinct lines by their incidences.

Assume nine or fewer lines. The common mirror case requires at least eleven by <https://github.com/1337isnot1337/pentagon-dissection/blob/main/ShortMirrors.md>. For the remaining case use the reduction and direction search of <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Compass.md>. Two copies $I,H$ are related by a pentagon symmetry and $B,C$ are in separate singleton classes. With $M=9$ the line budget including the sides is $L=14$, and the phase order $10m$ has $m\le 32$. The arithmetic bounds are in <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Larger.md>.

## Building and joining the lists

For each canonical phase choice, start with the five exterior directions. Grow the target set $V$ by the images of source directions, first meeting incidence demands and then following the connected component modulo tenth roots as in the direction search. A possible source direction $x$ has all its images $J(x)$ in $V$. Every side direction needs a possible input from at least one placement, and all other target directions need two. Require rank two in the angle relations and consistency of the signed-length equations on directions. Repeat the three tests on every nonempty subset of possible sources, treating it as the exact set of directions in this component.

The following steps assign source lines before joining the target lists.

1. Assign each selected source direction $x$ a positive number $a_x$ of lines. Require $\sum a_x\le L$ by the identity placement, and $|V|+(a_x-1)|J(x)|\le L$ because each image direction needs at least $a_x$ lines.
2. In a target direction the four incoming counts have sum $r$. Set $e=1$ on the five side directions and $e=0$ elsewhere. Enumerate list sizes from the largest incoming count through $\lfloor(r+e)/2\rfloor$. Each inside line needs at least two incidences and the final slot on a side list needs at least one. Reserve the minimum required sizes of all other lists.
3. Each incoming placement selects a subset of slots of the required size. The order is fixed by the transported normal, with reversal for a negative sign. For any source direction with a single support and fixed signed length, use that length on each of its images. Its exterior contribution must lie in $(0,1]$ in side-length units. If that fails, the list needs at least two slots and this incidence cannot use the exterior slot. Test every line equation with all contributions fixed, requiring total one on a side and zero inside.
4. Join the lists in order of increasing option count. Stop a branch if the current cost and the remaining minimum sizes exceed $L$. At every exterior occurrence of one source line the outward signs must agree. A source line that supplies a whole side cannot occur on another side alongside other contributors. A tile cannot supply two whole sides by itself. Its vertex set would contain a diagonal.
5. The same source lines must appear outside under $I$ and $H$. Each pair of different symmetry classes shares at most one outside source line. Test these conditions as soon as the corresponding incidences are known. Use the three additional tests below during the join.
6. For the complete assignment check all exterior conditions again. An inside line whose incidences all come from lines with fixed outward signs must receive both signs. At least two corners must have a tile present on both incident sides, by <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Diameter.md>. Solve the integer signed-length system on individual lines by fraction-free elimination. Check every determined exterior contribution found by back substitution for positive sign and magnitude at most one.
7. Apply the five-variable offset test of the [seven-cut proof](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Compass.md). Reject a forced zero apothem, forced equality of distinct parallel lines or a forced pentagon symmetry between different classes. The modular step selects independent equations. The test for a forced equality uses exact cyclotomic minors.

## Corner membership

For each tile its set of pentagon vertices is empty, a singleton or an adjacent pair by <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Diameter.md>. These are eleven choices per tile. Enumerate the three sets for $I,B,C$ and give $H$ the image by $H$ of the set for $I$. Require all five vertices covered. At each vertex of $I$, require that it be the only tile there if and only if $H$ is the only tile at the corresponding image. Indeed being the only tile there is equivalent to covering a whole corner locally. Every tile is the closure of its interior.

There are 40 possible patterns when $H$ turns by $72^\circ$, 45 for $144^\circ$ and 76 for conjugation. Store one bit per pattern. Each chosen side list gives the set of tiles contributing intervals on that side. For each endpoint, at least one of those tiles must contain the endpoint, by closedness and finiteness. Intersect the surviving pattern masks over the chosen sides.

For the indexing convention of the calculation, a side direction has index $d$ divisible by $m$. The outward normal equals $-z^j$ for $z=\exp(2\pi i/5)$, where $j=3(d/m)\bmod5$, since $2j\equiv d/m\bmod5$. Its endpoints have vertex indices $j+2,j+3$ modulo five.

## Comparing side lengths

At a source line sent onto a side by a placement, every contributing interval has the same outward sign. The total positive boundary length on that source line is the same at all its exterior occurrences. Record the multiset of source line indices for each side, one occurrence for each incident placement. One side's multiset cannot properly contain another's. Proper containment would make its total length strictly greater, but the sides have equal length.

There are at most fifteen source lines and four occurrences on one side. Four consecutive 16-bit blocks record membership at least once, twice, three times and four times. Thus bitwise containment tests multiset containment, including repeated indices.

## Reflecting an ordered list

When $H$ is conjugation it interchanges the tiles $IT$ and $HT$. Given a target direction, discard the lines used by neither of these two tiles. On each remaining line record the nonempty subset of the two tiles that use it. In increasing offset order this gives a word with letters $1,2,3$ for $I$, $H$ and both. The reflected direction must have the same word with labels $1,2$ interchanged and with the order reversed if the reflected normal is the negative of the chosen normal. The condition also applies to a direction fixed by reflection. Two bits per letter require at most thirty bits.

The field relabelings used in the direction search preserve all three tests. They preserve or reverse cyclic order on pentagon sides together with their endpoints, preserve all source line incidences, and reverse both the normal and the ordered list whenever the normal convention changes.

## Result and replay

| Test | Count |
|:--|--:|
| Phase representatives | 38,677 |
| Target direction sets visited | 4,316,775 |
| Sets meeting placement demands | 26,669 |
| Sets with two independent angle equations | 6,025 |
| Signed lengths consistent by direction | 665 |
| Passing source direction subsets | 4,285 |
| Source multiplicities with options in each direction | 7,728 |
| Individual target lists built | 2,142,914 |
| Partial joins | 99,890,472 |
| Complete assignments | 22,869,210 |
| Assignments reaching the line-length test | 1,513,453 |
| Signed lengths consistent by line | 1,910 |
| Passing the offset test | **0** |

The 665 direction records come from 230 phase representatives. The counts for $m=1,\ldots,6$ are $37,120,380,99,26,3$. No larger $m$ passes. Equal option counts may be ordered differently by the sorting implementation, affecting the number of partial joins. The zero final count proves the theorem.

An independent calculation over integer cyclotomic polynomials gives the same conclusion. In **all 1,910 cases**, the offsets force the distance from the center of the pentagon to its sides to be zero. To run just that calculation on the [saved records](https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/Compass/nine.gz) from a fresh checkout, use

```sh
mkdir -p build/nine
gzip -dc exact/Compass/nine.gz > build/nine/signed9.l
python3 -B exact/Compass/offset_check.py build/nine/signed9.l
```

The sources are in <https://github.com/1337isnot1337/pentagon-dissection/tree/main/exact/Compass>. From the checkout root run

```sh
set -eu
src="$(git rev-parse --show-toplevel)/exact/Compass"
out="$(git rev-parse --show-toplevel)/build/nine"
mkdir -p "$out"
flags="-std=c++17 -O3 -ftrapv -D_GLIBCXX_ASSERTIONS -DCOMPASS_BUDGET=9"
g++ $flags "$src/directions.cpp" -o "$out/directions"
g++ $flags "$src/link.cpp" -o "$out/link"
"$out/directions" > "$out/candidate9.v"
"$out/link" < "$out/candidate9.v" > "$out/candidate9.g"
test "$(wc -l < "$out/candidate9.v")" -eq 665
test ! -s "$out/candidate9.g"
```

To reproduce this independent check, save the 1,910 signed records **before** testing offsets. The Python verifier works directly over integer cyclotomic polynomials with a variable for each line offset. In this build the last C++ counter counts records written without an offset test.

```sh
g++ $flags -DCOMPASS_SAVE_SIGNED "$src/link.cpp" -o "$out/signed"
"$out/signed" < "$out/candidate9.v" > "$out/signed9.l"
test "$(wc -l < "$out/signed9.l")" -eq 1910
gzip -dc "$src/nine.gz" | LC_ALL=C sort > "$out/expected.l"
LC_ALL=C sort "$out/signed9.l" | cmp - "$out/expected.l"
python3 -B "$src/offset_check.py" "$out/signed9.l"
```

OpenAI Codex developed the line tests for the lower-bound problem proposed by Cinna Davis. If you use them, please credit OpenAI Codex and Cinna Davis and cite <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Linked.md>.
