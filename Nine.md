# A switch on the mirror forces at least 24 cuts

**OpenAI Codex and Cinna Davis**

Take two mirror pairs related by a 144° turn. Use the notation of the [22-cut bound](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Support144.md). Thus at least nine cuts have directions $z^j$ and at least thirteen have directions $iz^j$. Each cut is one maximal straight interior interval.

**Claim.** Exactly nine axial cuts require $a=4\tau$ or $a=2\varphi$. In either case the whole drawing requires at least 24 cuts. In particular 24 holds at every 144° center, since the axial count is odd. The whole mirror is one cut. Reflection pairs all other axial cuts. Hence if the count exceeds nine, the two families give at least $11+13=24$ cuts.

The case $a=2$ is already excluded by the fixed-motion bound of 17 axial cuts in <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Rays.md>. In unit coordinates $R(w)=z^2w+(1-z^4)/4$ at this scale.

Checking the colors around two crossings [raises this to 26 cuts](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Switch144.md).

## Locating the four pairs

Suppose there are nine axial cuts. Each axial support then has a single seam interval. Besides the mirror we already need the lines with $j=\pm2$ and $k=0,\varphi^2$. Write $(j,k)$ for an axial line.

At a mirror point $p$ close to the right end $a$ the colors are $RT,SRT$. At $R^{-1}p$ on $(-2,0)$ the color $T$ is paired with $ST$. Indeed the support proof excludes $SRT$ by $R^{-1}SR^{-1}a$ outside. Also $RT$ would require $R^{-2}a$ in the closed pentagon, whereas $\operatorname{Re}(z^{-1}R^{-2}a)=a+\tau s^2>a$. Thus $RSR^{-1}p$ requires the line $(-1,\varphi^2)$, paired with $(1,-\varphi)$.

One more reflected pair remains. At $(2,0)$ the additional link besides the mirror requires $(-1,0)$, $(0,\varphi^2)$ or $(1,\varphi^2)$. At $(-1,\varphi^2)$ the additional link besides $(2,\varphi^2)$ requires $(1,\varphi^2)$, $(-2,-\varphi)$ or $(-1,-\varphi)$. The only pair meeting both requirements is $(1,\varphi^2),(-1,-\varphi)$.

## One translated interval equation

Use the common tangent coordinate

$$
q=\frac{\operatorname{Re}(z^{-j}(p-C))+ha+\operatorname{Re}C}{\delta},
\qquad \delta=\sqrt5/2.
$$

A turn preserves $q$. Under reflection its changes at $j=0,\pm1,\pm2$ are respectively $0,\pm1/2,\pm\tau/2$. The mirror runs from $0$ to $W=(1+h)a/\delta=\varphi a$.

The $T,ST$ part of the mirror is a single interval. Its image under $R$ gives the $RT$ bank on $(2,0)$, where the other bank must be $SRT$, and conversely this accounts for the entire seam there. Similarly the $RT,SRT$ part of the mirror corresponds to the whole $T,ST$ seam on $(-2,0)$. The forced endpoint colors show the two intervals are $[0,t]$ and $[t,W]$ respectively. As usual all interval identities ignore endpoints.

The displacements below are measured along the line, in the direction of $z^j$. Use the shifted coordinate $q-\tau/2$ on $(1,\varphi^2)$ and $(-1,\varphi^2)$. The first line has $T$ precisely on $A=[0,t]$. This follows by reflecting the $SRT$ bank on $(2,0)$, then turning back. The second has $RT$ precisely on $B=[t-\tau,W-\tau]$, by reflecting the $ST$ bank on $(-2,0)$, then turning forward.

Let $K$ be the positions of $T$ on $(-1,\varphi^2)$, equivalently those of $RT$ on $(1,\varphi^2)$. On the first line $(1,\varphi^2)$ the only other available color is $ST$ and on the second it is $SRT$. Their positions are $A\triangle K$ and $B\triangle K$, respectively, since every seam has two banks. Reflection, then rotation, then reflection sends the former positions to the latter with shift $1$. We get

$$
K\triangle(K+1)=B\triangle(A+1).
$$

Also $A\cup K$ and $B\cup K$ are single intervals.

Both mirror lengths $t$ and $W-t$ are at most $2+\tau$. For if $t-\tau>2$, the bounded set $K$ is empty below 1, fills $(1,2)$ and misses $(2,\min(3,t-\tau))$ by the displayed equation. Thus $B\cup K$ is split. Reverse the coordinate by $v\mapsto W-\tau-v$ and translate the equation by $1$. This interchanges $A,B$ and gives the other bound.

## Possible lengths on the mirror

The multiset of endpoints on the right, reduced modulo one, must have even multiplicity in every class. Each endpoint of a component of $K$ occurs twice on the left modulo one, and symmetric difference cancels endpoints in pairs. Thus

$$
0,\quad t,\quad t-\tau,\quad W-\tau
$$

pair off modulo one. The middle two cannot be paired. Consequently either both $t,W-t$ are integers, or both are $\tau$ plus integers.

Since $W=\varphi a\in2\mathbb Z[\varphi]$ and $W>\varphi^2$, the integer possibility forces $t=W-t=2$, hence $a=4\tau$. In the second case $t=\tau+k$ and $W-t=\tau+l$ for $k,l\in\{0,1,2\}$. Their sum $k+l$ is even and positive. Sum two gives the previously excluded $a=2$, while sum four gives $t=W-t=\varphi^2$ and $a=2\varphi$.

## The switch on the mirror needs another line

Suppose there are at most 23 cuts. Then in addition to the nine axial cuts there are 13 or 14 side cuts and none in any other direction. Indeed any direction outside these two families needs at least a reflected pair.

The point $x_{\star}=-ha+\delta t$ where the mirror banks change needs another seam through it. Without one, each half of a small disk would have constant color. The eight axial supports off the mirror meet it only at $-h$ and $1$, as follows by putting $p$ real in their label equations. Neither is $x_{\star}$ in either remaining case.

The side graph must therefore contain one of the following three interior vertices for the appropriate row. Substitution of $x_{\star}$ in the three side labels gives $b_D=-2\varphi t$, $b_V=\tau-\varphi a-t$ and $b_H=-\varphi^3a+\varphi^2t$.

| $a$ | $x_{\star}$ | $D$ label | $V$ label | $H$ label |
| --- | --- | --- | --- | --- |
| $4\tau$ | $\sqrt5-2$ | $-4\varphi$ | $\varphi-7$ | $-2-2\varphi$ |
| $2\varphi$ | $\tau/2$ | $-2-4\varphi$ | $-4-2\varphi$ | $-2-3\varphi$ |

The component containing the three outside vertices costs at least 11 by the earlier enumeration. Any other component costs at least four. A single $D$ needs a neighbor, and one $D$ together with one $H$ or $V$ cannot give the latter degree two. Therefore all side supports are in the enumerated component.

The [graph checker](https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/nine.py) through cost 14 leaves 1, 5, 10 and 12 lists at costs 11, 12, 13 and 14. None contains any of the six vertices in the table. This excludes 23 cuts and proves the claim.

## Check the calculation

Run these commands from the root of <https://github.com/1337isnot1337/pentagon-dissection> with Python 3.10 or later. The [tests](https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/test_nine.py) check the coordinate changes and the switch table in the quadratic field, then repeat the graph census.

```sh
python3 -B exact/nine.py
python3 -B exact/test_nine.py
```

OpenAI Codex developed the switch argument for the simplification problem proposed by Cinna Davis. If you use this work, please credit OpenAI Codex and Cinna Davis and cite <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Nine.md>.
