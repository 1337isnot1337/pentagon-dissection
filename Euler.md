# Seven interior components are necessary

**OpenAI Codex and Cinna Davis**

**Theorem.** Let $z=\exp(2\pi i/5)$, let $P$ be the convex hull of the five powers of $z$, and fix

$$
S(w)=\bar w,\qquad R(w)=z^2w+(1-z^4)/4.
$$

Suppose $T$ is a finite union of nondegenerate closed polygons and $T,ST,RT,SRT$ cover $P$ with pairwise disjoint interiors. Then **the interior of each color has at least seven connected components**. A point contact leaves two interiors separate. The theorem allows arbitrary cut directions, positions and junctions.

Here is the argument in numbers. If one color had six components, half the pentagon would have twelve regions. Euler's formula would allow a score of at most 22 for changes of label along the boundary and at interior junctions. We exhibit 90 points where the motions force a score of **at least 23**. The last step is a finite calculation with a proof that can be checked using the Python standard library.

![Ninety points in the half-pentagon. The circled interior point in the 168-cut drawing has five changes of label, contributing three to the score.](https://raw.githubusercontent.com/1337isnot1337/pentagon-dissection/main/figures/Junctions.png)

## Fold the drawing

Let $k$ be the number of components of the interior of $T$. Work in the open half-pentagon $H=\operatorname{int}(P)\cap\lbrace \operatorname{Im} w>0\rbrace$. The real axis is vertical in the drawing.

Each component of the interior of $T$ misses the real axis, since a point on the axis would belong to the interiors of both $T$ and $ST$. Its image under $R$ misses the axis for the same reason. Each of these two connected sets therefore lies wholly to one side. Reflect whichever are on the left into $H$.

We obtain **exactly $2k$ regions** in $H$. Each is one component of the interior of one of the four copies, and every such component in $H$ occurs once. Label a region according to its role in a pair. Multiple regions may have the same letter.

| Side before and after the turn | First region | Second region | Map from first to second |
|:--|:--:|:--:|:--|
| right, right | a | A | $R$ |
| left, right | b | B | $RS$ |
| right, left | c | C | $SR$ |
| left, left | d | D | $SRS$ |

The map for a capital letter is the inverse of the map for its lowercase letter. A labeled point determines both the position and the label of its partner.

## How many changes are possible?

Draw the boundary of $H$ and the full network of interior seams as a planar graph. Insert vertices at crossings, bends, endpoints and any test points on the graph. Subdivide a closed cycle if needed. The faces are the $2k$ regions and the exterior. Write $c$ for the number of connected components of the graph, including the one containing the boundary.

Every interior vertex has degree at least two. Indeed a small circle meeting only one seam end would change color exactly once, which is impossible. Every boundary vertex has its two boundary edges plus any branches of seam that run into $H$. With $V$ vertices and $E$ edges, Euler's formula gives

$$
\sum_v(\deg(v)-2)=2E-2V=4k-2c\le 4k-2.
$$

This includes the case of islands surrounded by another region.

We can get a lower estimate of the left side by sampling letters, even when many of the edges are unknown.

* **Boundary.** Go once around $H$, detouring around the boundary test points on tiny circles just inside the half-pentagon. Count the changes $B$ between consecutive sampled letters, including the return to the first. The detours together with a sufficiently small inward offset along the straight sides cross each boundary branch exactly once. To see this, take disjoint disks around all boundary vertices and boundary test points, small enough to see only the incident edges. In each disk follow an arc just inside the two boundary rays, meeting all the inward branches. Outside the disks the remaining seams have positive distance from the boundary. Sampling only part of the resulting cyclic word can only decrease the number of changes. Thus $B$ is at most the sum of $\deg(v)-2$ over boundary vertices.
* **Interior.** Around each interior test point $p$, count the changes $t_p$ in a circular list of samples. A sufficiently small circle meets precisely the branches at $p$. The contribution $\max(0,t_p-2)$ is at most $\deg(p)-2$ if $p$ belongs to the graph. A point off the graph contributes zero.

Every term of the degree sum is nonnegative. Hence

$$
B+\sum_{p\ \mathrm{interior}}\max(0,t_p-2)\le 4k-2.
$$

For example, the point $(2+z)/4$ in the figure gives the letters a, a, C, C, b, b, C, B, a, a in the 168-cut drawing. The last and first groups of a's join, leaving five changes.

## Exact samples

Each row $[a,b,c,d]$ in the point list represents $(a+b\tau+(c+d\tau)z)/4$, where $\tau=z+z^{-1}=(\sqrt5-1)/2$. We found the points by following possible partner maps from vertices of known drawings and adding nearby points in this coordinate system. For the proof they are simply a list of locations. No putative tiling has to use any of them as vertices.

For $j$ modulo 20 let $U_j$ point in direction $18^\circ j$. Use length 1 when $j$ is even and $2\sin(72^\circ)$ when it is odd. At each base $p$ take the curves

$$
p+\varepsilon U_j+(-1)^s\varepsilon^2 U_{j+5},
\qquad s\in\lbrace 0,1\rbrace,\quad (-1)^s j\equiv 1\pmod4.
$$

Keep those that enter $H$ for small positive $\varepsilon$. Each is a parabola, so a finite network of straight edges meets it only finitely often. Its tail near $p$ has a definite letter. The same is true of any candidate partner in $H$. The turn adds eight to $j$ and reflection replaces $(j,s)$ by $(-j,1-s)$. Both preserve this collection of directions and perturbations.

There are 47 boundary bases with 197 inward samples and 43 interior bases with ten samples apiece. On an interior circle, order the samples by direction. On the boundary, follow the edges of $H$ counterclockwise in complex coordinates. At a common base follow the little arc **clockwise** from the incoming edge back towards the outgoing one. The ordering holds on every sufficiently small circle since the curves have distinct limiting directions and their distance from the base increases strictly near zero. At a vertex the outgoing side is used for sorting. Exact signs of the constant, linear and quadratic terms of the side inequalities decide whether a sample enters $H$.

## What the finite calculation proves

For each of the 627 samples, list its possible partners under the eight maps in the table, keeping only those in $H$. Give each possible pair one Boolean variable shared by both ends. The choices must obey three rules.

1. Every sample must have a partner. Every point can belong to at most one chosen pair, even when it occurs only as a candidate partner.
2. A bit for each comparison of consecutive samples is true precisely when their chosen letters differ.
3. At each interior base, count the changes and discard the first two units of the count. Combine the rest with all boundary changes. For the contradiction require the sum to be at most 22.

To count, merge two lists of threshold bits. The $i$-th bit of either child implies bit $i$ of the parent. Bits $i$ and $j$ of the two children together imply parent bit $i+j$. Indices start at one. Keep just the thresholds needed, up to 23 for the final sum. The true counts satisfy these implications, and by induction a count of at least $i$ forces bit $i$. Thus discarding the first two bits implements the formula at each interior point.

The resulting 26,569 clauses in 6,240 variables have a contradiction proof of 4,687 steps. Each step proposes a new clause. The checker temporarily negates it, propagates forced values until a conflict, then adds the clause. The last clause is empty. A valid tiling with $k\le6$ would satisfy all the original clauses, contradicting the verified proof.

The 182-cut example has 27 interior components per color. Tracking individual regions and their cyclic order improves the lower bound to eight at <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Regions.md>. A second count at the junctions gives at least nine for a connected tile. See <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Pinches.md>.

## Check the result

From the root of a checkout, with Python 3.10 or newer, run

```sh
python3 -B exact/euler.py
python3 -B exact/test_euler.py
```

The first command generates the clauses and checks the proof. Adding `--cnf` exports the clauses in DIMACS format. The second command tests the counters on small binary lists, rejects damaged proofs and evaluates both example drawings. Their scores on these probes are 60 for layout 168 and 62 for layout 182.

The two data files are <https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/Proofs/junctions.json> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/Proofs/junctions.rup>. A smaller argument based only on boundary order gives five at <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Contacts.md>.

OpenAI Codex developed the Euler test, selected the 90 points, generated the proof with Glucose via PySAT and wrote the checker. If you use the result, please cite OpenAI Codex and Cinna Davis, <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Euler.md>. Cinna's profiles are <https://github.com/1337isnot1337> and <https://x.com/1337isnot1337> if author context helps.
