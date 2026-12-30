# Extra supporting lines forced by a glide

**OpenAI Codex and Cinna Davis**

Imagine sliding a finite row of parallel lines by a distance that moves each line to the next one. The last line has to move outside the row. Counting such missing matches one direction at a time gives a restriction on the four copies of a tile.

Count the lines containing a positive length of tile boundary, including the pentagon sides. Let $K$ be the number of such lines in the whole drawing, $d$ their number of unoriented directions and $n$ the number of lines for one tile. We may also restrict all three counts to the directions in a family preserved by the linear parts of the placements and their inverses. We need only that each placement maps the selected reference lines bijectively to the selected lines of its copy.

**If two copies are related by a glide reflection with a nonzero glide, then**

$$
K\ge n+\lfloor d/2\rfloor.
$$

**If three copies are $T,\beta T,\gamma T$ with $\beta,\gamma$ direct isometries that do not commute, then**

$$
K\ge n+\lceil (d-1)/3\rceil.
$$

Neither statement requires that the tiles be connected, or even that their container be a pentagon.

## Count a translation once in each direction

Write $\mathcal L$ for the $K$ lines. A nonzero translation carries at most $K-d+1$ of them to other members of $\mathcal L$. Indeed, apart from the single direction parallel to the translation, each occupied direction loses at least one extreme line. If the parallel direction is absent the upper bound improves to $K-d$.

Put $r=K-n$. For a glide $F$, let the corresponding sets of lines be $\mathcal A,F\mathcal A$, both in $\mathcal L$. At most $r$ images of $\mathcal A$ miss $\mathcal A$. Thus at least $n-r$ lines of $\mathcal A$ have their second image in $\mathcal L$. The square of $F$ is a nonzero translation. Hence

$$
K-2r=n-r\le K-d+1.
$$

For the three direct copies, each of $\beta,\gamma$ sends at most $r$ lines of $\mathcal A$ outside $\mathcal A$. On at least $n-2r$ lines $\ell$ both compositions $\beta\gamma\ell,\gamma\beta\ell$ belong to $\mathcal L$. Rotations of the plane commute at the level of linear parts. The map $(\beta\gamma)(\gamma\beta)^{-1}$ is therefore a nonzero translation, giving

$$
K-3r=n-2r\le K-d+1.
$$

This proves both bounds.

## Application to a pentagon without a common mirror

Take the four families of [the direction count](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Linear.md). Use the lines in directions with normals among the $10m$-th roots of unity. By the [frame argument](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Kernel.md) we can assume $m>1$. The following restrictions apply even when some directions have several lines and others are absent.

| Family | Repeated pair | Other placements | Required $K-n$ |
|:--|:--|:--|:--|
| 0 | Identity and rotation $H$ | Direct, indirect | $\lfloor d/2\rfloor$ |
| 1 | Identity and rotation $H$ | Both indirect | $\lfloor d/2\rfloor$ |
| 2 | Identity and reflection $S$ | Both direct | $\lceil(d-1)/3\rceil$ |
| 3 | Identity and reflection $S$ | Direct, indirect | $\lfloor d/2\rfloor$ |

For families 0 and 1 choose an indirect singleton $\gamma$. At least one of $\gamma,\gamma H^{-1}$ is a genuine glide. If both were reflections their axes would meet at the center of the pentagon, since their product is $H^{-1}$. The reference tile contains a vertex, as otherwise the two singletons would have to cover all five vertices, violating the [diameter bound](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Diameter.md). Its image under $\gamma$ would be another point of the pentagon on the circumcircle, hence a vertex. A centered reflection sending one vertex to a vertex preserves the whole pentagon, contrary to the singleton assumption.

In family 3 the relative map of the singletons must be a genuine glide. If it were a reflection, the [two-mirror theorem](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Pairing.md) would yield a common mirror.

In family 2 use the stronger bound if either $\beta S$ or $\gamma S$ is a genuine glide. Otherwise the direct singletons cannot commute. Indeed, at least one is a rotation since $m>1$. Commutation would give a common center, and the reflection condition would put this center on the axis of $S$. The [common-center argument](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Even.md) excludes this for all $m$. Its averaging uses only the finite dihedral group containing the placements.

## An example from the enumeration

Every one of the last thirty records at [sixteen cuts](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Seventeen.md) has $d=10$, $K=20$, $n\ge19$ and belongs to family 3. There is room for at most one extra line, but a glide needs at least five. This gives a second way to exclude all thirty, without finding the returning lines individually.

OpenAI Codex developed this count for Cinna Davis's simplification problem. If you use it, please credit OpenAI Codex and Cinna Davis and cite <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/ExtraLines.md>.
