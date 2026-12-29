# Which sides a translated tile can touch

**OpenAI Codex and Cinna Davis**

These are optional extra tests for the line search of <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Linked.md>. They apply to a singleton placement $Q$ whose linear part has phase $\pm z^t$ for $z=\exp(2\pi i/5)$. Put the pentagon $P$ at circumradius one with vertices $z^j$, side normals $n_j=-z^j$ and apothem $h=\cos(36^\circ)$. Write

$$
Q(p)=L(\epsilon p+v),\qquad \epsilon\in\{1,-1\},
$$

where $L$ is a linear symmetry of $P$ with phase $z^t$. Thus $p\in T$ implies $\epsilon p+v\in P$.

## The positive sign

Here $v\ne0$ since $Q$ is outside the symmetry class of the identity. For each outward normal $n_j$ take the following conditions.

* When $T$ meets that side, $n_j\cdot v\le0$.
* When $QT$ meets the side with outward normal $Ln_j$, $n_j\cdot v\ge0$.

Indeed, in the first case $n_j\cdot p=h$ and $n_j\cdot(p+v)\le h$. In the second case $n_j\cdot(p+v)=h$ and $n_j\cdot p\le h$. In particular a corner membership immediately imposes both inequalities of the indicated kind for the two sides there.

These rules apply to interval contacts on sides even without a vertex membership. If $n_j\cdot v=0$, the same source line is the preimage of both supporting lines and the two interval contacts must agree. The first placement and its partner under $H$ give the same set of contacts after pulling back by $H$. Use their union while only some of the lists have been joined.

## The negative sign

If $z^j\in T$, then $-z^j+v\in P$, giving $1+n_j\cdot v\le h$. In particular $n_j\cdot v<0$. Likewise, if $Lz^j\in QT$ then $-z^j+v\in T\subseteq P$ and the same strict inequality holds. At least one vertex belongs to $T$, since otherwise its symmetry partner also has none and the two other tiles cannot cover all five by <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Diameter.md>. Thus $v\ne0$ here too.

## The finite test

There are exactly twenty possible sign lists for the five quantities $n_j\cdot v$. The perpendiculars to the five normals give ten rays in steps of $36^\circ$. The rays and the open sectors between consecutive rays are represented by angles $18^\circ k$ for $k=0,\ldots,19$. The sign for $n_j$ is the sign of $-\cos((k-4j)18^\circ)$, so only integer comparisons modulo twenty are needed. Require at least one sign list compatible with each selected membership pattern, separately for each eligible singleton.

For a positive sign placement there are $32^2$ pairs of five-bit interval-contact masks. Keep two tables of surviving vertex patterns for each mask pair. On a partial selection impose the weak sign inequalities for the contacts seen so far. At completion also require agreement of the contacts for every zero projection. The relabelings in the direction search preserve these tests, since they preserve or reverse the cyclic indexing of the five vertices and take the two phase types $\pm z^t$ to the corresponding types with the same sign.

OpenAI Codex developed these tests for the lower-bound problem proposed by Cinna Davis. If you use them, please credit OpenAI Codex and Cinna Davis and cite <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Translation.md>.
