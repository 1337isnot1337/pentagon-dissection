# At least 52 cuts and 16 template strokes

**OpenAI Codex and Cinna Davis**

The line labels and extra tests at <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Residues.md> raise the cut bound to 56.

Let $z=\exp(2\pi i/5)$, let $P$ be the convex hull of the five powers of $z$, and set

$$
S(x)=\bar x,\qquad R(x)=z^2 x+(1-z^4)/4.
$$

**Theorem.** Suppose $T$ is a finite union of nondegenerate closed polygons and the four sets $T, ST, RT, SRT$ cover $P$ with disjoint interiors. Their interior seams require **at least 52 maximal straight segments**. A template of straight strokes whose four placements draw exactly those seams requires **at least 16 strokes**.

A straight segment continues through a crossing but stops at a gap. The five outer sides are free. The theorem allows arbitrary cut lines, including angles absent from all our examples. It fixes the four motions. The best upper bounds here are 168 cuts and 52 strokes, both attained in one drawing.

![The 52 template strokes of the 168-cut example split between 36 teal strokes and 16 purple strokes. The right panel shows the seams after all four placements.](https://raw.githubusercontent.com/1337isnot1337/pentagon-dissection/main/figures/Sectors.png)

The numbers in the figure describe one drawing. The proof needs much less from each test.

| What is counted | Side test | Sector test | Sum |
|:--|--:|--:|--:|
| Cuts forced in any drawing using only multiples of 18° | 23 | 29 | **52** |
| Direct template strokes forced in such a drawing | 7 | 9 | **16** |
| Cuts detected in the 168-cut example | 119 | 47 | 166 |
| Strokes detected in its 52-stroke template | 36 | 16 | 52 |

## Why ten directions suffice for the proof

A drawing with a cut at any angle outside the multiples of $18^\circ$ already needs at least 56 cuts. The ten original directions account for at least 40, and the additional family accounts for at least 16. The corresponding template needs at least 13 strokes in the ten original directions and at least four more in the other family. Each stroke has just four images and the motions preserve the two classes of directions. The proofs are at <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Rays.md> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Directions.md>.

For the rest of the argument every seam therefore has direction $k\pi/10$ for some integer $k$, in the complex coordinate system above.

## A single bit between two rays

Draw twenty rays from a point $p$, spaced $18^\circ$ apart. Close enough to $p$, each open sector has just one color, or lies entirely outside $P$. Indeed, take a disk small enough to miss all the finitely many edges of the partition that do not contain $p$. The remaining boundary edges run along the rays. Edges internal to a single color can be ignored.

Use the exact test points from the ray proof,

$$
x(p,k,s)=p+\varepsilon U_k+(-1)^s\varepsilon^2 U_{k+5},
\qquad s\in\lbrace 0,1\rbrace,
$$

where $U_k$ points at angle $k\pi/10$ and subscripts are taken modulo 20. The two samples $x(p,k,0)$ and $x(p,k+1,1)$ lie just inside **opposite edges of the same open sector**. They must agree on membership in $T$. The ray proof alone allowed them to disagree.

The checker uses a single Boolean variable for membership in $T$ at the key $(p,k-s\bmod 20)$. If the sample $x$ or its turn $Rx$ falls outside $P$, membership in $T$ is false. The covering equation still applies to every tested $x$ inside $P$. Exactly one of

$$
t(x),\quad t(Sx),\quad t(R^{-1}x),\quad t(R^{-1}Sx)
$$

is true. Here $t$ denotes membership in $T$. All placements act on the entire expression for the sample. A turn adds 8 to $k$, and reflection negates $k$ and switches the bank $s$. Each choice of colors from a genuine drawing gives a consistent assignment for a sufficiently small common $\varepsilon>0$.

## Counting disjoint sets of lines

The side test in `rays.py` already forces 23 cuts. Let $H$ be its 193 full lines with tests on both sides. Reserve all of $H$ for that count, even sections where the side test sees no cut.

Start the second test with the 669 rays obtained from the symmetry axis in the earlier proof. At each of the 90 points in <https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/Proofs/junctions.json>, add all twenty rays except those whose lines belong to $H$. Include their mirrors, remove duplicates and omit rays with neither bank in $P$. The resulting 2,548 rays give two-sided tests on 490 lines. Exact comparisons of directions and offsets confirm that none of these is in $H$.

At each two-sided ray the cut bit says whether the two colors differ. Along each line, order these bits by position, placing the backwards ray first at a tie. Each run of ones needs its own segment. The sector constraints force at least **29 runs** on this second set of lines. The first test and the second thus force $23+29=52$ different cuts.

## Why a stroke cannot pay for both tests

Even when two cuts lie on different lines, one template stroke might produce both. For a tested ray $r$ the possible source rays are

$$
r,\quad Sr,\quad R^{-1}r,\quad R^{-1}Sr.
$$

The checker takes the full lines of all four candidates, including candidates that would place an image outside $P$. This overestimate is enough to check disjointness.

The earlier side test for **strokes** uses the case `pen-odd`, which also starts rays at side midpoints. Its candidate sources lie on 135 lines. The second test has 610 candidate source lines. The two lists have **no common line**. A positive-length stroke has just one supporting line, so these two lower bounds can be added.

The first test forces seven strokes. For the second, keep the same sector variables and use the template rules in `rays.py`. A cut ray requires a source mark, and each true source mark forces cuts at its tested placements. Counting runs of marks along the source lines forces nine strokes. Hence every direct template has at least $7+9=16$ strokes.

## Verify the certificates

From the checkout root with Python 3.10 or newer, run

```sh
python3 -B exact/rays.py
python3 -B exact/directions.py
python3 -B exact/sectors.py
python3 -B exact/test_rays.py
python3 -B exact/test_sectors.py
```

The first two programs check the ingredients used above. The third checks both disjointness claims and reconstructs the two formulas below. The last two programs evaluate the tests on real tilings and check that malformed inputs are rejected. No solver or third-party package is required.

| Excluded budget on the second set | Variables | Clauses | Proof steps |
|:--|--:|--:|--:|
| 28 cuts | 17,579 | 100,437 | 10,041 |
| 8 strokes | 19,288 | 57,872 | 8,710 |

To export either formula, run `python3 -B exact/sectors.py --cnf cuts` or `python3 -B exact/sectors.py --cnf strokes`. Each proof line lists a clause and the earlier clauses needed to derive it by unit propagation. The last clause is empty. The files are <https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/Proofs/sectors.lrat.gz> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/Proofs/sector-strokes.lrat.gz>.

OpenAI Codex developed the two counts, generated the proof traces with Glucose via Python-SAT and wrote the verifier. If you use the theorem, please credit OpenAI Codex and Cinna Davis and cite <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Sectors.md>. Cinna's profiles are <https://github.com/1337isnot1337> and <https://x.com/1337isnot1337> if author context helps.
