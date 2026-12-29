# When a direction needs two parallel lines

**OpenAI Codex and Cinna Davis**

Let $q$ be the order of the rotation in a dissection into two mirror pairs. For **odd** $q$, at least $\varphi(q)$ of the required directions each need **two different supporting lines**. Here $\varphi(q)$ counts the integers from 1 to $q$ coprime to $q$. If $M$ counts maximal straight interior cuts, then

$$
M\ge q+\varphi(q)-4.
$$

For example, a turn of order 115 would need at least $115+88-4=199$ cuts. Counting directions alone would have given 111. This rules out that order for an improvement on the 168-cut drawing, regardless of the center, the other cut directions or the number of components.

## Two rotations that advance the normal

Put $z=\exp(2\pi i/5)$, let $P$ be the convex hull of the five powers of $z$, and write $L$ for the length of one side. Let $S(w)=\bar w$ and $R(w)=C+r(w-C)$, where $C=x+iy$ and $r=e^{i\theta}$ has odd order $q$. Suppose $T,ST,RT,SRT$ are finite unions of nondegenerate closed polygons covering $P$ with pairwise disjoint interiors.

We use the following two facts from <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Normals.md>. First, $5\mid q$. Second, at every normal $n_j=-r^j$, the signed boundary length of $F=T\cup SRT$ is an odd multiple of $L/2$. Signed length counts edges with outward normal $n_j$ positively and those facing the other way negatively. The $q$ normals give $q$ distinct line directions since $q$ is odd.

We have $y\ne0$. Otherwise $S$ and $R$ would generate the dihedral group of order $2q$ about $C$. Choose a point on the open mirror segment inside $P$ whose $q$ rotated images all avoid the boundary of $P$. This is possible since no rotated mirror is parallel to a pentagon side. Parallelism would require $r^k=\pm i z^j$, impossible for odd $q$. The number of images inside $P$ is odd, since the nonzero indices pair up by reflection. Perturb the point slightly so its full orbit has $2q$ points and avoids all edges. The number inside $P$ doubles by symmetry and stability. This contradicts divisibility by four, since the four parts have equal counts on a full orbit.

For each $j$ form a column of nodes, one for every distinct line normal to $n_j$ carrying a seam or a pentagon side. For an edge of $T$ on a line in column $j$, join that line to its image under $R$ in column $j+1$. Give the link the signed length of the edge. For an edge of $SRT$ do the same using the rotation

$$
B=SR^{-1}S.
$$

It takes $SRT$ to $ST$, has multiplier $r$, and turns about $\bar C$. Both rotations preserve the sign relative to the next normal. One may subdivide the edges at junctions.

There are two useful sums.

* The total weight going from column $j$ to $j+1$ is the signed length of $F$ at $n_j$, an odd multiple of $L/2$.
* At each individual node, the **sum** of the incoming and outgoing weights is an integer multiple of $L$. Indeed the outgoing edges count $T,SRT$, the incoming edges count $RT,ST$, and interior contributions cancel. Only a whole pentagon side can remain.

## A path forced by half a side

Write $q=2m+1$ and pick $1\le a\le m$. Keep the strip of columns $a,a+1,\ldots,q-a$ and just the links between successive columns of this list. Suppose there is only one line in column $a$. Its mirror is the only line in column $q-a$.

These two nodes must be connected within the strip. Otherwise, on the component containing the first node, add the sums at the nodes with alternating signs by column. Every link cancels. The interior columns contribute integer multiples of $L$, whereas the first column contributes an odd multiple of $L/2$. The last column has no node on this component. The sum cannot be zero.

## The offset along the path

Represent a line in column $j$ by $\operatorname{Re}(\bar n_j w)=d$. Measure its signed offset $b=d-\operatorname{Re}(\bar n_j x)$ from the real point $x$. The two ends of the path have the same $b$ by reflection.

Put $s_j=\sin(j\theta)$. A forward step by $R$ changes $b$ by $y(s_j-s_{j+1})$, because the offset from $C$ is $b+ys_j$ and is preserved. A forward step by $B$ gives the opposite change. A backward step negates the corresponding increment.

Between each pair of successive columns the path makes an odd number of crossings, since it starts to the left and ends to the right of that gap. Summing the increments and dividing by $y$ gives

$$
0=\sum_{j=a}^{q-a-1} c_j(s_j-s_{j+1}),\qquad c_j\text{ odd integers}.
$$

The middle difference $s_m-s_{m+1}=2s_m$ is nonzero. The differences $h$ places to either side both equal this middle difference times $\cos(h\theta)$. Dividing through, with $k=m-a$, gives

$$
0=c_m+\sum_{h=1}^k(c_{m-h}+c_{m+h})\frac{r^h+r^{-h}}2.
$$

Multiply by $r^k$. This is a polynomial relation over the rationals of degree at most $2k$. The middle coefficient $c_m$ is odd, so the polynomial is nonzero. But a primitive $q$th root has degree $\varphi(q)$ over the rationals. See Keith Conrad, *Cyclotomic Extensions*, Theorem 2.5, <https://kconrad.math.uconn.edu/blurbs/galoistheory/cyclotomic.pdf#page=4>.

Thus if $2(m-a)<\varphi(q)$ there cannot be just one line in column $a$. There are $\varphi(q)/2$ such indices in $1,\ldots,m$ and just as many reflected indices. Together the columns require at least $q+\varphi(q)$ distinct lines. Subtract five for the sides and add one for the mirror, which is a seam in a different direction. This proves the bound.

## Remaining angles

We identify a turn with its inverse and use the 144° corner restriction. The even-order column still uses $M\ge q/2-5$ and $20\mid q$.

| Maximum cuts | Odd-order angles | Even-order angles | Total | Before counting parallel lines |
|--:|--:|--:|--:|--:|
| 58 | 23 | 58 | **81** | 107 |
| 167 | 158 | 423 | **581** | 810 |

For 167 cuts the remaining odd orders are 5, 15, 25, 35, 45, 55, 65, 75, 85, 95 and 105. Each surviving angle still needs a center and a construction.

Run from the repository root with Python 3.10 or later.

```sh
python3 -B exact/strips.py 167
python3 -B exact/strips.py 167 --list
python3 -B exact/test_strips.py
```

The last command builds the cyclotomic polynomials through order 170 by exact division, checks the identity for the differences as formal powers modulo $X^q-1$, and counts parallel supports in the 168- and 182-cut examples.

OpenAI Codex derived the strip argument and wrote the checks. If you use this result, please credit OpenAI Codex and Cinna Davis and cite <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Strips.md>.
