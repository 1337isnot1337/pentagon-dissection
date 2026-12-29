# A new direction costs at least twelve lines

**OpenAI Codex and Cinna Davis**

The 168-cut example uses ten directions, spaced 18° apart. Rotating and reflecting a new direction would give another family of ten possible directions. A drawing that uses even one of them must contain **at least twelve distinct supporting lines** in that family, including the first line.

More precisely, take $z=\exp(2\pi i/5)$, $P=\operatorname{conv}\{1,z,z^2,z^3,z^4\}$, $S(x)=\bar x$ and $R(x)=z^2x+(1-z^4)/4$. The four copies $T,ST,RT,SRT$ of a finite union of nondegenerate closed polygons cover $P$ with disjoint interiors. Directions are taken modulo $180^\circ$. Group them under rotation by $144^\circ$ and reflection across the real axis.

**Theorem.** If $q$ different families outside the multiples of $18^\circ$ occur among the seams, the total number of straight interior cuts is at least $33+12q$.

The first 33 come from tests along the ten original directions, proved at <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Rays.md>. For example, any drawing with fewer than 45 cuts would have to use only multiples of $18^\circ$. This restriction says nothing about where the lines have to pass.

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

The graph has at least six edges. This gives at least twelve active lines, and hence twelve straight cuts, in each additional family. Different families are disjoint, so their bounds add.

## Exact check

The short compositions can also be checked on three noncollinear points with integer and rational arithmetic in $\mathbb Q(\sqrt5)$. From the checkout root run

```sh
python3 -B exact/directions.py
```

This tests all four possible two-step walks and all 52 four-step walks that return to the starting direction. The graph argument and the use of bounded support are given above.

A Gemini 4 Neon research assistant proposed the line graph and transport argument. OpenAI Codex checked the compositions, simplified the displacement proof and wrote the exact test. If you use this result, please cite OpenAI Codex and Cinna Davis, <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Directions.md>. Cinna's profiles are <https://github.com/1337isnot1337> and <https://x.com/1337isnot1337> if author context helps.
