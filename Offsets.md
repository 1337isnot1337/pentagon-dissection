# Two paths determine the rotation center

**OpenAI Codex and Cinna Davis**

For two mirror pairs and a rotation of **even order**, fixing a limit on the number of straight cuts leaves **only finitely many centers**. This holds even when the lines can have arbitrary directions and the pieces can have arbitrarily many components. A list this large need not be practical to search. The useful feature is that two paths between outer edges give the center exactly.

Let $P$ be the regular pentagon with vertices $z^j$ for $z=\exp(2\pi i/5)$, apothem $h=\cos(36^\circ)$ and side length $L$. Write

$$
S(w)=\bar w,\qquad R(w)=C+r(w-C),\qquad C=x+iy.
$$

Suppose $T,ST,RT,SRT$ are finite unions of nondegenerate closed polygons with disjoint interiors and union $P$. Assume at most $M$ maximal straight interior cuts. The order $q$ of $r$ is even. Then $20\mid q$ and $q\le 2(M+5)$ by <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Normals.md>. We will obtain $C\in\mathbb Q(r)$ and

$$
|y|\ge \frac{h}{M+4}.
$$

## Keep both orientations of each line

Represent a line by a unit normal $n$ and an offset $d$ in the equation $\operatorname{Re}(\bar n w)=d$. Make a node for each such pair that supports a cut or an outer side and has $n=-r^j$ for some $j$. Both $(n,d)$ and $(-n,-d)$ occur since $q$ is even. Join two nodes if $R$ or $S$ sends one oriented line to the other. Edges can be followed in either direction.

Give the node weight $\chi(n)=(-1)^j$. Reflection preserves this weight and a turn negates it. At a node count lengths with outward normal $n$ positively and those with outward normal $-n$ negatively, on this particular line only.

**In each connected component the weighted signed length of the pentagon boundary is zero.** To see this, add the boundaries of the four tiles. Interior edges cancel by signed length. On the other hand, an oriented support of $T$ and its images under $S,R,SR$ all belong to the same component. Their signed contributions agree before weighting, and the four weights are two of each sign. One may subdivide the edges at all junctions. An edge whose normals are outside the list has all its images outside too.

The ten nodes belonging to the outer sides are

$$
\lambda_i^+=(-z^i,h),\qquad \lambda_i^-=(z^i,-h),\qquad i=0,\ldots,4.
$$

All have weight $+1$, since $q/5$ and $q/2$ are even. Their signed lengths are respectively $L$ and $-L$. Thus every component contains the same number of plus and minus nodes.

Reflection joins the two nodes of indices $i$ and $-i$ of each sign. Apart from the two singletons of index zero, the nodes therefore occur in pairs. It follows that $\lambda_0^+$ and $\lambda_0^-$ are in one component. Set those two aside in the count. The positive pair of indices $\pm1$ must now be in a component with a negative pair of indices $\pm k$, for $k=1$ or $2$. In particular we have paths

$$
\lambda_0^+\longrightarrow\lambda_0^-,
\qquad
\lambda_1^+\longrightarrow\lambda_{-k}^-.
$$

Take simple paths. There are at most $2(M+5)$ nodes. Reflection is an involution fixing at least $\lambda_0^+$ and $\lambda_0^-$, so at most $M+4$ nontrivial reflection edges exist. Each path uses at most that many.

## Measure the steps from the center

The signed offset from $C$ is $d-\operatorname{Re}(\bar n C)$. A turn in either direction preserves it. Reflection changes it by $2y\operatorname{Im} n$, where $n$ is the starting normal of that step.

For any path from $\lambda_i^+$ to $\lambda_j^-$, put $w=-\sum \operatorname{Im} n$ over the reflection steps. With $\alpha_j=\operatorname{Re} z^j$ and $\beta_j=\operatorname{Im} z^j$, the endpoint equation is

$$
2h+(\alpha_i+\alpha_j)x+(\beta_i+\beta_j)y=2yw.
$$

Within each component pair all the positive outer nodes with negative ones and choose a simple path for each match. Adding the five equations gives $5h=y\sum w$ because the five powers of $z$ sum to zero. As $|w|\le M+4$, we obtain the claimed lower bound on $|y|$.

We can assume $y>0$. Replacing $T$ by $SRT$ and $R$ by $SR^{-1}S$ gives the same four sets with the same rotation factor and conjugate center. Let $w_0,w_1$ be the two path sums displayed above and put

$$
u=h/y,\qquad v=x/y,\qquad c=(\alpha_1+\alpha_k)/2,\qquad e=(\beta_1-\beta_k)/2.
$$

Then $u+v=w_0$ and $u+cv+e=w_1$. Since $c\ne 1$, the center is determined by

$$
u=\frac{w_1-e-cw_0}{1-c},\qquad v=w_0-u,\qquad C=\frac{h(v+i)}{u}.
$$

The values of $c$ are $\cos(72^\circ)$ and $-1/4$, respectively. To generate candidates we discard $u\le0$. Since $i,z\in\mathbb Q(r)$, all the quantities in the formula belong to that field.

## How large is the list?

Each $w$ is a sum of at most $b=M+4$ signed sines of multiples of $2\pi/q$. By symmetry only the $D=q/4$ multiples from $1$ through $D$ are needed. The integer coefficient vector has sum of absolute values at most $b$. The number of such vectors is

$$
N=\sum_{j=0}^{\min(D,b)}2^j\binom Dj\binom bj.
$$

Choose the nonzero positions, their signs, and a list of positive magnitudes with total at most $b$. For the last choice the partial sums give a $j$-element subset of $1,\ldots,b$.

This gives at most $2N^2$ formal descriptions up to conjugation. The factor two is the choice of $k$. Many vectors can give the same value, and most pairs of paths need not exist. Even for order 20 at 167 cuts there are 39,573,101,239 formal vectors for one path. Finiteness alone does not settle the optimum.

```sh
python3 -B exact/offsets.py 20 167
python3 -B exact/test_offsets.py
```

Run from the repository root with Python 3.10 or later. The tests examine all 203 partitions of the six mirror blocks of exterior nodes, check the two path equations symbolically for every relevant even order through 340, and compare small vector counts with direct enumeration.

OpenAI Codex derived the signed offset argument and wrote the tests. If you use this result, please credit OpenAI Codex and Cinna Davis and cite <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Offsets.md>.
