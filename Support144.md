# At least 22 cuts for every 144° center

**OpenAI Codex and Cinna Davis**

Suppose the four parts form two mirror pairs and a turn of 144° carries one pair member to a member of the other pair. Whatever the center, we need **at least 22 cuts**. Nine run parallel to symmetry axes and thirteen run parallel to sides. The sides of the pentagon are free. A straight cut through a junction still counts once, but a gap breaks it in two.

Examining where the colors change along the mirror [raises the bound to 24](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Nine.md).

Let $z=e^{2\pi i/5}$, $\varphi=(1+\sqrt5)/2$, $\tau=\varphi-1$, $s=\sin36^\circ$, $h=\varphi/2$ and $u=is$. In the scaled coordinates of the [center theorem](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Centers.md) the pentagon has vertices $az^j$ and the four copies are $T,ST,RT,SRT$ with

$$
S(p)=\bar p,\qquad R(p)=z^2(p-u),\qquad C=(1+z^2)/2.
$$

We use $a>\varphi$, since the center theorem gives $a\ge\varphi$ and $a\in2\mathbb Z[\varphi]$.

We prove a slightly stronger statement for cuts parallel to symmetry axes. They must occupy at least nine distinct lines. We allow additional cuts in any direction.

Count a supporting line when some tile has a positive length of boundary on it. At a typical interior seam two distinct colors meet. We call the two sides of the seam its banks. Each chooses one of four links from its supporting line $L$. Find the boundary of the paired tile by moving the point on $L$ as follows.

| Color | Corresponding support, allowing reflection |
| --- | --- |
| $T$ | $RL$ |
| $RT$ | $R^{-1}L$ |
| $ST$ | $RSL$ |
| $SRT$ | $R^{-1}SL$ |

The last two rows use that reflection permutes the tiles. At least two of the four slots must be available at an interior support. We work off the finitely many vertices, so interval assertions about tiles and jumps ignore endpoints.

## Lines parallel to the mirror or its rotations

For a support in direction $z^j$ through $p$ put

$$
k=\frac{1+2\operatorname{Im}(z^{-j}(p-C))/s}{3-\varphi}.
$$

Rotation preserves $k$ and adds 2 to $j$. Reflection negates $j$ and sends $k$ to $-k$, $1-k$ or $\varphi^2-k$ according as $j=0,\pm1,\pm2$.

The whole mirror is a seam, since reflection exchanges distinct colors. On the mirror $j=k=0$. Near its left endpoint $-ha$ the inverse turn is impossible. Indeed the projection of $R^{-1}(-ha)$ onto $z^{-2}$ is $-ha-s^2$. Near the right endpoint $a$ the forward turn fails because $a-u$ lies outside the pentagon. On the mirror the two reflected alternatives have the same membership tests. Hence intervals near the two ends force both $R$ and $R^{-1}$ of the mirror to be occupied. Including reflections gives the four supports with $j=\pm2$ and $k=0,\varphi^2$.

Each of the two reflected pairs just found has only one available slot per line leading to the mirror. We need at least one more link for each pair. The number of supports in this family is odd since only the mirror is fixed by $S$. Could one more reflected pair suffice?

* More lines with $j=\pm2$ cannot link to the existing $\pm2$ directions.
* A pair in $j=0$ must have labels $\pm\varphi^2$ to link to the four forced supports. Take a typical point $p$ on the mirror near $a$. Its banks are $RT,SRT$. At $R^{-1}p$ on $(-2,0)$ one bank is $T$. Neither $RT$ nor $ST$ is available there because those require a direction $j=\pm1$. Thus the other bank must be $SRT$, requiring $R^{-1}SR^{-1}p$ in the pentagon. But $R^{-1}SR^{-1}a=a+u-z^{-2}u=a-s^2+i(1+h)s$ violates the adjacent side inequality $x+y\tan36^\circ\le a$ by $(\sqrt5-1)s^2$. The same strict exclusion holds near $a$.
* A pair in $j=\pm1$ has labels $k$ and $1-k$. At most one is in $\{0,\varphi^2\}$, and a single such line can link to only one of the two forced pairs.

Thus at least nine lines are needed.

## Side lines and their signed lengths

For a line through $p$ in direction $iz^j$ use two coordinates

$$
b=\frac{-ha-\operatorname{Re} C-\operatorname{Re}(z^{-j}(p-C))}{s^2},
\qquad q=1+2\operatorname{Re}\frac{z^{-j}(p-C)}{u}.
$$

Here $b$ labels the line and $q$ measures position along it in units of $s/2$. Rotation preserves both and adds 2 to $j$. Reflection negates $j$ and changes the coordinates as follows.

| $j$ | New label | New position |
| --- | --- | --- |
| $0$ | $b$ | $-q$ |
| $1,-1$ | $b-\varphi,b+\varphi$ | $3-\varphi-q$ |
| $2,-2$ | $b-1,b+1$ | $2+\varphi-q$ |

Write $L=2a$. Each exterior side has $q$-length $2L$. The side labels and center positions in order $j=0,1,2,-2,-1$ are

$$
(0,\tau,0,-1,-1),\qquad(0,1,2,\varphi,\tau^2).
$$

These follow by substituting $z^j(-ha\pm ias)$. A line meeting the pentagon cannot have a larger label than the corresponding side.

Combine a line and its mirror in one graph vertex. Use

$$
D_b=\{(0,b)\},\quad
H_b=\{(2,b),(-2,b-1)\},\quad
V_b=\{(1,b),(-1,b-\varphi)\}.
$$

The respective upper bounds on $b$ are $0,0,\tau$. Each possible turn link is an edge of one of the cycles

$$
D_b,\quad H_b,\quad V_{b+\varphi},\quad V_b,\quad H_{b+1},\quad D_b.
$$

The order is $j=0,2,-1,1,-2,0$ at the common label $b$. Keep all potential edges between occupied vertices. Interior vertices $H,V$ must have degree at least two by the four slots above. A vertex $D$ requires at least one neighbor because each link supplies two slots. The three outside vertices $D_0,H_0,V_\tau$ cost nothing. Each other $D$ costs one support, each other $H,V$ two.

Assign to an edge the signed boundary length of $T$ on the source line of that turn, in units of $L$ along the $q$ coordinate. Give a positive sign when the bank on the side of increasing projection onto $z^j$ belongs to $T$. The rotations and reflections carry the oriented normal to the chosen normal. Thus an edge gives the same signed length to both ends through $T,RT$ on the two lines and $ST,SRT$ on their mirrors. At $D$ double the total since the reflected line is the same line. At an interior vertex the signed sum is zero by cancellation of the two banks. At each exterior $H,V$ the sum is 2 and at $D_0$ the undoubled sum is 1. All edge values incident to an exterior vertex are nonnegative.

## The external inputs

The only neighbor of $D_0$ is $H_0$, so the corresponding edge has value 1. At $V_\tau$ the line with $j=1$ has neither angular neighbor. The entire side with $j=-1$ is therefore $T$ or $RT$. Write $X$ for the $q$ positions occupied by $T$ on this side and $Y$ for those occupied by $RT$ on the side with $j=-2$. Put $\alpha=|X|/L$ and $\beta=|Y|/L$. Near $az^2$ only $T$ can occur. Indeed moving down by $u$ along the left side stays inside the pentagon, moving up exits it, and $R^{-1}(az^2)=a+u$ and $SR^{-1}S(az^2)=az^4-u$ lie outside. Thus $X$ contains an interval at its left endpoint $\tau^2-L$.

The images of $X$ by $R$ and of $Y$ by $R^{-1}$ lie on the same interior support $(1,-1)$ of $V_{-1}$. Both have positive sign, so they cannot overlap on any open interval. In particular

$$
0<\alpha\le 2,\qquad 0\le\beta\le1,\qquad
(\alpha+\beta)L\le 2L+2\tau.
$$

The last inequality uses the union of the two side intervals. The three possible inputs to interior vertices are

| Vertex | Signed input |
| --- | ---: |
| $V_{-1}$ | $\alpha+\beta$ |
| $H_{-1}$ | $2-\alpha$ |
| $D_{-1}$ | $1-\beta$ |

An absent vertex must have zero input. In fact $H_{-1}$ is required. If absent, $\alpha=2$ and $D_{-1}$ has no interior neighbor. Whether or not $D_{-1}$ occurs, this gives $\beta=1$, contradicting

$$
\alpha+\beta\le 2+2\tau/L < 5/2.
$$

## Enumerating small graphs

Keep the connected component of the potential graph containing the three outside vertices. They are connected through the forced vertex $V_{-1}$. Other components cannot affect any link here. Delete the three outside vertices temporarily. In each bipartite component that remains the alternating sum of the inputs must vanish, by summing the signed equations with opposite signs in the two vertex classes.

Start with $D_0,H_0,V_\tau,V_{-1}$. Add one neighboring vertex at a time up to cost 12. This reaches every possible connected graph in the budget, since every finite connected extension admits such an ordering. The labels stay in $\mathbb Z[\varphi]$. The [integer checker](https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/support144.py) tests degrees, required vertices and alternating sums. It intersects the input equations with $0\le\alpha\le2$, $0\le\beta\le1$, $\alpha+\beta\le5/2$ by trying all pairs of lines, including the five bounding lines. If any feasible point has $\alpha>0$, a vertex with positive $\alpha$ exists by maximizing that coordinate.

Put $c=-1-\varphi$. The six remaining interior lists are

$$
\begin{aligned}
G&=\{D_{-1},D_c,H_c,H_{c+1},H_{-1},V_c,V_{-1}\},\\
J&=\{D_{c-1},H_{c-1},H_c,H_{-1},V_{-2},V_{-1}\},\\
&J\cup\{D_e\}\qquad(e=c-2,c,-2,-1).
\end{aligned}
$$

![Two possible interior graphs. G has a five-cycle and a single edge. J has a path and up to one extra leaf.](https://raw.githubusercontent.com/1337isnot1337/pentagon-dissection/main/figures/Support144.png)

The diagram omits the three exterior vertices. A teal vertex represents one line, a violet vertex two. In the right-hand diagram we can take the path alone or add one of the four dashed vertices.

The cost of $J$ is 11. Each other list costs 12. Suppose there are at most 12 side-parallel cuts. On every $H$ or $V$ support in the list the seam is a single interval, since splitting one would split its reflected mate as well. In every cost-12 case the same holds for every $D$ support.

## The list $G$

Let $U=T\cup RT$. Record a jump if its two banks on a support differ, including an outside bank when needed. At fixed $b,q$, the sum modulo two of the jump bits over the five angular directions is zero. The jumps of $T$ and $RT$ come in pairs related by $R$. On an interior support, reflection preserves the jump bit of $U$, since it exchanges $U$ and its complement in the pentagon.

At label $c$ in $G$, the directions $1,2,-2$ have no jump of $U$. Indeed their mirrors at labels $c-\varphi,c-1,c+1$ have no angular neighbor, so neither $T$ nor $RT$ can have boundary there. The jump sets at $j=0,-1$ must therefore agree. The first is symmetric under $q\mapsto-q$, so the second is too.

Reflecting back to $(1,-1)$ shows that its jump set is symmetric about $3-\varphi$. But this set is exactly $X\cup Y$. Here $RT$ arrives from $X$ and $T$ from $Y$. They both have positive sign, so neither can share a seam with the other. The set contains an interval starting at $\tau^2-L$ and is contained in $[\tau^2-L,\varphi+L]$. The reflected left endpoint would be $4-\varphi+L>\varphi+L$. This rules out $G$.

## The lists based on $J$

In $J$ the interior graph is a path in order

$$
V_{-1}, H_c, D_{c-1}, H_{c-1}, V_{-2}, H_{-1}.
$$

The first three extra vertices $D_{c-2},D_c,D_{-2}$ attach individually as leaves with zero input. In these cases and in $J$ itself, $\beta=1$ by absence of $D_{-1}$, and the alternating-sum equation is $\alpha+\beta=2-\alpha$. Adding $D_{-1}$ instead extends the path at $H_{-1}$ and gives $\alpha+\beta+1-\beta=2-\alpha$. Thus $\alpha=1/2$ throughout.

On $(1,-1)$ the seam is precisely $P=X\cup Y$. The only reflected color available is $SRT$, since $V_c$ is absent. As above, $T$ and $RT$ both have positive sign. In particular $P$ is one interval of length $(1/2+\beta)L$ starting at $\tau^2-L$. Write $I=[\tau^2-L,\tau^2+L]$.

**Cases $J$, $J\cup\{D_{c-2}\}$ and $J\cup\{D_c\}$.** On $(2,-1)$ the seam is exactly $I\setminus X$. The two available links go to $V_\tau$ and $V_{-2}$. Near $\varphi-L$ the exterior side $j=-2$ must be $RT$. There is no $D_{-1}$ for $T$. The mirrored side has no forward neighbor for $ST$, and $SRT$ would need $2+\varphi-q\le L$ on $D_0$. Thus $Y$ contains a beginning interval at $\varphi-L$. Since $I\setminus X$ is one interval, the initial piece of $X$ has length at most $2\tau$ by disjointness from $Y$. But $|X|=L/2>2\tau$, so $X$ also reaches the other end of $I$. Now $P$ spans at least $2L$ while its length is only $3L/2$.

**Cases $J\cup\{D_{-2}\}$ and $J\cup\{D_{-1}\}$.** Transport the negative $SRT$ bank on $P$ by reflection and inverse rotation to the negative $T$ bank on $(2,c)$. The other bank there must be positive $ST$, since $D_c$ and $V_{c-1}$ are absent. Reflection and rotation now give positive $RT$ on $D_{c-1}$. These steps are reversible, because at $(2,c)$ only $T,ST$ can occur and at $(1,-1)$ every seam uses $SRT$. The position first changes to $3-\varphi-q$, then to $2+\varphi-(3-\varphi-q)=q+\sqrt5$. Thus the entire $RT$ footprint on $D_{c-1}$ is

$$
B=P+\sqrt5.
$$

The $SRT$ footprint is $-B$. Both have positive sign so their interiors are disjoint. The interval $B$ starts at $\varphi^2-L<0$, so it ends at or before zero. In particular $P$ ends at or before $-\sqrt5$. This excludes $J\cup\{D_{-2}\}$ since there $|P|=3L/2$.

**The final case $J\cup\{D_{-1}\}$.** Write $Q$ for the $SRT$ footprint on $(2,-1)$. We record the second transport, with the arrows showing the maps of positions and the paired colors at each intermediate seam.

| Support | Position | Colors |
| --- | --- | --- |
| $(2,-1)$ | $q$ | $SRT$ paired with $T$ or $RT$ |
| $(1,-2)$ | $2+\varphi-q$ | $T$ paired with $SRT$ |
| $(2,c-1)$ | $q-\sqrt5$ | $T$ paired with $RT$ |
| $(0,c-1)$ | $q-\sqrt5$ | $T$ |

The first and second moves each reflect and then apply $R^{-1}$. The last applies $R^{-1}$ alone. The two intermediate supports have only the indicated colors available, so the correspondence works in both directions. In particular $Q$ is an interval, as it maps to the whole seam on $(1,-2)$. The $T,ST$ footprints on $D_{c-1}$ are respectively $F=Q-\sqrt5$ and $-F$.

Put $d=L-\varphi^2>0$, so $B\cup(-B)\subseteq[-d,d]$. Then $F\subseteq[-d,d]$ as well. Otherwise for an open interval of points outside $[-d,d]$ the only possible opposite bank to $T$ is $ST$. Both $q$ and $-q$ would belong to $F$ for some $|q|>d$. Since $F$ is an interval this would put both $T,ST$ throughout $B$, leaving no room for $RT$. Consequently

$$
Q\subseteq[\sqrt5-d,\sqrt5+d]\subseteq I,\qquad \sqrt5+d=L-\tau^2<L.
$$

We now use both vertical seams. Each is a single interval symmetric about zero, so each contains a neighborhood of zero. Near zero on $(2,-1)$ the positive $T$ bank is forced because this is in $I\setminus X$ because $X\subseteq P$ and $P$ ends at or before $-\sqrt5$. Its opposite bank is $SRT$ on $Q$ and $RT$ elsewhere. On $D_{-1}$ the $T$ bank is therefore present and negative exactly off $Q$ near zero, and likewise $ST$ off $-Q$. Its $RT,SRT$ banks can only be positive, coming from $H_0$. Exactly one of $q,-q$ must then be in $Q$ near zero. Thus zero is an endpoint of the interval $Q$. If $Q$ extended to the negative side, $F$ and $-F$ would both miss a neighborhood of zero on $D_{c-1}$, leaving only positive banks there. Hence $Q$ extends to the positive side and is contained in $I\setminus X$.

Every occurrence of $RT$ on $(2,-1)$ must now be negative. Indeed a positive $RT$ could only pair with negative $SRT$ since $T$ is always positive there, but throughout $Q$ we already have $T$ opposite $SRT$. Also $RT$ occurs near the upper end $L+\tau^2$ of $I$, beyond $Q$. Hence $D_{-1}$ has only negative $T,ST$ banks, and its seam reaches $L+\tau^2$. Its positive banks are $RT,SRT$, each of length $(1-\beta)L$ from the outside side of $H_0$ and its mirror. The seam length is therefore at most $2L$. A single symmetric interval reaching $L+\tau^2$ would have length at least $2(L+\tau^2)$, a contradiction.

This proves the thirteen-cut bound in the side directions.

## Check the enumeration

Run these commands from the root of <https://github.com/1337isnot1337/pentagon-dissection> with Python 3.10 or later. The first prints the six graphs. The [tests](https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/test_support144.py) also check the changes of coordinates, the corner exclusions, the graph links and the two transports with exact quadratic arithmetic.

```sh
python3 -B exact/support144.py
python3 -B exact/test_support144.py
```

OpenAI Codex developed the support graph and interval arguments for the simplification problem proposed by Cinna Davis. If you use this work, please credit OpenAI Codex and Cinna Davis and cite <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Support144.md>.
