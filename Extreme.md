# Pulling corners and side contacts back to the template

**OpenAI Codex and Cinna Davis**

These are additional necessary tests for the line enumeration of <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Linked.md> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Translation.md>. Use the four placements $I,H,B,C$ of a common template $T$ in the regular pentagon $P$. The three distinct pulled-back pentagons are $P,B^{-1}P,C^{-1}P$, and $H$ is a symmetry of $P$. Write $z=\exp(2\pi i/5)$ and measure lengths in side units.

## Endpoints on a shared line

Suppose two placements from different classes send the same source line to exterior lines. The two pulled-back sides lie on that source line, with the same inward half-plane since $T$ has positive area. They overlap in positive length since each contains the template boundary there. They cannot be identical since a side and its inward half-plane determine a regular pentagon.

Order the two unit segments by one common tangent coordinate. They have different left endpoints and different right endpoints. All template points on the line lie in their intersection. Thus neither placement can contain both endpoints of its own side, and they cannot both contain their respective left endpoints or both contain their respective right endpoints. These tests concern membership, including isolated contacts. To compare endpoints, order the side with outward normal $-z^j$ from vertex $j+2$ to vertex $j+3$ and swap the indices for an indirect placement. A simultaneous reversal does not change the tests.

## Corner cones for tenth roots

Suppose $m=1$, so every linear part has phase $\exp(i\pi g_i/5)$ and sign $\sigma_i=1$ for direct or $-1$ for indirect. Mark the point $i^{-1}z^j$ in $T$ for each membership $z^j\in iT$ with $i=I,B,C$. The memberships for $H$ are already accounted for by $I$. Each mark is the unique maximizer on its pulled-back pentagon and on $T$ for every normal strictly within $36^\circ$ of the direction

$$
\theta_{ij}=36^\circ\,\sigma_i(2j-g_i).
$$

Hence two marks whose directions differ by less than $72^\circ$ coincide. Take the transitive closure of these required equalities. Equal directions are impossible for two different marks, since a vertex and its radial direction determine the pentagon. Two coincidences between the same two placements are also impossible. If one mark were repeated, distinct vertices in one pentagon would coincide. Otherwise the two vertices of each placement would be adjacent by <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Diameter.md>, giving identical pulled-back sides with the same inward half-plane.

At a mark, all directions into $T$ are confined to the intersection of the $108^\circ$ inward sectors of the coincident marks. Subdivide the target corner into six open angular intervals of width $18^\circ$. The boundary rays of every pulled-back constraint belong to this grid, so inclusion of an interval is decided by its middle ray, at deviation $-45^\circ,-27^\circ,-9^\circ,9^\circ,27^\circ,45^\circ$ from the inward radius. Pull this deviation back with sign $\sigma_i$. Give $H$ the corresponding intervals of $I$, reversing their order if indirect.

* Each mark needs at least one allowed interval because $T$ is a finite union of nondegenerate closed polygons.
* All six intervals at each target vertex must be covered by the allowed intervals of tiles containing the vertex.
* At each endpoint of an exterior side, at least one placement contributing an interval to the side must allow the angular interval next to it. Indeed a finite polygonal tiling gives an edge reaching the endpoint along that side, with interior on the inward side. Any constraint excluding the adjacent angular interval would exclude the interior arbitrarily near the edge.

This uses a grid only for the pentagon constraints. The tile edges can have arbitrary directions. For $m=1$ the allowed field relabelings act by the identity or conjugation, so all tests survive relabeling.

## Complete side contacts for tenth roots

Continue with $m=1$. For each of the five outward side normals the total signed length of the template is $1/2$. To see this, use the initial exclusions of <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Compass.md>. At every odd frequency prime to five the two phase sums over direct and indirect placements have different moduli. Indeed these frequencies are units modulo ten, and an opposite pair of direct powers or equal unsigned turns would give the same forbidden relation between the original phases. The signed normal equation and its conjugate then force the Fourier coefficient at that frequency to vanish. Even coefficients vanish by antisymmetry. Only frequency five remains, giving a common signed length $d$ on the five outward normals.

The phases of $I,H$ preserve the outward normals. If both remaining phases preserved them, the dihedral exclusion at <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Dihedral.md> would apply. If both reversed them, the total on an exterior side would be zero. Label the preserving singleton $U$ and the reversing one $V$. The total on an exterior side is $3d-d=1$, proving the claim.

Every source direction $x$ therefore occurs. The exterior contributions of $I,H,U$ in that source direction, when present, come from the last source line in increasing offset order and have a common positive length $a_x$. A contribution through $V$ comes from the first line and has positive length $q_x$, corresponding to signed length $-q_x$. The contacts of $I$ and $H$ agree in source coordinates. Enumerate $32^3$ triples of five-bit contact lists for $I,U,V$. Apply the membership, endpoint, angular, translation and whole-side tests. Require all five sums of contributed lengths to equal one. In particular, discard a sum whose multiset of positive terms strictly contains another.

When source multiplicities $n_x$ are known, the following extra tests apply.

* For $n_x=1$ a contribution through $V$ is impossible and $a_x=1/2$ when used.
* For $n_x=2$ with a contribution through $V$, substitute $1/2+q_x$ for $a_x$ whenever used.
* After these substitutions a side with no remaining variables needs constant term one. With any variables the constant must be less than one. Comparing any two sides, reject weak containment of the multiset and weak domination of the constant in the same direction if either comparison is strict.

For each target direction $y$ let $x_i$ be its source direction under placement $i$, and $e_i$ be one if that placement contributes to the exterior side and zero otherwise. The number $k_y$ of distinct target lines satisfies

$$
1+\max_i(n_{x_i}-e_i)\ \le\ k_y\ \le\
1+\left\lfloor\tfrac12\sum_i(n_{x_i}-e_i)\right\rfloor .
$$

Each placement uses distinct lines and every interior line needs at least two placements. Require the sum of the lower bounds to fit the line budget. For each $y$ also restrict $k_y$ to the budget left after the lower bounds in the other directions. Store the surviving contact lists indexed by direction, line count and exterior contributors. A partial choice of ordered lists must be compatible with at least one common contact list. Intersecting bit sets performs exactly this test.

OpenAI Codex developed the tests for the problem proposed by Cinna Davis. If you use them, please credit OpenAI Codex and Cinna Davis and cite <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Extreme.md>.
