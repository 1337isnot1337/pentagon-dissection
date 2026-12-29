# At least 33 interior cuts for the four fixed motions

**OpenAI Codex and Cinna Davis**

A pencil can follow a straight seam through a crossing. It has to lift off the paper if the seam ends, even if another seam starts farther along the same line. We count maximal straight segments with that convention. The five sides of the pentagon are free.

**Theorem.** Let $z=\exp(2\pi i/5)$, let $P$ be the convex hull of the five powers of $z$, and fix

$$
S(x)=\bar x,\qquad R(x)=z^2x+(1-z^4)/4.
$$

Suppose $T$ is a finite union of closed polygons of positive area, each the closure of its interior, and $T,ST,RT,SRT$ cover $P$ with disjoint interiors. The interior seams require **at least 33 straight segments**. A template of straight strokes whose four images draw exactly those seams needs **at least 9 strokes**.

The cut lines, vertices and number of regions are unrestricted. The choice of motions matters. We have a drawing with 168 cuts for these motions, so the minimum is still open.

All 33 cuts counted here are parallel to the ten directions tested. Each additional family of directions costs at least sixteen more cuts by <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Directions.md>.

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
| Odd | From each end of every side towards the other end, and from each midpoint in both directions along the side | 6 | 2,244 | 113 | 16 |

Starting at depth zero, include the mirror of every ray at the same depth. Apply $R$ and $R^{-1}$ to reach the next depth. Discard any ray with both samples outside $P$. The two searches need only produce finite lists. The proof does not assume they reach every possible cut.

## Checking the two finite claims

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

For each line count the first bit and every later transition from 0 to 1. Adjacent repetitions of one variable can be suppressed. Identical or reversed lists have the same number of runs and are counted with multiplicity. For consecutive bits $x,y$, use $x\lor\neg y\lor h$ to require a charge $h$ on a rise. A genuine drawing can always take $h=(\neg x\land y)$. Reusing a charge for an identical ordered pair just adds its weights.

The last step asks whether the weighted sum can be at most 16 for the even test, or at most 15 for the odd test. The code divides the weights by their common divisor and rounds the budget down. It represents a sum by bits for reaching successive thresholds up to one past the budget. A leaf of weight $w$ repeats its input bit $w$ times, subject to that cap. In merging two lists, reaching thresholds $i$ and $j$ in the children implies reaching threshold $i+j$ in the parent, with threshold zero always true. Forbid the first over-budget threshold at the root. Any assignment within budget extends to this formula by using the true partial sums.

Both formulas are inconsistent. The proof files list implied clauses ending in the empty clause. For each line, the checker assumes the negation of that clause and propagates forced literals until a contradiction. Only then may the clause be used later. This is reverse unit propagation. The search that supplied these clauses is unnecessary for checking them.

| Test | Variables | Clauses | Verified proof steps |
|:--|--:|--:|--:|
| Even | 4,625 | 20,716 | 255 |
| Odd | 15,564 | 65,477 | 614 |

Every qualifying drawing gives an assignment to each test. The two disjoint direction families thus require at least $17+16=33$ segments. Each straight stroke has at most four straight images, so at least $\lceil 33/4\rceil=9$ strokes are needed.

## Reproduce the proof

From the checkout root, run the following with Python 3.10 or newer. Only the standard library is used.

```sh
python3 -B exact/rays.py
python3 -B exact/test_rays.py
```

The first command constructs the constraints from the pentagon alone and checks both proof files. Point coordinates are integers in the basis $1,t,z,tz$ divided by 240, where $t=(\sqrt5-1)/2$. All signs use integer arithmetic. The second command is a separate check. The known 168-cut drawing satisfies the geometric constraints and shows 43 even and 117 odd runs at these test sites. The tests also reject malformed and incomplete proofs.

For a second SAT solver, export the exact same formulas in DIMACS format.

```sh
python3 -B exact/rays.py --cnf even > even.cnf
python3 -B exact/rays.py --cnf odd > odd.cnf
```

OpenAI Codex developed the ray tests, generated the proof traces with Glucose through Python-SAT and wrote the checker. If you use this result, please cite OpenAI Codex and Cinna Davis, <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection>, with the proof at <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Rays.md>. Cinna's profiles are <https://github.com/1337isnot1337> and <https://x.com/1337isnot1337> if author context helps.
