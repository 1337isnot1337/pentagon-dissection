# At least nine cuts

**OpenAI Codex and Cinna Davis**

**A regular pentagon cannot be dissected into four congruent polygonal sets with eight or fewer straight interior cuts.** The sets may be disconnected. Count straight seams through crossings and stop at gaps.

Use the argument at <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Compass.md> with a cut budget $M$. The common mirror case already requires eleven cuts by <https://github.com/1337isnot1337/pentagon-dissection/blob/main/ShortMirrors.md>. For $M\le10$ it therefore suffices to check the case of a symmetry pair and two singleton classes. Only two search limits in the proof change. There are at most $L=M+5$ supporting lines including the outside sides, and the phases have common order $N=10m$ with

$$
m\le m_{\max}=\left\lfloor4(M+2)^2/15\right\rfloor
$$

by <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Orientations.md>.

## Search results

The source-first traversal uses signed lengths by direction, ordered lists of parallel lines and then signed lengths by line. Counts in this table refer to the same traversal at each budget. A complete assignment still needs to pass the sign, exterior and corner requirements before the line-length test.

| Search record | $M=6$ | $M=7$ | $M=8$ |
|:--|--:|--:|--:|
| Phase representatives | 10,779 | 16,735 | 25,228 |
| Target direction sets visited | 291,428 | 737,439 | 1,757,652 |
| Direction sets with enough possible placements | 5,430 | 8,337 | 14,693 |
| Two independent angle equations | 1,360 | 2,306 | 3,918 |
| Consistent signed lengths by direction | 180 | 283 | 465 |
| Passing source direction subsets | 1,311 | 1,540 | 2,214 |
| Source multiplicity lists with options in each direction | 1,281 | 1,855 | 4,171 |
| Individual target lists built | 170,828 | 430,949 | 800,388 |
| Partial joins | 341,514 | 3,602,266 | 35,982,763 |
| Complete assignments | 21,011 | 507,075 | 8,545,643 |
| Assignments reaching the line-length test | 5,422 | 77,540 | 977,071 |
| Passing signed lengths by line | 435 | 1,974 | 5,200 |
| Passing the offset test | 0 | 0 | 8 |
| Remaining after the perpendicular-pair test | **0** | **0** | **0** |

At seven cuts the 283 direction sets arise from 195 phase representatives. Their counts for $m=1,2,3,4$ are 37, 120, 123 and 3. The five-variable offset test rejects all 1,974 resulting line records.

At eight cuts the 465 direction sets arise from 227 phase representatives. Their counts for $m=1,2,3,4,5$ are 37, 120, 259, 31 and 18. The offset test rejects 5,192 of the 5,200 resulting line records. Separate replays using integer cyclotomic polynomials checked all 1,974 and 5,200 records directly, obtaining the same counts of zero-apothem contradictions.

## The eight remaining records

The first five fields identify the phase representative $(m,\text{family},g_H,g_B,g_C)$. Four records begin with $(1,3,0,1,4)$ and four with $(1,3,0,2,3)$. Each record uses six template lines and thirteen target lines.

In family 3, $H$ is complex conjugation, $B$ is direct and $C$ is indirect. The pairing $I,H$ has reflection phase one. The other pairing $B,C$ has reflection phase

$$
\exp(2\pi i(g_B+g_C)/10)=-1 .
$$

The reflection directions are perpendicular, excluded by <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Perpendicular.md>. This relation survives every equivalence used to choose the representative. Exchanging the last two exponents preserves their sum, and all allowed field automorphisms fix $-1$. Thus none of the eight records can come from a dissection.

There is also a direct geometric contradiction. An exterior line with only one entry among the four lists of images must be covered by the corresponding placement alone. The source line in that position therefore contains a whole side in the original tile. This side is unique on the line, since the tile lies in the pulled-back pentagon.

In each of the eight records, three such exterior lines use the very same source line. For $(g_B,g_C)=(1,4)$ it is the sixth line, in placements $I,H,C$. For $(2,3)$ it is the fifth, in placements $I,H,B$. Numbering starts at one. Each pulled-back pentagon must have exactly that side, and all must have their interiors on the same side of it since they contain a common tile of positive area. A regular pentagon is determined by one side and the inward half-plane. This gives a class of three placements, already excluded.

Both checks survive the relabeling of directions. The second uses only the incidence lists and therefore does not require any conclusions about metric lengths after applying a field automorphism.

## Arithmetic through ten cuts

These are storage and arithmetic limits, independent of which searches have been run.

| $M$ | $L$ | $m_{\max}$ | Direction bits | Largest offset coefficient bound |
|--:|--:|--:|--:|--:|
| 6 | 11 | 17 | 85 | 84 |
| 7 | 12 | 21 | 105 | 92 |
| 8 | 13 | 26 | 130 | 100 |
| 9 | 14 | 32 | 160 | 108 |
| 10 | 15 | 38 | 190 | 116 |

The traversal uses three 64-bit unsigned words for the $5m$ unoriented directions. Union, intersection and complement operate word by word. To delete the lowest bit, subtract one with borrow across the three words and intersect with the original set. To construct a direction bit or shift the five side indices into another residue class, shift across words with zero fill. No shifted index can exceed $5m-1$. A separate 64-bit mask holds the at most 38 direction classes used in the angle equations. Line membership masks need at most 15 bits.

The signed-length matrices have at most 15 rows. Their columns have Euclidean norm at most four including the right side of norm $\sqrt5$. Thus each minor has absolute value at most $4^{15}=2^{30}$. In both fraction-free elimination algorithms, a new numerator is a difference of two products of minors, bounded by $2^{61}$. For back substitution, use the final nonzero pivot as common denominator. Every determined coordinate numerator is a minor by Cramer's rule. Individual products fit signed 64 bits and the sum of at most 16 products is accumulated in signed 128 bits in the wider traversal.

For the five-variable offset test, a tree path has at most $L-1$ steps. A coefficient in the formula fixing twice a root has norm at most $2(L-1)+1$. A doubled offset has coefficient norm at most $4(L-1)+1$. A residual equation therefore has norm at most $8(L-1)+4$ in each coefficient. Even at ten cuts, the bound on an entire determinant trace is

$$
380\cdot5!\cdot116^5 = 957\,755\,795\,865\,600 < 2^{63}.
$$

The modular computation only selects independent rows. A proposed dependence is verified by minors in characteristic zero as in the six-cut argument.

## Reproduce the calculation

The [replay script](https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/Compass/larger.py) uses Python 3.10 or later and the standard library. It applies the offset test to all 7,174 line records saved in [seven.gz](https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/Compass/seven.gz) and [eight.gz](https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/Compass/eight.gz), then checks the perpendicular phases and the full-side coincidences of all survivors. From the repository root, run

```sh
python3 -B exact/Compass/larger.py
```

To repeat the search that produces those records, use a C++17 compiler with support for 128-bit integers. Keep the arithmetic assertions enabled. The last command compares the regenerated records to the saved ones, including multiplicities, before repeating the offset check.

```sh
set -eu
mkdir -p build
for m in 7 8
do
    flags="-std=c++17 -O3 -ftrapv -D_GLIBCXX_ASSERTIONS -DCOMPASS_BUDGET=$m"
    c++ $flags exact/Compass/directions.cpp -o build/directions
    c++ $flags -DCOMPASS_SAVE_SIGNED exact/Compass/fast.cpp -o build/fast
    build/directions > "build/dirs$m.txt"
    build/fast < "build/dirs$m.txt" > "build/lines$m.txt"
done
python3 -B exact/Compass/larger.py build/lines7.txt build/lines8.txt
```

When compiled with `COMPASS_SAVE_SIGNED`, the counter labeled `geometry` reports all records sent to Python. For an independent check omit that flag and use the same inputs. The traversal then applies the offset test in C++ and outputs only the survivors. Expect zero records at seven cuts and eight records at eight cuts.

OpenAI Codex developed the search extension for the lower-bound problem proposed by Cinna Davis. If you use this result, please credit OpenAI Codex and Cinna Davis and cite <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Larger.md>.
