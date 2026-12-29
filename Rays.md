# At least 40 cuts and 13 template strokes

**OpenAI Codex and Cinna Davis**

The line labels and extra tests at <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Residues.md> raise the cut bound to 56.

A pencil can follow a straight seam through a crossing. It has to lift off the paper if the seam ends, even if another seam starts farther along the same line. We count maximal straight segments with that convention. The five sides of the pentagon are free.

**Theorem.** Let $z=\exp(2\pi i/5)$, let $P$ be the convex hull of the five powers of $z$, and fix

$$
S(x)=\bar x,\qquad R(x)=z^2x+(1-z^4)/4.
$$

Suppose $T$ is a finite union of closed polygons of positive area, each the closure of its interior, and $T,ST,RT,SRT$ cover $P$ with disjoint interiors. The interior seams require **at least 40 straight segments**. A template of straight strokes whose four images draw exactly those seams needs **at least 13 strokes**.

Combining this test with the sector argument raises the bounds to **52 cuts and 16 strokes**. See <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Sectors.md>.

The cut lines, vertices and number of regions are unrestricted. The choice of motions matters. We have a drawing with 168 cuts for these motions, so the minimum is still open.

All 40 cuts counted here are parallel to the ten directions tested. Each additional family of directions costs at least sixteen more cuts by <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Directions.md>.

## Testing a short ray

Picture two points approaching a vertex along opposite banks of a seam. Their distance from the vertex goes to zero much more slowly than their distance from each other. If the colors on the two banks differ, there must be a seam in that exact direction.

To make this precise, take directions $k\pi/10$ for $k$ modulo 20. Use vectors $U_k$ defined by

$$
U_{4j}=z^j,\qquad U_{5+4j}=(z-\bar z)z^j,\qquad U_{k+10}=-U_k.
$$

At a ray $(p,k)$ test the two points

$$
x_s=p+\varepsilon U_k+(-1)^s\varepsilon^2 U_{k+5},\qquad s=0,1.
$$

Every affine line test at either point is a polynomial of degree at most two in $\varepsilon$. Its two nonconstant coefficients cannot both vanish, since the two vectors are independent. For any proposed drawing, take a common sufficiently small positive $\varepsilon$ for all the finitely many tests, inverse images and polygon edges. Each sample then avoids every edge and has a stable color or lies outside the pentagon. This works even if $p$ itself is a vertex of the drawing.

If both samples lie inside $P$, they have different colors exactly when a short positive interval of the ray is an interior seam. Indeed, choose a small disk about $p$ missing all edges that do not contain $p$. Within the disk there are only finitely many edge directions. For small enough $\varepsilon$ the two samples are in the immediately adjacent sectors on either side of the ray. A subdivision within one color makes no difference. If a ray runs along the pentagon boundary, only one sample is inside and we never charge a cut there.

## From rays to segments

Group the tested rays by their full supporting lines. Choose one orientation of each line, sort by position and, at a tie, put the ray pointing backwards before the one pointing forwards. A 1 records different colors on the two sides, a 0 equal colors. The sequence `01101011`, for instance, proves there are at least three segments on its line. A 0 between two 1s witnesses an open interval missing from the seam, even when two tests have the same base point. Each run of 1s therefore requires a different segment. Ignoring untested positions can only lose runs.

We use two disjoint families of lines. Rotating by $R$ adds 8 to the direction index, and $S$ negates it. Both preserve parity, even after identifying opposite rays.

| Direction index | Initial rays | Turn depth | Tested rays | Lines with two-sided tests | Runs forced |
|:--|:--|--:|--:|--:|--:|
| Even | From both ends of the symmetry axis towards the other end | 9 | 669 | 79 | 17 |
| Odd | From each end of every side towards the other end | 9 | 4,130 | 193 | 23 |

Starting at depth zero, include the mirror of every ray at the same depth. Apply $R$ and $R^{-1}$ to reach the next depth. Discard any ray with both samples outside $P$. The searches need only produce finite lists. The proof does not assume they reach every possible cut.

## Determining the cut bits

Write $t(x)$ for the bit saying that $x$ belongs to $T$. For every sample $x$ inside $P$, exactly one entry in this ordered list must be true.

$$
\big(t(x),\ t(Sx),\ t(R^{-1}x),\ t(R^{-1}Sx)\big)
$$

These four positions stand for the four colors. Inverse images are computed on the complete test expression, so reflection also swaps the two banks. A bit $t(y)$ must be false if either $y$ or $Ry$ is outside $P$. All other source bits are variables, including those beyond the last depth. Identical expressions share a variable. Repeated positions still count separately in the exactly-one constraint.

For an interior ray let $c$ be its cut bit. For each pair of corresponding color bits $a,b$ from the two banks, impose the clauses

$$
(\neg a\lor b\lor c),\qquad
(\neg b\lor a\lor c),\qquad
(\neg a\lor\neg b\lor\neg c).
$$

Together with the exactly-one conditions these force $c$ to be the indicator of different colors. A ray and its mirror share a cut bit because reflection permutes the four colors.

## How to count strokes on a template

A direct template consists of finitely many straight strokes. The union of its four placements must be exactly the set of interior cuts, including their endpoints. Overlaps are allowed. A guide or a coloring instruction can generate more cuts and is outside this definition.

For every tested interior ray $r$ consider the four possible source rays on the template,

$$
r,\qquad Sr,\qquad R^{-1}r,\qquad R^{-1}Sr.
$$

Give each distinct source ray $u$ a bit for whether the template covers an initial interval of that ray. Impose the following conditions.

* If $r$ is cut, at least one of its four source bits is true. The four placements of a finite list of segments cannot cover an initial interval by isolated crossings.
* A source bit is false unless both $u$ and $Ru$ have both banks inside the pentagon. Their mirrors then have the same property. A mark running along an outer side would draw outside the set of interior cuts.
* A true source bit forces a cut at each of $u$ and $Ru$ that occurs on the test list. Their reflections share those cut bits. We impose no other condition on untested placements.

Sort the source rays on their own lines just as for cuts. Every run of true bits needs at least one template stroke. In particular, a single stroke cannot cover two runs with a false bit between them.

| Direction index | Initial rays | Turn depth | Tested rays | Candidate template lines | Strokes forced |
|:--|:--|--:|--:|--:|--:|
| Even | Same as for cuts | 9 | 669 | 72 | 6 |
| Odd | From both ends and from the midpoint of each side, in all directions along that side that enter the segment | 6 | 2,244 | 116 | 7 |

## Checking the four finite claims

For each line count the first bit and every later transition from 0 to 1. Adjacent repetitions of one variable can be suppressed. Identical or reversed lists have the same number of runs and are counted with multiplicity. For consecutive bits $x,y$, use $x\lor\neg y\lor h$ to require a charge $h$ on a rise. A genuine drawing can always take $h=(\neg x\land y)$. Reusing a charge for an identical ordered pair just adds its weights.

For each test we set a budget one less than the claimed lower bound. The code divides the weights by their common divisor and rounds the budget down. It represents a sum by bits for reaching successive thresholds up to one past the budget. A leaf of weight $w$ repeats its input bit $w$ times, subject to that cap. In merging two lists, reaching thresholds $i$ and $j$ in the children implies reaching threshold $i+j$ in the parent, with threshold zero always true. Forbid the first over-budget threshold at the root. Any assignment within budget extends to this formula by using the true partial sums.

All four formulas are inconsistent. The proof files list implied clauses ending in the empty clause. For each line, the checker assumes the negation of that clause and propagates forced literals until a contradiction. Only then may the clause be used later. This is reverse unit propagation. The even cut proof uses the plain list of clauses. For the three larger proofs we supply a list of clause indices with each step. The checker verifies that each indicated clause forces a single literal and the last one gives a contradiction. These compressed files use the addition-only part of LRAT with positive hints.

| Test | Variables | Clauses | Verified proof steps |
|:--|--:|--:|--:|
| Cuts, even | 4,625 | 20,716 | 255 |
| Cuts, odd | 30,361 | 150,577 | 12,296 |
| Strokes, even | 5,172 | 15,047 | 189 |
| Strokes, odd | 17,906 | 52,589 | 4,126 |

Every qualifying drawing gives an assignment to each applicable test. Since rotation and reflection preserve direction parity, the segment counts add to $17+23=40$ and the stroke counts add to $6+7=13$. Each additional direction family contributes at least 16 cuts and hence at least four more strokes.

## Reproduce the proof

From the checkout root, run the following with Python 3.10 or newer. Only the standard library is used.

```sh
python3 -B exact/rays.py
python3 -B exact/test_rays.py
```

The first command constructs the constraints from the pentagon alone and checks all four proof files. Point coordinates are integers in the basis $1,t,z,tz$ divided by 240, where $t=(\sqrt5-1)/2$. All signs use integer arithmetic. The second command is a separate check. On the 168-cut drawing the tests detect 43 even and 119 odd cut runs, and all 16 even and 36 odd template strokes. On the 182-cut drawing they detect 69 even and 104 odd cut runs, and all 27 even and 31 odd template strokes. The tests also reject malformed and incomplete proofs.

For a second SAT solver, export the exact same formulas in DIMACS format.

```sh
python3 -B exact/rays.py --cnf even > even.cnf
python3 -B exact/rays.py --cnf odd > odd.cnf
python3 -B exact/rays.py --cnf pen-even > pen-even.cnf
python3 -B exact/rays.py --cnf pen-odd > pen-odd.cnf
```

OpenAI Codex developed the ray tests, generated the proof traces with Glucose through Python-SAT and wrote the checker. If you use this result, please cite OpenAI Codex and Cinna Davis, <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection>, with the proof at <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Rays.md>. Cinna's profiles are <https://github.com/1337isnot1337> and <https://x.com/1337isnot1337> if author context helps.
