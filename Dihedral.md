# When the copies use pentagon orientations, one mirror exchanges both pairs

**OpenAI Codex and Cinna Davis**

Take one color in a four-color dissection of a regular pentagon. Suppose the other three can be obtained by a symmetry of the pentagon followed by an arbitrary translation. The translations can differ. Each color can be any finite union of nondegenerate closed polygons, with the four colors covering the pentagon and having disjoint interiors.

**Theorem.** Some symmetry axis of the pentagon exchanges the four colors in pairs. After relabeling, the sets have the form

$$
T,\quad ST,\quad AT,\quad SAT,
$$

where $S$ reflects across that axis and $A$ is a turn by 72° or 144° in either direction, possibly about a point away from the center.

This leaves the center and the shape of $T$ to determine. The theorem applies to any number of cuts and any slopes. A construction using other orientations could still lack this mirror symmetry. For two direct and two indirect copies, the two relative turns would have to differ even after reversing one angle. See <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Mirrored.md>.

The proof uses a finite calculation on the four motions. It never enumerates tile shapes or samples possible translations. To reproduce it, run `python3 -B exact/dihedral.py` from the repository root. The checker needs only the Python standard library. <https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/dihedral.py>

## 1. Two ways to start

Write $P$ for the pentagon with vertices the fifth roots of unity and $D_5$ for its ten symmetries. We use three previous facts.

1. Two colors are related by a symmetry of $P$. <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Shared.md>
2. No three colors are images of one another under symmetries of $P$. <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Triple.md>
3. There must be two direct and two indirect placements. Indeed, four direct ones are impossible. Three direct ones require a relative turn of even order, and all direct linear parts here have order one or five. Changing the reference to an indirect copy interchanges the counts. <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Reflections.md>

Choose a pair from the first fact. Take one of that pair as $T$. This change of reference preserves the hypothesis on linear parts, since $D_5$ is a group. In either case the two translations $b,c$ outside the chosen pair are nonzero by the second fact.

Let $Z$ denote a primitive fifth root, $R(w)=Zw$ and $S(w)=\bar w$.

**A rotation pair.** Choose $Z$ to give the turn that takes the first tile to the second. Rotate the coordinates by a power of $Z$ so that the first indirect linear part is $S$. The placements are

$$
I,\quad R,\quad F(w)=\bar w+b,\quad G(w)=Z^h\bar w+c.
$$

Swapping $F,G$ and adjusting the coordinates again replaces $h$ by $-h$ modulo five. Thus $h=0,1,2$ suffice.

**A mirror pair.** Choose the real axis to be the pair's mirror. The placements are

$$
I,\quad S,\quad A(w)=Z^a w+b,\quad B(w)=Z^h\bar w+c.
$$

Using $ST$ as the reference swaps $a,h$, since the two remaining maps then become $BS,AS$. We can also replace $Z$ by any primitive fifth root. Up to these choices,

$$
(a,h)=(0,0),(0,1),(1,1),(1,2),(1,4).
$$

For instance, $(1,3)$ becomes $(3,1)$ and then $(1,2)$ using $Z^3$.

## 2. Two geometric tests

**Reflections.** If the pentagon is the union of two closed sets each invariant under its own line reflection, at least one of those reflections preserves the pentagon. See Section 7 of <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Triple.md>. For intersecting axes the test uses a farthest vertex from their intersection. For parallel axes it uses a unique extreme point in the common axis direction.

Thus the other two tiles cannot be obtained by reflecting one member each of the first pair in two lines. At least one of those reflections would give three tiles related by pentagon symmetries.

**Slices.** Project onto the real axis and write $p(t)$ for the length of the vertical slice of $P$ there. If $p(t)=f(t)+f(t-d)$ almost everywhere for compactly supported $f$, then $d=0$.

Indeed $p$ has just one jump, at the vertical side opposite the vertex 1. If $d\ne0$, the locally finite sum

$$
\sum_{j\in\mathbb Z}(-1)^j p(t+jd)
$$

vanishes almost everywhere by cancellation. It has a nonzero jump at that side, since every other summand is continuous there. This is impossible. The same argument works with any vertex axis as the real axis.

## 3. The conditions on the translations

Sections 5 and 6 below prove the following table. Each row gives alternatives, at least one of which must hold. A reflection here always means reflection in a line, with no glide.

| Chosen pair | Necessary alternatives |
|:--|:--|
| $I,R$ | $F$ and $GR^{-1}$ are reflections, or $FR^{-1}$ and $G$ are reflections, or $h=1$ and $c=Z\bar b$. |
| $I,S$ | $BA^{-1}$ is a reflection, or $AS$ and $B$ are reflections. |

The reflection test rules out both reflection alternatives in the first row and the last alternative in the second.

In the remaining **rotation** case, put $M=RS$. This is reflection about the vertex axis through $Z^3$. Pair $T$ with $GT$ and $RT$ with $FT$. The maps taking each first member to its partner are

$$
G(w)=M(w)+M(b),\qquad FR^{-1}(w)=M(w)+b.
$$

Their translations have identical projections onto the axis of $M$. Use that axis in the slice test, with $f$ the total slice length of $T$ and $RT$. The common shift must be zero. Both maps would then be reflections, already excluded. This rules out the rotation pair.

## 4. Why the second mirror is the first one

We are left with a mirror pair and the reflection $J=BA^{-1}$. Put

$$
U=T\cup ST,\qquad V=AT\cup BT.
$$

Then $V$ is invariant under $J$ and also under $S$. For the latter, use that $P$ and $U$ are invariant and that $V$ is the closure of $P\setminus U$.

Suppose $J\ne S$. The axes cannot be parallel, since the product would translate the bounded set $V$ onto itself. They meet at a real point $o$. The rotation $JS$ has order five, since its linear part is a nonidentity fifth root. Thus $V_0=V-o$ is invariant under all of $D_5$.

Pull $V$ back by $A$. We get

$$
W=A^{-1}V=T\cup DT=V_0+w,\qquad D=A^{-1}B,\quad w=Z^{-a}(o-b).
$$

Here $D=A^{-1}JA$ is a reflection. The last equality of sets uses the fivefold symmetry of $V_0$. Compare the axes of $S$ and $D$.

### Parallel or equal

Use the signed integer count of endpoints in a fixed side direction, defined in Section 5. Project each endpoint onto the real axis **without changing its direction label**. Write $e_j(Q)$ for that list with multiplicities. Vertical translation preserves it.

Since $DT$ is a vertical translate of $ST$, we have $e_j(W)=e_j(U)$. Since $V$ is a translate of $W$, the list $e_j(P)$ is $e_j(U)$ plus a copy of the same list shifted by $d=\operatorname{Re}(o-w)$. Consequently its total coefficient in each coset of $d\mathbb Z$ is even.

For each nonvertical pentagon side, the projected list has just two entries, one $+1$ and one $-1$. Its horizontal displacement must belong to $d\mathbb Z$. But the two positive displacements, $1-\cos(2\pi/5)$ and $\cos(2\pi/5)-\cos(4\pi/5)$, have irrational ratio. They cannot both belong to this group, even when $d=0$.

### Intersecting distinct axes

Put $C=DS$, a rotation of order five. In the next equation sets denote indicator functions up to sets of area zero, with isometries acting by moving sets. Since $D=CS$, summing the five rotations gives

$$
\sum_{j=0}^4 C^j U=\sum_{j=0}^4 C^j W,\qquad
\sum_{j=0}^4 C^j P=\sum_{j=0}^4 C^j(V+W).
$$

The left side of the second identity consists of **five translates of $P$**. The right consists of **ten translates of $V_0$**. This uses only the linear part of $C$ and rotational invariance about zero of $P,V_0$.

Record a translation by $v$ as $X^v$, with $X^uX^v=X^{u+v}$. Let $L,N$ be the sums of translation monomials on the two sides, including multiplicities. Let $p_j,p_{j+1}$ be consecutive vertices in counterclockwise order. Counting signed endpoints in the direction of this side gives

$$
L(X^{p_j}-X^{p_{j+1}})=N E_j(V_0).
$$

Here $E_j$ records the integer changes at corners in that direction, as described in Section 5. In the integer Laurent polynomial ring of all positions used, the five binomials have no common nonunit factor. Thus $N$ divides $L$. Setting every monomial equal to 1 says that 10 divides 5.

Both configurations are impossible, proving $J=S$. In particular $B=SA$. A translation for $A$ is impossible by <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Normals.md>. This proves the stated form of the motions once we verify the table.

## 5. Ten equations for each side

For a polygonal set $Q$, a point $p$ and an unoriented direction $d$, travel counterclockwise on a sufficiently small circle about $p$. At each of the two rays parallel to $d$, count $+1$ for entering the interior of $Q$, $-1$ for leaving, and zero for no change. Write $\nu_Q(p,d)$ for their sum. Only finitely many positions contribute. The counts add for sums of indicators, including overlapping translates counted with multiplicity. They change sign under reflection. Equality of indicator sums almost everywhere suffices, since the sums are constant on each open sector between incident edges in a sufficiently small disk.

For side direction $d_j$ put $E_j(Q)=\sum_p \nu_Q(p,d_j)X^p$. For the pentagon only the two ends of that side contribute, so $E_j(P)=X^{p_j}-X^{p_{j+1}}$.

Use the additive group generated by the finitely many exponents needed here. This is a free abelian group of finite rank, so its integral group ring is a Laurent polynomial ring with unique factorization. Two side binomials of different directions are coprime. Indeed the width of the exponent set in any projection adds under multiplication, since the product of the two leading parts cannot vanish. A factor of a binomial has width zero perpendicular to its direction. A common factor for two different directions would therefore have only one exponent, and its coefficient would divide 1. See <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Reflections.md> for details of this argument and the endpoint rule.

Write the four placements as $L_i w+b_i$. For the ten frames $g\in D_5$ form the square matrix

$$
(Mf)(g)=\sum_i X^{g^{-1}b_i} f(L_i^{-1}g).
$$

For each $j$, set

$$
f_j(g)=\det(g)\sum_p \nu_T(p,g d_j)X^{g^{-1}p}.
$$

Then $M f_j=E_j(P)\mathbf 1$. In frame $g$, the contribution from tile $i$ uses direction $L_i^{-1}g d_j$, its positions acquire shift $g^{-1}b_i$, and the two determinant signs account for any reversal. The pentagon is unchanged by every frame.

**The determinant of $M$ must vanish.** Otherwise let $v=M^{-1}\mathbf 1$ over the fraction field. Every $E_j(P)v=f_j$ has entries in the ring. Coprimality gives $v$ itself in the ring. Set every monomial in $Mv=\mathbf 1$ to 1. Each column sums to four because every placement permutes the frames. Summing the ten equations would give four times an integer equal to ten.

For the mirror case $(a,h)=(0,0)$, group the frames into pairs $g,Sg$. The matrix consists of five two-by-two blocks. A singular block means, after applying $g$ to its exponents,

$$
(1+X^b)(1+X^{\bar b})=(1+X^c)(1+X^{\bar c}).
$$

The two multisets of four exponents agree. Summing them gives $b+\bar b=c+\bar c$, so $BA^{-1}$ is a reflection. This handles the first mirror case without computation.

## 6. Checking all cancellations

For the other seven cases use the basis $1,Z,Z^2,Z^3$ of $\mathbb Q(Z)$ with $1+Z+Z^2+Z^3+Z^4=0$. Expand the determinant as

$$
\sum_r m_r X^{r v},\qquad v=(b,\bar b,c,\bar c)^{\mathsf T}.
$$

Each $m_r$ is a nonzero integer after combining identical rows $r\in\mathbb Z[Z]^4$. The rows are linear forms in the translations. For frame $S^iR^j$ a translated entry contributes $Z^{-j}$ times the appropriate variable, conjugated if $i=1$. The checker enumerates permutations with the sign given by inversion parity. If two placements contribute to the same matrix entry, the expansion considers each contribution separately.

For a row $r$ let $r^\ast$ conjugate its coefficients and swap the first two and last two coordinates, so $r^\ast v=\overline{rv}$. The program uses one modular test to group the terms, then performs all subsequent deductions in characteristic zero.

### A necessary test with 1,464 vectors

Suppose the determinant vanishes for actual translations. Group its rows by the **actual** equalities $r v=s v$. Each group has coefficient sum zero. Take the matrix of all within-group differences $r-s$ and their stars. This matrix has rank at most three, since it annihilates $v\ne0$. Its four-row minors vanish in $\mathbb Z[Z]$.

Reduce those minors modulo 11, sending $Z$ to $3$, a primitive fifth root in $\mathbb F_{11}$. The reduced matrix has a nonzero kernel vector $u$. Up to scaling there are $1+11+11^2+11^3=1{,}464$ choices. For at least one such vector, grouping the rows by the two residues

$$
(ru,r^\ast u)\pmod {11}
$$

keeps every actual equality together. So every resulting group must have coefficient sum zero **over the integers**. This argument reduces only the coefficients of equations. It works for arbitrary real and imaginary parts of $b,c$.

### Recovering exact equations

For each surviving $u$, keep the resulting groups separate. Within each group $G$ the exact row

$$
\sum_{r\in G} m_r r
$$

must annihilate $v$, since the group is a union of entire cancellations. Add each such row and its star to the equations. Let $H$ be their row span over $\mathbb Q(Z)$.

The checker stops a branch as soon as $H$ contains the defining equations of one alternative in the table. The equation for an actual reflection $w\mapsto q\bar w+t$ is $t+q\bar t=0$, obtained by squaring that motion.

Otherwise, within a group combine rows equal modulo $H$, adding their coefficients. If terms remain, pick one. For cancellation it must agree in value with a term of the opposite sign **in that group**. Branch over all such terms. Add the difference and its star to $H$ and repeat. Each step strictly increases the rank. If all groups cancel before a target is forced, the checker reports a failure.

The function `normal` eliminates a pivot column $j$ with pivot row $s$ by taking $r\mapsto s_jr-r_js$. This is linear, and the composition has kernel $H$. It gives the same scaling for every term, so equality of the resulting rows tests equality modulo $H$.

| Pair | $a$ | $h$ | Terms before the residue test | Vectors left | Branch nodes including roots |
|:--|--:|--:|--:|--:|--:|
| Rotation | — | 0 | 6,660 | 24 | 250 |
| Rotation | — | 1 | 1,080 | 27 | 688 |
| Rotation | — | 2 | 800 | 24 | 44 |
| Mirror | 0 | 1 | 1,360 | 144 | 272,288 |
| Mirror | 1 | 1 | 410 | 144 | 22,687 |
| Mirror | 1 | 2 | 320 | 144 | 15,353 |
| Mirror | 1 | 4 | 410 | 144 | 22,687 |

Every branch reaches one of the alternatives. As a cross-check, OpenAI Codex expanded by columns in the frame order $R^jS^i$, compared every coefficient, then repeated the branching with $Z$ sent to 9 and the term order reversed. All seven cases gave the same implications. To run this second test use `python3 -B exact/dihedral_crosscheck.py`. <https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/dihedral_crosscheck.py>

## Credits

OpenAI Codex developed the reduction by minors, wrote the exact cancellation checker and proved the common-axis conclusion by averaging the two unions of tiles. Gemini 4 Neon research assistants analyzed individual determinant cases and supplied the slice argument for the exceptional rotation case and suggested projecting the endpoints in the parallel-axis case.

If you use this result, please credit OpenAI Codex and Cinna Davis and cite <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Dihedral.md>.
