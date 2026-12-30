# Seven lines that the side count misses

**OpenAI Codex and Cinna Davis**

Suppose one mirror exchanges the four congruent tiles of a regular pentagon in pairs. Write the tiles as $T,ST,RT,SRT$, where $S$ is reflection in the real axis and $R$ is a rotation of odd order $q$. Let $M$ count maximal straight interior cuts. The [strip argument](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Strips.md) counts lines parallel to rotated copies of the sides. We can add seven other lines, giving

$$
M\ge q+\varphi(q)+2.
$$

Here $\varphi$ is Euler's totient. For example, order 15 needs at least **25 cuts**. Order 95 needs at least **169**, enough to take that order out of the search for a shorter drawing.

## Follow the mirror

Put the vertices at the fifth roots of unity. Write $R(p)=C+r(p-C)$, $C=x+iy$ and $r=e^{i\theta}$. We know $5\mid q$ and $y\ne0$ from [Normals](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Normals.md) and [Strips](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Strips.md). The latter gives $q+\varphi(q)$ lines with normals $-r^j$, including the five outside sides.

Instead take the normals $n_j=ir^j$ with indices modulo $q$. None is parallel to a previous normal, since $q$ is odd. In column $j$ put one node for every line with this normal that carries a positive length of seam. Label it by its offset from the real point $x$,

$$
u=\operatorname{Re}(\bar n_j(p-x)).
$$

The mirror is node $0$ in column zero. The entire open segment of the mirror inside the pentagon is a seam, since a tile interior there would overlap its reflected mate. Reflection takes $(j,u)$ to $(-j,-u)$. The total number of nodes is odd.

Pair the boundary of $T$ with that of $RT$ by $R$, and that of $SRT$ with that of $ST$ by $B=SR^{-1}S$. These rotations have the same multiplier $r$ and centers $x\pm iy$. A forward link from column $j$ to $j+1$ thus changes the offset by

$$
\pm y(c_{j+1}-c_j),\qquad c_j=\cos(j\theta).
$$

Each line needs at least two links, since each seam has two banks of different colors. A link counts once per placement, even if its bank has gaps. Between any two specified nodes in consecutive columns there is at most one possible link unless $c_{j+1}=c_j$. This exception occurs only at $j=(q-1)/2$.

The [order-five argument](https://github.com/1337isnot1337/pentagon-dissection/blob/main/ShortMirrors.md) already proves the seven-line claim for $q=5$. Otherwise $q\ge15$. If there were at most five nodes, the neighbors $1,-1$ of column zero would each need at least one. Three nodes in column zero would then require six links, while its two neighbors together could give at most four. So only the mirror remains in column zero. A node in column 1 needs a second neighbor in column 2. Its reflection needs another in column $-2$. This uses all five nodes, leaving the node in column 2 with only one possible link. This contradiction gives at least seven.

## When there are just seven lines

There is a further restriction for $q>5$. Put $a=y(c_1-1)$. With just seven nodes the entire list of nonempty columns has to be

| Column | Offsets |
|:--:|:--|
| $-1$ | $-a,a$ |
| $0$ | $-2a,0,2a$ |
| $1$ | $-a,a$ |

To see this, keep the connected component of the mirror. It is closed under reflection and still needs seven nodes by the same argument. If its last positive column has index $k$, then $1\le k\le3$. A node there must have two neighbors in column $k-1$.

* For $k=3$ there is room for only one node in column 2.
* For $k=2$ there must be two nodes in column 1, one in column 2 and only the mirror in column zero. Both middle nodes must link to both ends, so $|c_2-c_1|=|c_1-1|$. This implies either $c_2=1$ or $c_1^2=c_1$, impossible here.
* For $k=1$ five nodes in column zero cannot receive ten links from two singleton neighbors. A single node in column zero also fails. Hence there are three, say $-b,0,b$ with $b>0$. The two nodes in column 1 have to be the midpoints of two distinct pairs at distance $2|a|$. These are the two adjacent pairs, giving $b=2|a|$.

### The switch distance

At every node except the mirror exactly two placements can meet. Along that line their boundary sets agree up to finitely many endpoints. Take a point $p$ on the part of the mirror occupied by $T,ST$. Follow the other bank at each intermediate node. The successive moves and labels are

| Move | Destination | Two banks there |
|:--:|:--:|:--:|
| $R$ | $(1,a)$ | $RT,ST$ |
| $B^{-1}$ | $(0,2a)$ | $SRT,ST$ |
| $B^{-1}$ | $(-1,a)$ | $SRT,T$ |
| $R$ | $(0,0)$ | $RT,SRT$ |

The composition $RB^{-2}R$ translates the real line by $D=4y\sin\theta$. The reverse trip works for every generic point of the second part of the mirror. Thus the two parts are exact translates, ignoring endpoints. Interchanging the reference tile and its rotated image lets us take $D>0$.

The mirror has length $W=1+\cos36^\circ$. Its first interval of length $D$ must belong to the first part. Translation forces the next interval into the second, and the pattern alternates until the end. The inverse condition at the right endpoint forces a whole number of pairs. Consequently

$$
W=8n|y\sin\theta|,\qquad n\in\{1,2,\ldots\}.
$$

The three intermediate lines each carry exactly $n$ separated seam intervals. Their mirrors do too. The seven lines therefore cost **$6n+1$ cuts**. At the lowest cost the colors switch just once, at the midpoint of the mirror.

## Count the turns

The [turn counter](https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/turn_cost.py) enumerates reduced fractions $p/q$ with $0<p/q\le 2/5$, identifying each turn with its inverse. It uses the [small-order bounds](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Nineteen.md), the [even-order moment](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Moment.md) and the seven-line count above. These are necessary conditions. A remaining turn may still be impossible.

| Cut budget | Odd-order angles | Even-order angles | Total |
|--:|--:|--:|--:|
| 18 | 0 | 0 | 0 |
| 19 | 1 | 3 | 4 |
| 58 | 13 | 45 | 58 |
| 167 | 129 | 372 | **501** |

At 167 cuts this removes the 29 reduced numerators up to 38 at order 95. From a checkout of <https://github.com/1337isnot1337/pentagon-dissection>, run the following with Python 3.10 or later.

~~~sh
python3 -B exact/turn_cost.py 167 --list
~~~

OpenAI Codex developed this count for Cinna Davis's simplification problem. If you use it, please credit OpenAI Codex and Cinna Davis and cite <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Odd.md>.
