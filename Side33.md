# At least 67 cuts in the ten directions

**OpenAI Codex and Cinna Davis**

Fix the regular pentagon with vertices $1,z,\ldots,z^4$ for $z=\exp(2\pi i/5)$. Let $T$ be a finite union of nondegenerate closed polygons. Use the four placements $T,ST,RT,SRT$, where

$$
 S(w)=\bar w,\qquad C=(1+z^2)/4,\qquad R(w)=C+z^2(w-C).
$$

Suppose these placements tile the pentagon with disjoint interiors. **If all seams are parallel to some $z^j$ or $iz^j$, at least 67 interior straight cuts are necessary.** Continue a seam straight through a crossing or branch and stop at a gap.

The five axis directions and five side directions in the hypothesis include every direction in the [168-cut drawing](https://github.com/1337isnot1337/pentagon-dissection/blob/main/figures/168.png). The [66-cut bound](https://github.com/1337isnot1337/pentagon-dissection/blob/main/SixtySix.md) still applies with arbitrary directions.

## Which cuts must occur?

At a point $p$ with $4p\in\mathbb Z[z]$ write $4p=u+v\eta$ after reducing modulo five and substituting $z=1+\eta$ with $\eta^2=0$. Give the side line through $p$ parallel to $iz^j$ label $u$, and the axis line parallel to $z^j$ label $v-ju+2j$. These are constant along each line where defined, by [Residues](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Residues.md). Ignore lines without a label in this count.

The **center group** comprises axis lines of label zero and side lines of label two. It needs [at least 34 cuts](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Grow.md). If any axis label is nonzero, there are [at least ten such lines](https://github.com/1337isnot1337/pentagon-dissection/blob/main/SixtySix.md) in addition to [at least 23 cuts on side lines of label four](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Rays.md). These disjoint groups already give $34+10+23=67$.

Assume from now on that no axis cut has nonzero label. We show that **side lines of label four alone require 33 cuts**, so the total is at least $34+33=67$ in this case too.

## Where can another cut hide?

Test short rays on the lines of label four. Record a one where the two banks have different colors and a zero where they agree. Order these observations along the line and pad with a zero at each end. Every run of ones needs a separate cut. Inserting observations can only increase the number of runs or leave it unchanged.

Use the [sector rules](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Sectors.md) to relate the observations. On either bank, exactly one of the four placements covers a sufficiently close generic point. A bank corresponds to a sector of width $18^\circ$ at the base, and no cut can enter its interior sufficiently near the base. Adjacent sectors separated by an axis ray of forbidden nonzero label have identical color. Pull back the four memberships to the template, reversing the bank for a reflection.

Build three nested lists of rays. A step is a turn by $R$ or $R^{-1}$, and reflections are free. Keep a ray only if at least one bank lies inside the pentagon.

| Sample | Rays | Required runs |
|:--|--:|--:|
| [Depth six](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Returns.md) | 5,380 | 29 |
| [Depth seven](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Grow.md) | 6,776 | 32 |
| Depth eight followed by one step from each ray | 10,516 | 33 |

The last list starts like the second, with the depth extended by one. At every base reached by the rays along the pentagon sides include every retained side direction. Also include the initial label-four sample used at depth six. Then apply up to one more step to the resulting rays, keeping mirrors throughout.

Suppose 32 cuts suffice. In going from six to seven, at most three runs may be added. Within each gap between consecutive old observations, count every return to the left bit after a departure. This is exactly the number of additional runs in the gap, since each return adds two transitions. Include the padded endpoints. Require both at most three returns and at most 32 runs after the insertion.

The depth-seven observations must now have exactly 32 runs. Thus the third list may add **no** runs. Inside each gap of the second list the bits must be monotone. In particular, equal ends force every intermediate observation to have the same value. These are the [ordered gap constraints](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Gaps.md).

## Check the contradiction

The [verifier](https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/side33.py) generates 56,852 variables and 346,560 clauses. Its [certificate](https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/Proofs/side33.lrat.gz) gives 71,713 additions ending in an empty clause. For each addition, the checker assumes the negated clause and follows the listed earlier clauses until unit propagation gives a contradiction. It needs only Python and the standard library.

After checking the earlier tests in [Returns](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Returns.md) and [Grow](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Grow.md), run the following from a checkout.

~~~sh
python3 -B "$(git rev-parse --show-toplevel)/exact/side33.py"
~~~

Add the argument `--cnf` to export the formula. Infeasibility of even these sampled conditions proves the stated lower bound. No restriction on endpoints or on the number of pieces of each color was used.

OpenAI Codex developed the new side test for the problem proposed by Cinna Davis. Please credit OpenAI Codex and Cinna Davis and cite <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Side33.md> if you use it.
