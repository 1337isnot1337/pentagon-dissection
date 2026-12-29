# Counting the lines next to a mirror

**OpenAI Codex and Cinna Davis**

Let $T$ be a finite union of nondegenerate closed polygons. Suppose $T,ST,RT,SRT$ cover the regular pentagon with vertices the fifth roots of unity and have disjoint interiors. Let $S$ be conjugation and $R$ the rotation with center $C=x+iy$ and multiplier $r=e^{i\theta}$ of order $q$. We count maximal straight interior seams, continuing through crossings but stopping at gaps.

**Every such drawing needs at least eleven cuts.** For orders other than five and twenty this follows from the direction count in <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Normals.md>. That count also restricts the orders to odd multiples of five and multiples of twenty. We use $y\ne0$, proved for odd orders in <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Strips.md> and for even orders in <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Offsets.md>.

## What must meet a line?

We count an incidence once per tile having a positive length of boundary on a line. An interior support needs at least two incidences, a pentagon side at least one. Count a line only if some such positive length exists. In each direction column $j$ use unit normal $n_j=n_0r^j$ and write $d_j$ for the signed offset of a line in that column. For a new orientation of a line keep the sign of the corresponding normal.

Pair $T$ with $RT$ and $SRT$ with $ST$. In the forward direction the two isometries are $R$ and $B=SR^{-1}S$, rotations with the same multiplier and centers $x+iy$ and $x-iy$. An incidence in column $j$ must link to an incidence in column $j+1$ or $j-1$, according to which member of a pair it comes from. A forward link from one line to another has

$$
d_{j+1}-d_j = x\operatorname{Re}(n_{j+1}-n_j)
    +\varepsilon_j y\operatorname{Im}(n_{j+1}-n_j),\qquad \varepsilon_j\in\{1,-1\}.
$$

If the imaginary parts differ, a given pair of lines allows at most one of the two links. Each link accounts for only one placement at each end. This bound applies to incidences even when a tile contributes several disjoint intervals on one line.

Every point in the open segment of the mirror inside the pentagon lies on a seam. No tile interior can contain such a point because reflection sends it to a different tile. We call the two sides of a seam its banks. Each bank on the mirror contributes the full length of the segment, up to finitely many points.

## Order five

The strip argument in <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Strips.md> already requires four interior lines parallel to pentagon sides. Set $n_0=i$. All five columns here are disjoint from those side directions. Reflection takes column $j$ to $-j$ with reversed normal. Noncentral supports in column zero come in pairs about the mirror. Thus the total number of supports in this family is odd.

Suppose there were at most six. The mirror forces supports in columns $1$ and $-1$, so we actually have at most five. Write $c_j=\cos(j\theta)$. The imaginary part of $n_j$ is $c_j$. Consecutive values differ except at the step from $2$ to $-2$.

* If column zero has three lines, each neighbor has just one. At most four links can meet column zero, two from each side. Its three interior lines need at least six incidences.
* If column zero has only the mirror and column $2$ is absent, a support in column $1$ can link only to the mirror. That gives at most one incidence.
* The only remaining possibility is one line in each of the five directions. At the line in column $1$, both links $0\to1$ and $1\to2$ are necessary. The line in column $2$ also needs a link to the line in column $-2$.

Subtract the projection of the real point $x$ from every offset, calling the result $u_j$. Then $u_0=0$ and $u_{-j}=-u_j$. The last link gives $u_{-2}=u_2$, since $c_{-2}=c_2$. Thus $u_2=0$, and the first two steps give

$$
\varepsilon_0(c_1-1)+\varepsilon_1(c_2-c_1)=0.
$$

Equal signs force $c_2=1$. Opposite signs give $1+c_2=2c_1$, so $c_1^2=c_1$. Both are impossible for order five. This family therefore needs at least seven interior lines. Together with the four side-parallel cuts we obtain eleven.

## Order twenty

Take $n_j=-r^j$. There are ten unoriented columns because $n_{j+10}=-n_j$. Even columns are parallel to pentagon sides. In the notation $h=\cos(36^\circ)$, the outside lines in columns $0,2,4$ have offsets $h,-h,h$ respectively. Columns $1,3,5,7,9$ all require interior cuts by the signed-length recurrence in <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Normals.md>. Column $5$ contains the mirror.

Put $c_j=\cos(j\theta)$ and $s_j=\sin(j\theta)$. Consecutive sine values are distinct, since $(2j+1)\theta$ cannot equal $\pi$ modulo $2\pi$ for a primitive twentieth root. Each link satisfies

$$
d_{j+1}-d_j=(c_j-c_{j+1})x+\varepsilon_j(s_j-s_{j+1})y.
$$

Consequently there is at most one link for each pair of adjacent lines.

### The two banks are too long

Let $L=2\sin(36^\circ)$ be the side length and $m=1+h$ the length of the mirror segment. We will use

$$
2m>3L.
$$

Indeed $m/L=\frac12\cot(18^\circ)$ and $\cot^2(18^\circ)=5+2\sqrt5>9$.

All intervals on the two banks of the mirror are paired to columns $4$ and $6$. The two corresponding outside edges can receive at most $2L$ in total. Hence there must be at least one interior support in these columns. By reflection there is one in each.

**Either column 2 also has an interior support or column 4 needs at least two interior supports.** Suppose otherwise. Write $t$ for the only interior support in column $4$. Its reflection is the only interior support in column $6$. Both must receive a positive length from the mirror, since some interior support must and reflection exchanges the two.

Follow a bank on the mirror, keeping its tile label. Pair it to the neighboring column. If this leads to an outside edge, stop. Otherwise suppose it leads to $t$, using reflection for the other case. Cross to the other bank of $t$ and pair that bank. It cannot lead back to the mirror, since there is at most one link between the two lines. Two cases remain.

* **Column 3.** Cross to the other bank of this interior line and pair once more. This cannot return to $t$ because there is at most one link between those two lines. It therefore ends at an outer side in column $2$ or $4$.
* **A line parallel to the mirror.** Of the two possible links from $t$ toward column $5$, one goes to the mirror and the other goes to this parallel line. The reflected support in column $6$ can link only to the mirror and to the opposite parallel. Thus crossing to the other bank and pairing again ends at an outer side in column $4$ or $6$.

Each move preserves length, and the resulting outside intervals are counted at most once. Indeed pairing and crossing a seam are both involutions on labeled banks, after removing the finitely many junctions and their preimages. A path reverses uniquely from its final bank until it reaches the mirror.

The two outer sides in columns $4,6$ give at most $2L$. Only half of the side in column $2$ is paired toward column $3$. To check this, let $D_j$ count the signed boundary length with normal $n_j$ in $T\cup SRT$, as in <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Normals.md>. The first three values are $L/2,-L/2,-L/2$. All edges in column $2$ lie on its outside side, with normal $-n_2$. Thus the part of that side belonging to $T$ or $SRT$ has length $L/2$. These are exactly the two placements paired forward. Reflection supplies the same bound for column $8$ toward $7$.

The images of the two banks now have total length at most $3L$, less than $2m$. This proves the alternative.

### The only possible extra pair of lines

Suppose there are at most ten cuts. The five odd columns each need a cut, columns $4,6$ each need one, and the alternative above requires another reflected pair. At most one cut remains. Any extra support fixed by reflection must be the mirror itself or perpendicular to it. Thus columns $1,3,5$ have exactly one line each. Column $0$ may have an extra line.

Column $4$ cannot contain two interior supports. Together with its outside side they would need at least five incidences. The single line in each neighboring column offers only two possible links, making four in total.

Consequently columns $2$ and $4$ have one interior support each. Write their offsets as $u$ and $t$. At each of these two interior supports, both links to the neighboring lines are necessary. The outside line in column $0$ links to column $1$, since reflection exchanges its two possible neighboring columns. Thus we have a path with offsets

$$
h,\quad d_1,\quad u,\quad d_3,\quad t,\quad 0.
$$

The outside line with offset $-h$ in column $2$ must also link to column $1$ or $3$. Likewise the outside line with offset $h$ in column $4$ must link to column $3$ or $5$. Each such link uses the opposite sign from the path on the corresponding step, since the two parallel lines are distinct.

### An odd coefficient

Put $F=2c_2$, $a=c_2=F/2$, $b=c_4=(F-1)/2$. Then $F^2=F+1$, $s_4=F s_2$, and

$$
1+a=F(a+b)=F^2(1-b).
$$

We have $s_5=\pm1$, $s_1=s_5 b$, $s_3=s_5 a$. The number $s_2$ lies outside $\mathbb Q(F)$ because its square $(3-F)/4$ has norm $5/16$, which is not a rational square.

For clarity, a projection is needed only **after** eliminating $x$. Write $P$ for the $\mathbb Q(F)$-linear map sending $s_5$ to $1$ and $s_2$ to zero on their two-dimensional span. Put $v_j=\varepsilon_j(s_j-s_{j+1})$ on our path. Write $\delta=(u+h)/y$. The extra link at column $2$ gives

$$
\delta=2v_1\quad\text{or}\quad\delta=-2v_2,\qquad
D=P(\delta)=(F-1)\varepsilon_1\quad\text{or}\quad F\varepsilon_2.
$$

The first two steps give $-2h=(1-a)x+(v_0+v_1-\delta)y$. The last three give $h=ax+(v_2+v_3+v_4+\delta)y$. Adding the first equation to twice the second gives $(1+a)x+M y=0$ with

$$
P(M)=b(\varepsilon_1-\varepsilon_0)+2a(\varepsilon_3-\varepsilon_2)-2\varepsilon_4+D.
$$

The extra link at column $4$ gives one of the following.

**The link goes to column $5$.** Then $-h=bx-v_4 y$, so $(a+b)x+N y=0$ with $N=v_2+v_3+\delta$. Since $y\ne0$ we obtain

$$
0=P(M-FN)=b(\varepsilon_1-\varepsilon_0+\varepsilon_3-\varepsilon_2)-2\varepsilon_4+(1-F)D.
$$

In the basis $1,b$, the constant coefficient is $-2\varepsilon_4-\varepsilon_1$ or $-2\varepsilon_4-\varepsilon_2$, an odd integer.

**The link comes from column $3$.** Follow the first three steps and use this link in place of the fourth. The two ends both have offset $h$, so $(1-b)x+N y=0$ with $N=v_0+v_1+v_2-v_3$. Thus

$$
0=P(M-F^2N)=\frac{\varepsilon_0-\varepsilon_1+\varepsilon_2+\varepsilon_3}{2}+2F\varepsilon_3-2\varepsilon_4+D.
$$

In the basis $1,F$, the coefficient of $F$ is $2\varepsilon_3+\varepsilon_1$ or $2\varepsilon_3+\varepsilon_2$, also odd.

Both cases contradict the irrationality of $F$. This proves the eleven-cut bound in order twenty.

OpenAI Codex developed the line and length arguments for the lower-bound problem proposed by Cinna Davis. If you use this proof, please credit OpenAI Codex and Cinna Davis and cite <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/ShortMirrors.md>.
