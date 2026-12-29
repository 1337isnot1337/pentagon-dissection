# What can the other two placements be?

**OpenAI Codex and Cinna Davis**

A symmetry of the regular pentagon must take one tile to another. If the two remaining tiles are also related by a pentagon symmetry, **the two pairs must use the same mirror**. In that case the whole drawing belongs to the mirror construction studied in <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Normals.md>.

The corner test below leaves three possibilities for a class of three tiles. **All three are now excluded** by the endpoint equations at <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Triple.md>. The corner test enters that proof in the mirror case.

## Group the placements

Write $g_iT$ for the four tiles in $P$. Allow all isometries and finite unions of nondegenerate closed polygons, with disjoint interiors. Put two placements in the same class if $g_jg_i^{-1}$ preserves $P$, equivalently if $g_i^{-1}P=g_j^{-1}P$.

* Four singleton classes are impossible by <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Shared.md>.
* One class of four is impossible. Sum the covering equation over the ten symmetries of a generic point inside $P$. Each tile contributes the same integer, and the total would have to be ten. See also Theorem 2 at <https://github.com/cat-state/pent/blob/07b02046532323e819f6824550a95b96f740164ebcf9af0abfe159313a600a7a/README.md>.

At this stage the possible class sizes are $2+2$, $3+1$ and $2+1+1$. For the last case we only use the reduction to one known pair. No argument below assumes a limit on the number of cuts.

We use two earlier results. A tile touches at most two pentagon vertices, and if there are two they are adjacent. See <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Diameter.md>. Also, a tile cannot have a reflection symmetry. Such a symmetry would make it possible to realize every placement directly, contrary to <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Reflections.md>.

## Two classes of two

If both pairs are related by rotations, sum over the five rotations of a generic point. Each pair contributes an even number and the total is five.

Suppose one pair consists of $T,RT$ for a nonidentity pentagon rotation $R$, and the other pair is related by a reflection $S$ of the pentagon. Use the same letters for actions on functions, $Rf(x)=f(R^{-1}x)$. With $f$ the indicator of $T$, the sum $(I+R)f$ is invariant under $S$ almost everywhere, since the other pair and the whole pentagon are invariant. Therefore

$$
(I+R)f=S(I+R)f=(I+R)R^{-1}Sf.
$$

The operator $I+R$ is invertible because $(I-R+R^2-R^3+R^4)(I+R)=2I$. Thus $f=R^{-1}Sf$ almost everywhere. Both closed sets are closures of their interiors, so this is an actual reflection symmetry of the tile. That is impossible.

Both pairs must therefore use mirrors. Each pair is the closure in $P$ of the complement of the other, so both unions are invariant under both mirrors. If the axes differ, the product of the reflections acts transitively on the five vertices. Whichever pair contains one pentagon vertex must contain all five. Its two tiles can cover at most four vertices.

This proves the common mirror claim. Call the mirror $S$. Choose the direct placement $G$ from the second pair, so the sets are $T,ST,GT,SGT$. The map $G$ cannot be a translation by the order restriction at <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Normals.md>.

## One class of three

Number the vertices by $0,1,2,3,4$ in circular order and set $z=\exp(2\pi i/5)$. Let $R_a(x)=z^a x$ and $S_b(x)=z^b\bar x$. They send vertex $j$ to $j+a$ and $b-j$ respectively, modulo five.

The three placements cannot all have the same handedness. One could choose one of them as the reference, giving three direct placements with all relative orders odd. Section 5 at <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Reflections.md> excludes this, and the same article rules out four direct placements. Take as reference one of the two with the same handedness. Thus the triple has the form $T,R_aT,S_bT$. Call the fourth tile $G T$.

Here are the possibilities after the corner test alone, up to symmetry and choice of reference. A number denotes a vertex contained in a closed tile. A repeated number in different columns denotes a split vertex.

| Case | $a$ | $b$ | $T$ | $R_aT$ | $S_bT$ | $GT$ |
|:--|--:|--:|:--|:--|:--|:--|
| I | 1 | 2 | 0 | 1 | 2 | 3, 4 |
| II | 2 | 1 | 0 | 2 | 1 | 3, 4 |
| III | 2 | 4 | 0, 1 | 2, 3 | 4, 3 | 1 |

In all three rows, **neither $G$ nor $GR_a^{-1}$ can be a reflection in a line**. The proof counts the extreme points of a union of two tiles and checks eight intervals of possible mirror positions. See <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Parallel.md>.

If $G$ is a rotation, its center cannot be on the axis of $S_{a+b}$, the mirror exchanging $R_aT$ and $S_bT$. Likewise, if $GR_a^{-1}$ is a rotation its center cannot be on the axis of $S_b$. Both follow from a parity argument at <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Axis.md>.

### Derivation

A corner in one member of the triple is unsplit precisely when the corresponding corner in each of the other two is unsplit. Indeed, filling the whole 108° sector is preserved by these symmetries, and every incident tile occupies positive angle.

If each member touches only one pentagon vertex, the remaining tile must cover two adjacent vertices. There are just five incidences, so none is split. The three remaining vertices are consecutive. The two placements of the same handedness occupy either neighboring vertices or the two ends of this triple. Ordering these two placements and relabeling gives I and II.

Suppose each member touches two vertices. If both were unsplit, their images would require six different vertices. If both were split, the fourth tile would have to supply the required two unsplit vertices. These are adjacent. The three members would have to cover the other three vertices twice each. This would require three edges of the path on those three vertices, allowing repetition, giving degree two at every vertex. Both end edges would have to be used twice, impossible.

Thus each member touches one unsplit vertex and one split vertex. There are at least two distinct split vertices, since a nonidentity pentagon rotation cannot fix a vertex. The three unsplit vertices leave room for exactly two split ones. These two cannot be adjacent, because then the middle of the other three vertices would have no split neighbor.

Of the two split vertices, one is hit once by the triple and one twice. Its three members use adjacent pairs directed from an unsplit to a split vertex. The two directed pairs ending at the same vertex come from opposite sides, hence have opposite handedness. The remaining member can therefore serve as the reference of the majority handedness. Label its pair $0\to1$. The double destination has to be 3, since both its neighbors must still be unused. The other two pairs are $2\to3$ and $4\to3$. The fourth tile must cover 1 and cannot cover 3, giving case III.

At vertex 3 each of the two members supplies a total angle of 54° by congruence. Thus the two tiles at vertex 1 also supply 54° each. This argument allows a tile to occupy several sectors at a vertex.

### Check the list

Run `python3 -B exact/test_classes.py` from the repository root. The check fixes one member at the identity, chooses two other symmetries and tests the eleven possible vertex sets for both the reference and the fourth tile. It uses just coverage, preservation of full corners and the restriction on handedness. Of $36\cdot 11^2=4{,}356$ inputs, 90 pass the vertex tests. Fifteen of those have three direct members. The remaining 75 give 30, 15 and 30 descriptions of I, II and III after relabeling.

OpenAI Codex derived the reductions and wrote the enumeration. If you use this result, please credit OpenAI Codex and Cinna Davis and cite <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Classes.md>.
