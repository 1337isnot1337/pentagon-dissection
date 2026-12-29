# A new direction costs at least sixteen lines

**OpenAI Codex and Cinna Davis**

The 168-cut example uses ten directions, spaced 18° apart. Rotating and reflecting a new direction would give another family of ten possible directions. A drawing that uses even one of them must contain **at least sixteen distinct supporting lines** in that family, including the first line.

More precisely, take $z=\exp(2\pi i/5)$, $P=\operatorname{conv}\lbrace 1,z,z^2,z^3,z^4\rbrace$, $S(x)=\bar x$ and $R(x)=z^2x+(1-z^4)/4$. The four copies $T,ST,RT,SRT$ of a finite union of nondegenerate closed polygons cover $P$ with disjoint interiors. Directions are taken modulo $180^\circ$. Group them under rotation by $144^\circ$ and reflection across the real axis.

**Theorem.** If $q$ different families outside the multiples of $18^\circ$ occur among the seams, the total number of straight interior cuts is at least $40+16q$.

The first 40 come from tests along the ten original directions, proved at <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Rays.md>. For example, any drawing with fewer than 56 cuts would have to use only multiples of $18^\circ$. This restriction says nothing about where the lines have to pass.

The sixteen-line contribution of a new family is sharp at every angle outside the original directions. An explicit triangle exchange attains it at <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Exchange.md>.

## A two-color boundary

Let $f$ be the indicator of $T$ and $u$ that of $U=T\cup RT$. Use the same letter $R$ for the operation on functions taking $f(x)$ to $f(R^{-1}x)$. Away from edges,

$$
u=(1+R)f,\qquad 2f=(1-R+R^2-R^3+R^4)u.
$$

The second identity follows by multiplication and $R^5=1$.

Fix a family outside the multiples of $18^\circ$. On any line $L$ of this family, look at the two one-sided values of $u$ and write $g_L=1$ where they differ and $g_L=0$ elsewhere. Ignore the finitely many endpoints and crossings. These functions have bounded support. Call a line **active** if $g_L=1$ on an interval. No line of this family can contain a pentagon side, so every active line contains an interior seam.

If any four-color seam uses the family then at least one line is active. Indeed, pulling the seam back by a placement of an adjacent color gives a jump of $f$ in the same family. The second identity requires a jump of $u$ on at least one of the five rotated lines. There are only finitely many active lines, since the drawing is polygonal.

Two facts control how the lines occur.

1. $g_{S L}(Sx)=g_L(x)$ almost everywhere on $L$. Inside the pentagon, reflection interchanges $U$ and its complement away from edges. Outside, both indicators vanish.
2. The five functions $g_{R^j L}(R^j x)$, for $j=0,\ldots,4$, sum to zero modulo two almost everywhere on $L$. The jump of $u$ modulo two is the sum of the jumps of $f$ and $Rf$ modulo two. Adding all five rotations counts each jump of $f$ twice.

Thus an orbit of lines under $R$ cannot have just one active line. If it has exactly two, rotating one onto the other carries its whole jump function to the other, up to finitely many points.

## A graph of lines

A direction $\theta$ in our family gives five distinct rotated directions. Their five reflections form a disjoint set, since $-\theta=\theta+144^\circ j$ modulo $180^\circ$ would make $\theta$ a multiple of $18^\circ$.

Make a bipartite graph with one vertex for each $R$-orbit containing an active line. The two sets of directions supply its two sides. For each mirror pair of active lines, put one edge between their orbits. Each active line belongs to precisely one edge, so there are twice as many active lines as edges. Every vertex has degree at least two.

To check the shortest possible cycles, write $\lambda=z^2$, $o=(1+z^2)/4$, $v=o-\bar o$. Use coordinates relative to $\bar o$. In these coordinates the two rotations have the forms

$$
R^a(w)=\lambda^a w+(1-\lambda^a)v,\qquad
SR^bS(w)=\lambda^{-b}w.
$$

### No parallel edges

If there were two edges between the same vertices, one could start at one active line, rotate by $R^a$ to the other at that vertex, reflect, rotate by $R^b$ and reflect back to the starting line. Here $a,b$ are nonzero modulo five. Returning to the original direction forces $a=b$ modulo five. The composition is translation by

$$
(\lambda^{-a}-1)v.
$$

This is nonzero and parallel to $z^{-a}$, since $v$ is purely imaginary. A nonzero translation preserves a line only if it is parallel to the line. The direction of this translation is a multiple of $18^\circ$, which excludes our starting line.

### Four edges cannot suffice

A simple bipartite graph of minimum degree two with at most five edges has at most two vertices on each side. If nonempty it must therefore be a four-cycle.

On this cycle all vertices have degree two. Follow one full lap, alternating a turn within each orbit and a reflection across each edge. By the two jump identities, the jump function comes back to itself after this transport. If the turns in order are $R^a,R^b,R^c,R^d$, then each exponent is nonzero modulo five and $a-b+c-d=0$ modulo five. Direct composition gives a translation by

$$
(\lambda^{-a}+\lambda^{-d}-1-\lambda^{b-a})v.
$$

This displacement cannot vanish. Two pairs of fifth roots with equal sums would give chords of the same circle with the same midpoint. The midpoint is nonzero because no two fifth roots are antipodal. It determines the unordered pair uniquely, including the case of a repeated point. Neither $\lambda^{-a}$ nor $\lambda^{-d}$ equals 1.

The translation would have to preserve the starting line and carry its nonzero jump function to itself almost everywhere. This is impossible for a function with bounded support that is nonzero on an interval. Equivalently, iterating the translation eventually moves that interval entirely beyond the support.

So the graph has at least six edges. This proves the first twelve lines using only the boundary of $U$.

## Counting the seams inside each group

Now add the remaining supporting lines of actual seams in this direction family. These are lines carrying a four-color seam but no jump in $u$. Reflection again pairs them, and each pair adds an edge to the graph. Add vertices for any new rotation orbits. The no-parallel-edges proof used just the lines, so the enlarged graph is still simple and bipartite. Call the original edges **active**. In counting active degrees, ignore the new edges.

We need two observations.

**Neighbors.** In a rotation orbit the five lines have indices modulo five, with $R$ increasing the index by one. Each active line has an actual seam line at one of its two neighboring indices. Indeed, a jump of $u=f+Rf$ requires a jump of $f$ or $Rf$. In the first case the next line carries a jump of $Rf$. In the second case the previous line carries a jump of $f$. Either is an actual seam, since none of the directions in question can be a pentagon side.

**Opposite steps.** Call a turn within an orbit short if its exponent is $\pm1$ modulo five and long if it is $\pm2$. In any four-cycle of the enlarged graph, opposite steps have different types. To see this, reuse the four-step displacement formula with $a-b+c-d=0$ modulo five. If opposite steps $a,c$ had the same type then $c=-a$ or $c=a$. In these two cases the displacement divided by $v$ factors, respectively, as

$$
(\lambda^{-a}-1)(1-\lambda^b)
\quad\text{or}\quad
(\lambda^{-a}-1)(1+\lambda^{a-d}).
$$

Every nonzero sum or difference of two fifth roots has argument a multiple of $18^\circ$, by factoring out the exponential of their average angle. Also $v$ is purely imaginary. The displacement is nonzero, so a line it preserves would have direction a multiple of $18^\circ$. This is excluded. Starting the walk one step later gives the same conclusion for $b,d$.

![Three graphs of mirror pairs, with long and short turns marked. The dashed chord in the last graph would create a forbidden four-cycle.](https://raw.githubusercontent.com/1337isnot1337/pentagon-dissection/main/figures/Line-graphs.png)

### Seven active edges

Suppose for contradiction that there are at most seven edges in total. With seven active edges there can be no further edges. Each side of the active graph has at most three vertices by minimum degree two, and both must have three to hold seven edges. This is the complete three-by-three bipartite graph with two disjoint edges removed. It consists of two four-cycles sharing one edge.

All degree-two vertices have short steps by the neighbor observation. In each four-cycle the steps at the ends of the shared edge must therefore be long, since their opposites are short. At either end, both other incident lines are two indices away from the shared one. That leaves the shared line with no neighbor.

### Six active edges

With six active edges the graph after discarding isolated vertices is either the complete two-by-three bipartite graph or a six-cycle. The first is impossible. Any two of its three degree-two vertices occur opposite each other in a four-cycle. Three steps cannot be pairwise different in type.

On a six-cycle of active edges, transport the jump support around the cycle as before. Every active degree is two, even if one extra edge is present. A lap must give the identity, since it preserves a line and its nonzero bounded jump support. In particular its translation is zero.

Write the turns in order as $a,b,c,d,e,f$. Starting with $s_0=0$, form the successive partial sums of $-a,b,-c,d,-e,f$ modulo five. We have $s_6=0$ by the direction. Composing the three pairs of rotations shows that the translation divided by $v$ is

$$
\lambda^{s_1}+\lambda^{s_3}+\lambda^{s_5}
-\lambda^{s_0}-\lambda^{s_2}-\lambda^{s_4}.
$$

The two triples of exponents must agree as multisets. Indeed the only rational relation among the five powers of $\lambda$ is a multiple of their sum, and here the sum of the coefficients is zero. This follows from the irreducibility of $1+X+X^2+X^3+X^4$, for instance by translating $X$ by one and applying Eisenstein at five.

Adjacent residues are distinct. Each even position must match an odd position, so it can only match its opposite. The residues therefore repeat a triangle of three distinct residues. They cannot all be neighbors in a five-cycle. There are at least two long steps, in opposite positions.

Each long step at an active degree-two vertex needs another incident edge to provide neighbors. With at most one extra edge, exactly two steps can be long, and the extra edge must join those opposite vertices. At each end it must use the unique middle index adjacent to both active indices. The extra edge and three successive edges of the six-cycle now form a four-cycle with all four steps short. This contradicts the opposite-step observation.

There must be at least eight edges, hence **sixteen supporting lines**. Different direction families are disjoint, so their contributions add.

## Exact check

The short compositions can also be checked with integer and rational arithmetic in $\mathbb Q(\sqrt5)$. From the checkout root run

```sh
python3 -B exact/directions.py
```

This tests all four possible two-step walks and all 52 four-step walks that return to the starting direction. Of the latter, 16 have displacements outside the ten directions. Each has opposite steps of different types. The script also checks all 4,096 six-step words. The twelve identities each have an opposite pair of long steps.

Gemini 4 Neon research assistants proposed the line graph, the transport argument and the sixteen-line bound. OpenAI Codex developed the neighbor and factorization proof above and wrote the exact tests. If you use this result, please cite OpenAI Codex and Cinna Davis, <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Directions.md>. Cinna's profiles are <https://github.com/1337isnot1337> and <https://x.com/1337isnot1337> if author context helps.
