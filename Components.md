# Every color needs at least four interior components

**OpenAI Codex and Cinna Davis**

Keep the four motions of the 168-cut drawing and allow cuts on any lines. One color must have at least **four connected components of its interior**. The proof uses the order of contacts along the pentagon boundary. It allows two components to touch at a point.

The key observation is that a path joining two parts of the bottom edge would enclose a region. Moving the path to a second edge would enclose a different region. Together these two restrictions force an entire segment to lie in the way of the original path. A separate finite test raises the bound to five at <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Contacts.md>.

![A path with endpoints on the bottom edge, its image on the top edge, and a chord the path cannot cross](https://raw.githubusercontent.com/1337isnot1337/pentagon-dissection/main/figures/Separating-arc.png)

## Suppose three components suffice

Use the complex plane with the positive real axis pointing up in the drawing. Put $z=\exp(2\pi i/5)$, $P=\operatorname{conv}\lbrace 1,z,z^2,z^3,z^4\rbrace$ and $H=\operatorname{int}(P)\cap\lbrace \operatorname{Im}w>0\rbrace$. Write

$$
S(w)=\bar w,\qquad R(w)=z^2w+(1-z^4)/4,\qquad F=SR,\qquad G=RS.
$$

The sets $T,ST,RT,SRT$ cover $P$ with disjoint interiors. Each is a finite union of closed polygons with nonempty interior. Split the interior of $T$ by the signs of $\operatorname{Im}w$ and $\operatorname{Im}R(w)$. Neither quantity vanishes there. The three combinations $++,-+,+-$ are all necessary by the finite pairing argument at <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Bounds.md>.

With only three components, each of those combinations is connected and the fourth is absent. Fold each component into $H$ by reflecting it if needed. This gives six pairwise disjoint connected open sets in $H$.

| Signs | First member | Second member |
|:--|:--|:--|
| $++$ | $A=T^\circ_{++}$ | $A'=R(A)$ |
| $-+$ | $B=S(T^\circ_{-+})$ | $B'=G(B)$ |
| $+-$ | $C=T^\circ_{+-}$ | $C'=F(C)$ |

Here $T^\circ_{ij}$ denotes the indicated sign class in the interior. The six sets cover $H$ except for a subset of the finitely many edges. In particular, their union is dense in $H$. We will only force contacts by approaching the boundary from the interior.

## The bottom edge and the top vertex

Set $r=\cos 36^\circ$, $a=\sin 36^\circ$. Then $z^2=-r+ia$. On the bottom side of $H$ take $m=-r+ia/2$, halfway from $-r$ to $z^2$. A direct calculation gives

$$
G(m)=1,\qquad F(m)=q=(1+z)/2,\qquad G(-r/2)=1/2.
$$

For $w=x+iy$ the following four affine functions record which side of a line a point occupies.

$$
\begin{aligned}
\alpha(w)&=\operatorname{Im}R(w)=a(x+r/2)-ry,\\
\psi(w)&=\operatorname{Im}G(w)=a(x+r/2)+ry,\\
\beta(w)&=\operatorname{Im}F^{-1}(w)=a(1/2-x)+ry,\\
\gamma(w)&=\operatorname{Im}R^{-1}(w)=a(1/2-x)-ry.
\end{aligned}
$$

In particular, $\alpha>0$ on $A$, $\alpha<0$ on $C$, $\psi>0$ on $B$, $\beta>0$ on $C'$ and $\gamma>0$ on $A'$.

Since $T\subset P\cap R^{-1}P$ and $R^{-1}P=P+ia/2$, the sets $A,C$ lie in $P+ia/2$ and $B$ lies in $P-ia/2$. The three primed sets lie in $R(P)$ or $S(R(P))$, each a translate of $P$ in a direction of strictly positive real part.

* **Near the vertex 1**, only $B'$ is possible. The two translates $P\pm ia/2$ miss 1, and both $\beta$ and $\gamma$ are negative there. In particular $1\in\overline{B'}$, so $m\in\overline B$.
* **Near any fixed point $-r+iy$ with $0<y<a$ and $y\ne a/2$**, only $C$ is possible. The primed sets miss the bottom side and $\alpha<0$ excludes $A$. When $y>a/2$ the point is outside $P-ia/2$. When $y<a/2$ it has $\psi<0$. Both exclude $B$.

All exclusions are strict at the indicated points and persist in a neighborhood. In the second case a small neighborhood on the inside is contained in $C$. Indeed it is in the closure of $C$ by density, hence in the closed set $T$, and therefore in its interior with signs $+-$.

## Two separating arcs

Choose points $u,v$ on the bottom edge close to $m$, one on each side of it. Connectedness of $C$ gives a simple polygonal arc from $u$ to $v$ with open part in $C$. To construct it, enter the two small neighborhoods just described, connect the interior endpoints by a polygonal path in the connected open set, and remove loops.

The arc together with $[u,v]$ bounds a Jordan domain $J$ in $H$. We have $\alpha<0$ throughout $J$ because the inequality holds on its entire boundary and is affine. Near $m$, points on the inside of the pentagon lie in $J$. The set $B$ approaches $m$ and cannot cross the arc, so connectedness gives

$$
B\subset J,\qquad \alpha<0\ \text{on }B.
$$

The image under $F$ is another such domain $J'=F(J)$. Its straight side lies on the edge from 1 to $z$, with $q$ between the endpoints. Its other boundary arc has open part in $C'$. Convexity of the half-pentagon puts $J'$ inside $H$. On $J'$ we have $\beta>0$, since $F^{-1}(J')=J\subset H$.

The connected set $B'$ approaches 1, where $\beta<0$. It cannot cross the image arc, so it misses $J'$. Now consider the open set $F(B)$ near $q$. It lies in $J'$, approaches $q$ and misses $C'=F(C)$. At $q$, the strict inequalities $\alpha(q)>0$ and $\gamma(q)<0$ exclude $B,C,A'$ nearby. This leaves $A$ as the only possible set on a nonempty open part of $J'$. Density gives a point of $A$ there. By connectedness and the image arc,

$$
A\subset J',\qquad \beta>0\ \text{on }A.
$$

## The crossing

Take any point $x$ of the open real interval $(1/2,1)$. There $\alpha>0$ and $\beta,\gamma<0$. These signs exclude $B,C,A,C',A'$ in a neighborhood. Thus every such $x$ is a limit of $B'$ from inside $H$. Applying $G^{-1}$ gives the whole open segment

$$
(-r/2,m)\ \subset\ \overline B.
$$

This is precisely the zero set of $\psi$ inside $H$. Its equation is $y=-a(x+r/2)/r$, with $-r<x<-r/2$. But $\psi(u)$ and $\psi(v)$ have opposite signs. The original arc must cross this segment at some interior point $p$ of the arc. That would put $p$ in both $C$ and $\overline B$, impossible since $C$ is open and disjoint from $B$.

Hence three components cannot suffice. This does not establish that four suffice. The smallest example in this repository by interior count has 27 per color.

## Check the coordinates

From the checkout root, run the following with Python 3.10 or newer.

```sh
python3 -B exact/fold.py
python3 -B exact/separation.py
```

The first program checks the three required sign combinations. The second checks the affine identities, signs, supporting lines and chord images exactly. It measures imaginary coordinates in units of $\sin 72^\circ$ so every calculation lies in $\mathbb Q(\sqrt5)$. The separation argument above is a written proof.

A Gemini 4 Neon research assistant suggested the separating-arc argument. OpenAI Codex reduced the last step to the open interval on the axis, wrote the proof and checked the coordinates. If you use this proof, please cite OpenAI Codex and Cinna Davis, <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Components.md>. Cinna's profiles are <https://github.com/1337isnot1337> and <https://x.com/1337isnot1337> if author context helps.
