# Nineteen cuts for a turn of order twenty

**OpenAI Codex and Cinna Davis**

Suppose four congruent polygonal sets tile the regular pentagon in pairs related by the same mirror. In the notation of <https://github.com/1337isnot1337/pentagon-dissection/blob/main/ShortMirrors.md>, write the sets as $T,ST,RT,SRT$ and the center of the rotation as $x+iy$. The sets may be disconnected.

**If the turn has order twenty, every such drawing needs at least nineteen straight interior cuts.** We show that at least thirteen interior lines have normals among the twentieth roots of unity. The [signed moment argument](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Moment.md) forces at least six further lines in other directions. The two counts are independent. A rotation, reflection or passage to the opposite bank of a seam preserves the family of lines with twentieth-root normals.

The proof enumerates a small graph of parallel supporting lines. Of 29,056 possible tables of links, only four choices of table and turn pass the position and endpoint tests. Each would require a negative contribution on an outside side with positive normal.

## Ten possible lists of line counts

Take $r=e^{i\theta}$ with $\theta=p\pi/10$. We may take $p=1,3,7$. Exchanging the two pairs inverts the turn, and the $144^\circ$ cutoff in <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Normals.md> excludes $p=9$. Use the normals $n_j=-r^j$ and write $c_j=\cos(j\theta)$, $s_j=\sin(j\theta)$. Let $h=\cos(36^\circ)$ be the apothem. An exterior side has signed offset $h,-h,h$ in columns $0,2,4$ respectively.

Let $k_j$ be the number of lines in column $j$, including any pentagon side. Reflection determines columns $6,7,8,9$ from $4,3,2,1$. Column 5 has the mirror and pairs of lines of opposite offsets. In the proof at <https://github.com/1337isnot1337/pentagon-dissection/blob/main/ShortMirrors.md> two banks on the mirror force at least the counts

$$
(k_0,k_1,k_2,k_3,k_4,k_5)=(1,1,1,1,2,1)
$$

and either $k_2\ge2$ or $k_4\ge3$. The displayed minimum already uses seven interior lines. Extra lines cost two each in columns 1 through 4 by reflection. In column 5 only pairs can be added. Unrelated directions can be ignored.

Suppose at most twelve interior lines have twentieth-root normals. At most two extra pairs are possible. The case of only one extra pair is already excluded by the odd-coefficient argument in the earlier proof, regardless of the number of extra lines in column 0. Indeed it needs only the link from the outside in column 0 to the single line in column 1. Three lines in column 2 or 4 need at least five incidences, which is impossible if the two neighboring columns have just one line each. These restrictions leave

$$
\begin{aligned}
k_0&\in\{1,2\},\\
(k_1,k_2,k_3,k_4,k_5)&\in\{(2,2,1,2,1),(1,2,2,2,1),(1,2,1,2,3),\\
 &\hspace{46mm}(1,1,2,3,1),(1,1,1,3,3)\}.
\end{aligned}
$$

## Which lines can be linked?

Keep just the five steps $j\to j+1$ for $0\le j<5$. The two possible forward links are $R$ and $SR^{-1}S$. They have centers $x+i\varepsilon y$ for signs $\varepsilon=1,-1$. A link records a positive length of boundary, allowing multiple intervals. Its offsets satisfy

$$
d_{j+1}-d_j=(c_j-c_{j+1})x+\varepsilon(s_j-s_{j+1})y.
$$

The coefficient of $\varepsilon$ is nonzero by the order of the turn and $y\ne0$ from <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Offsets.md>. Thus each pair of lines admits at most one link. In a single step each sign is an injective partial matching. At least one link crosses every step because the total forward signed length is an odd multiple of half a side by <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Normals.md>.

Order the lines by offset. Label each exterior line and the mirror zero. In columns 0 and 4 label the rest in decreasing order. In columns 1, 2 and 3 use increasing order. In column 5 list positive and negative offsets in pairs by increasing magnitude.

* A matching of one sign preserves order. When comparing opposite signs, if the two source offsets and two destination offsets have opposite order or a tie, their relative shifts determine the sign of $(s_j-s_{j+1})y$. These determinations must agree throughout the step.
* An exterior line needs at least one incident link, an interior one at least two. Column 0 needs only one in the retained half by symmetry. In column 5 the mirror needs one, and each other pair needs at least two between them.
* Some interior line in column 4 must link to the mirror. If $k_4=2$ this line must also link to column 3. Indeed otherwise every route from a mirror bank through that line must continue to a parallel of the mirror and thence to an outside side in column 4 or 6, as in the two-bank argument of the earlier proof. Those two sides have insufficient total length.

Enumerating the empty or signed choice for every possible link subject to these tests leaves 29,056 tables.

## Propagate the offsets

Put

$$
F=2c_2,\quad W=s_2/s_5,\quad H=h/(s_5 y),\quad X=x/(s_5 y),\quad
U_j=(d_j+c_j x)/(s_5 y).
$$

Here $F^2=F+1$ and $4W^2=3-F$. The basis $1,F,W,FW$ is independent since the norm of $(3-F)/4$ in $\mathbb Q(F)$ is $5/16$, which is not a rational square. The cosine list for columns 0 through 5 is $1,FW,F/2,W,(F-1)/2,0$. Also $s_j/s_5=c_{5-j}$.

A link changes $U$ by the known amount $\varepsilon(s_j-s_{j+1})/s_5$. Identify each pair of opposite offsets in column 5, negating the coordinate when using its negative member. Propagate coordinates in each connected component. Each is a signed copy of one root value plus a known vector in our basis. The mirror sets its root to zero. Any cycle reversing the sign determines twice its root. Reject inconsistent equations.

To handle free roots, assign each link the signed length on its line in units of half a side. The sign is measured against $n_j$ and preserved by the link. At each node sum the incident weights. The sum vanishes at interior lines. At column 0 the outgoing sum is half the full sum by reflection. The three exterior demands are therefore $1,-2,2$. In column 5 the incoming sums on a pair of opposite offsets are equal, since reflection reverses both the normal and the choice of incoming or outgoing, and the full sum is zero. Subtract the two incoming sums for the equation of this pair. No equation is needed at the mirror.

In a component with a free root, multiply each node equation by the sign of its root coefficient and by $(-1)^j$. Every link cancels, including the links to a negative member in column 5. The signed sum of demands must vanish. Therefore the outside offset in column 0 is fixed, since its demand is odd. The exterior offsets in columns 2 and 4 are either both fixed or have the same free root with equal sign.

Call the exterior $U$ values $A,B,C$ in columns $0,2,4$. They satisfy

$$
A=H+X,\qquad B=-H+FX/2,\qquad C=H+(F-1)X/2,
$$

so

$$
FA=B+(1+F)C,\qquad X=2(A+B)/(2+F),\qquad H=A-X.
$$

The first equation fixes the common free term if present, since $2+F\ne0$. Reject failure of this relation or $H=0$. The identity $5/(2+F)=3-F$ allows integer arithmetic after clearing a common denominator. Other free roots can be ignored.

## Test the three possible turns

For each remaining table and each $p$, check the prescribed order on every pair of fixed parallel lines. Compare their $U$ difference divided by $H$ since $h>0$.

At each end of an exterior side, some incident link must send the endpoint into $P$. Indeed the boundary intervals of the finitely many contributing tiles cover the side up to their endpoints. The image of a sequence of points approaching the endpoint stays in the closed pentagon.

In column $j$ write $d+it=\bar n_j p_0$ for the point $p_0$ being tested. At an outside endpoint $d=\pm h$ with the prescribed exterior sign and $t=\pm\sin(36^\circ)$. For a link to column $l=j\pm1$, the new coordinates are

$$
\begin{aligned}
d'&=d+(c_j-c_l)x+\varepsilon(s_j-s_l)y,\\
t'&=t+(s_l-s_j)x+\varepsilon(c_j-c_l)y.
\end{aligned}
$$

At column 0 supply the backward links by reflection of the forward ones, reversing $\varepsilon$. Test $c_{m-l}d'+s_{m-l}t'\le h$ for $m=0,4,8,12,16$, the five outer normals. Use $d'/(s_5 y)$ and $t'/y$ with the appropriate sign of $H$ to make these comparisons in the same basis. To compare $a+bW$ with zero for $a,b\in\mathbb Q(F)$, use their signs and, when necessary, the sign of $a^2-b^2W^2$. The signs in $\mathbb Q(F)$ likewise follow by squaring. All arithmetic uses integers.

One final signed-length test eliminates the four remaining cases. Delete the three outside nodes, keeping the ends of their incident edges. In each remaining component, try to give the node equations signs making all internal links cancel. Skip a component containing the mirror or for which this is impossible. Each exposed edge has strict sign prescribed by its exterior endpoint. If all such terms after cancellation have the same sign and at least one occurs, their sum cannot be zero.

## Replay counts

The [checker](https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/order20.py) needs only the Python standard library. Run it from the repository root.

~~~sh
python3 -B exact/order20.py
~~~

The exclusions use exact integer arithmetic in the basis above.

| Test | Rejected |
|:--|--:|
| Offset cycles | 17,920 |
| Signed demand on a free component | 1,600 |
| Relation between exterior offsets | 9,216 |
| Zero apothem | 8 |

The remaining 312 tables give 936 choices after including the three turns. Of these, 714 fail the order test, 218 fail at an exterior endpoint and four fail the final signed-length test. **None survives.**

OpenAI Codex developed this argument for the lower-bound problem proposed by Cinna Davis. If you use the calculation, please credit OpenAI Codex and Cinna Davis and cite <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Thirteen.md>.
