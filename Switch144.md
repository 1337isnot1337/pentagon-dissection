# At least 26 cuts for every 144° center

**OpenAI Codex and Cinna Davis**

Suppose four congruent polygonal parts of a regular pentagon form two pairs across a common mirror. A 144° turn carries one member of the first pair to a member of the second. They need at least **26 straight interior segments**, whatever the center. The key is to check the colors around two crossings on the mirror. No assignment works at both crossings under a budget of 25.

Use the coordinates and line labels from the [support count](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Support144.md) and the [nine-cut argument](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Nine.md). Suppose there are at most 25 cuts. A straight cut can continue through a crossing. The five sides of the pentagon are free. In the scaled picture, the pentagon has vertices $az^j$, where $a>\varphi$ and $a\in 2\mathbb Z[\varphi]$. We may exclude $a=2$ by the [fixed-motion bound](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Facing.md).

Write $z=e^{2\pi i/5}$, $h=\varphi/2$, $s=\sin36^\circ$, $\tau=\varphi-1$, $C=(1+z^2)/2$ and $\delta=\sqrt5/2$. We use $R(p)=z^2(p-is)$ and $S(p)=\bar p$. As before,

$$
q=\frac{\operatorname{Re}(z^{-j}(p-C))+ha+\operatorname{Re}C}{\delta},
\qquad W=\varphi a.
$$

Along the mirror, $q$ runs from $0$ to $W$. We ignore the finitely many endpoints when comparing unions of seam intervals. The banks are the two colors meeting along an open span. Rotation keeps $q$ fixed, and reflection adds $0,\pm1/2,\pm\tau/2$ at $j=0,\pm1,\pm2$.

A [test of the cells between candidate lines](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Shore.md) raises the lower bound to 28.

## Which lines can occur?

There are at least 13 side cuts and an odd number of axial cuts, at least nine. No third family fits. A direction in a third family would require at least four more lines, giving at least $9+13+4=26$ cuts. Indeed a direction and its reflection are in the same orbit modulo $180^\circ$ under the turn only if twice the angle is a multiple of $36^\circ$. These are precisely the axial and side directions. Otherwise a template boundary and its turn occupy two directions in one orbit, with two more by reflection.

For nine axial cuts there are at most 16 side cuts, and for eleven at most 14. The connected side component containing the exterior costs at least 11. No other side component can cost as little as five. Indeed every $H,V$ needs two neighbors and every $D$ one. With two $H,V$ vertices and at most one $D$, both would have to touch that $D$ and each other, impossible since only $H$ touches $D$ and two $H$ vertices are never adjacent. With a single $H,V$ vertex the only option is $D_{b-1},H_b,D_b$. On $(2,b)$ the only colors are $RT$ from $D_b$ and $ST$ from $D_{b-1}$ by reflection. Each $D$ here has only one neighbor. Its two available banks are mirror images, and both are required on every occupied span, so the whole seam on $D_b$ transports to the whole seam on $D_{b-1}$ by $q_{\rm side}\mapsto 2+\varphi-q_{\rm side}$. Both are symmetric about zero. A nonempty bounded union of intervals cannot have two distinct centers of symmetry.

The axial lines use the same pairs as in the nine-cut argument, with just one possible addition. Here are the details allowing up to eleven cuts. Write

$$
H(k)=\{(2,k),(-2,\varphi^2-k)\},\quad
V(k)=\{(1,k),(-1,1-k)\},\quad
D(k)=\{(0,k),(0,-k)\}.
$$

These parentheses denote axial pairs, distinct from side nodes with subscripts. The endpoint argument requires $D(0),H(0),H(\varphi^2),V(-\varphi)$. Each off-mirror line must have at least two available color links. Enumerate the pairs connected to these by the cyclic steps

$$
D(k),\ H(k),\ V(1-k),\ V(k),\ H(\varphi^2-k),\ D(k)
$$

at a common label $k$. The two steps linking $V(k)$ and $V(1-k)$ at their two labels are distinct. With at most five off-mirror pairs, the only connected lists are the four required nodes plus $V(\varphi^2)$, possibly also $D(\varphi^2)$. The [axial checker](https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/axial.py) starts at the four required nodes, grows the list one adjacent node at a time and tests the degrees, counting repeated links. This generates every connected list because any connected extension admits such an order.

We only need the component containing the mirror. An extra isolated pair cannot occur in the eleven-cut case. Its two lines would have to be $V(1/2)$, the only single off-mirror pair with adjacent angular directions at a common label. Both banks there must be related by a turn and reflection. This would transport the entire seam to itself with a nonzero shift of $1/2$ in $q$.

## Allowing the extra horizontal pair

Let $A\subset[0,W]$ be the mirror positions with banks $T,ST$ and put $B=([0,W]\setminus A)-\tau$. Thus the remaining mirror positions have banks $RT,SRT$. The first and last portions of the mirror are respectively in $A$ and its complement.

Use four lines, named below, with a common variable $t$ that equals their $q$ coordinate minus the listed shift. Let $E$ be the footprint on $(0,\varphi^2)$ in coordinate $t=q-\tau/2$, or the empty set when the extra horizontal pair is absent. Its only banks are $T,RT$. Let $K$ denote the positions of $T$ on $Q$ below, equivalently those of $RT$ on $P$. Write $F=K\triangle E$, where $\triangle$ is symmetric difference.

| Name | $(j,k)$ | Shift | $T$ | $ST$ | $RT$ | $SRT$ |
| --- | --- | --- | --- | --- | --- | --- |
| $J$ | $(2,0)$ | $0$ | — | $E$ | $A$ | $A\triangle E$ |
| $H$ | $(-2,0)$ | $\tau$ | $B$ | $B\triangle E$ | — | $E$ |
| $P$ | $(1,\varphi^2)$ | $\tau/2$ | $A\triangle E$ | $A\triangle F$ | $K$ | — |
| $Q$ | $(-1,\varphi^2)$ | $\tau/2$ | $K$ | — | $B\triangle E$ | $B\triangle F$ |

Each entry means a bank of that color is present on the indicated set. On $J$ the $RT$ bank comes from the mirror and the $ST$ bank corresponds to $RT$ on the extra horizontal line. Every seam has exactly two banks, so the remaining $SRT$ bank is their symmetric difference. Similarly on $H$. Reflect the $SRT$ bank on $J$ and turn back to get the $T$ bank on $P$. Reflect the $ST$ bank on $H$ and turn forward to get the $RT$ bank on $Q$. This gives the last two rows by the same two-bank rule. Finally the $ST$ bank on $P$ corresponds under $SRS$ to the $SRT$ bank on $Q$, with shift one. Therefore

$$
F\triangle(F+1)= B\triangle(A+1). \tag{1}
$$

The seams on $J,H$ are $A\cup E,B\cup E$. Both are single intervals. If $E$ is present, all eleven lines have one interval each. Otherwise $A$ and its complement have the same number of intervals since their endpoints alternate. A split of one of $J,H$ would thus cost four more cuts by reflection. In this latter case $P,Q$ have at most two intervals each.

All mirror switches lie in $[\tau,W-1]$. Indeed $E$ is contained in both $J$ and the horizontal line at $k=\varphi^2$ in the table coordinates. The geometric bounds on these give $0\le t\le W-1$. For $P$ we have $t\le W-1$, and for $Q$ we have $t\ge0$. Hence $A\subseteq[0,W-1]$, $B\subseteq[0,W-\tau]$ by the table. To check these bounds write $x+iy=z^{-j}p$ on a line. The table coordinate gives

$$
\begin{array}{c|cc}
 &x&y\\ \hline
 J&-ha+\delta t&-s\\
 (0,\varphi^2)&-ha+\delta t+s^2&(1+h)s\\
 P&-ha+\delta t+\delta/2&\varphi^2s/2\\
 Q&-ha+\delta t&\varphi s
\end{array}
$$

Use $x\ge-ha$ and $x+y\tan36^\circ\le a$.

## Bounding the possible mirror histories

No constant mirror interval has length greater than $9+\tau$. Remove a length $\tau$ from its right end. In the part left over the bits of $A,B$ are opposite. On any subinterval where the bit of $E$ is fixed, the $T$ bank of $P$ and the $RT$ bank of $Q$ are therefore opposite as well. One of these two supports has seam exactly $K$ there, by the two-bank rule. Equation (1) makes the bit of $F$, and hence that of $K$, alternate between any two positions at distance one in the subinterval. If $E$ is present it cuts the remaining interval into at most three such subintervals. Each has length at most three, since four consecutive samples a unit apart would witness two separate seam intervals. If $E$ is absent, six such samples would witness three intervals, so the remaining length is at most five. These tests ignore the finite exceptional points by varying the initial sample slightly.

Write $W=N+J_0\tau$ with $N,J_0$ even integers. Take all endpoint multisets modulo one with multiplicities reduced modulo two. Denote the result for $A$ by $D_A$. Equation (1) gives

$$
D_A\triangle(D_A+\tau)=\{0\}\triangle\{W\bmod1\}.
$$

The unique finite solution consists of $i\tau\bmod1$ for $\min(0,J_0)\le i<\max(0,J_0)$. It works by cancellation. Two solutions would differ by a finite set invariant under an irrational rotation. The switches therefore have these residues with zero toggled, because $A$ starts at zero and ends before $W$.

A switch needs another line through the point. The eight oblique axial lines meet the mirror only at $-h$ or $1$, corresponding to $u=(W-\varphi)/\sqrt5$ and $u+\varphi$. A side vertex of label $b$ meets it at one of

$$
q_D=-b/(2\varphi),\qquad q_V=\tau-W-b,\qquad q_H=W+b/\varphi^2.
$$

These follow by direct substitution into the side labels.

For eleven axial cuts, the 28 possible side lists at cost at most 14 have at most nine interior nodes, with $q_D\le2$, $q_V\le 5-W$, $q_H\ge W-2$. Therefore $|J_0|\le12$ by counting the switches and the initial endpoint. Also $W<24$. Otherwise the interval from $(W+2)/\sqrt5$ to $W-2$ has no switch in its interior and length greater than $9+\tau$. This leaves $-8\le N\le32$ since $\varphi^2<W<24$.

The checker enumerates these scales and all subsets of the possible switch points consistent with the residue and length conditions. There are **18 distinct mirror histories**, counting a scale and its ordered switch positions once each. For nine axial cuts use instead the previous result $W=4$ or $W=4+2\tau$ with a single switch at $W/2$. Only the first of these has its switch on one of the side lists of cost at most 16. In all surviving cases the checker verifies that no side line passes through either $-h$ or $1$.

## Checking the two crossings

Equation (1) determines $F$ uniquely among bounded finite unions of intervals. On each residue class modulo one, list the endpoints of the right side in order and pair consecutive entries. A pair $x<y$ contributes endpoints $x,x+1,\ldots,y-1$ to $F$. The checker substitutes the result back into (1).

We now need only the four bits of $E$ just below and just above $u$ and $v=u+1$. They have at most one run of ones and are all zero for nine cuts. Wherever a sample lies in a gap of $A$ or $B$ between its first and last endpoints, $E$ must fill the gap by contiguity of $J,H$.

Use the bank table at the two crossings. Subscripts $+,-$ indicate sampling to the right or left in the corresponding table coordinate. A bar means reflect the two colors, and $M_A,M_B$ mean the horizontal bank pairs at $u$ and $v+\tau$ respectively. Along the upper semicircle, in order of increasing angle from $0^\circ$ to $180^\circ$, the six entries are

| Point | $0^\circ$ | $36^\circ$ | $72^\circ$ | $108^\circ$ | $144^\circ$ | $180^\circ$ |
| --- | --- | --- | --- | --- | --- | --- |
| $-h$ | $M_{A,+}$ | $H_-$ | $P_+$ | $\overline{P_-}$ | $\overline{H_+}$ | $M_{A,-}$ |
| $1$ | $M_{B,+}$ | $\overline{J_-}$ | $\overline{Q_+}$ | $Q_-$ | $J_+$ | $M_{B,-}$ |

The table uses $t=u$ for $J,P$ and $t=v$ for $H,Q$. Indeed $R(-h)=1$ and $R^{-1}(1)=-h$, and substitution gives these same two coordinates on $P,Q$. For example the ray at $36^\circ$ at $-h$ goes opposite to $z^{-2}$, giving $H_-$.

Try either upper color from the first entry. At an empty intermediate entry continue with the same color. At a bank pair the current color must belong to that pair and must switch to its other member. At the end the color must belong to the last pair. There are no other angular changes since no side line passes through the crossing.

For example, the nine-cut case has $W=4$, one switch at 2 and $E=\varnothing$. At the left crossing the ray at $72^\circ$ has banks $T,RT$ while the ray at $108^\circ$ has banks $ST,SRT$. The wedge between these two rays would need one color in both lists. They are disjoint.

Across all the histories, no choice of the four bits permits both semicircles. This contradiction proves the 26-cut bound.

## Check the result

The [switch checker](https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/switch144.py) enumerates the side lists, mirror histories and the two semicircles with exact arithmetic. It works in units of $1/10$ with coefficients in $\mathbb Z[\tau]$. The [independent tests](https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/test_switch144.py) also verify the line and ray formulas, the axial enumeration and the two crossing coordinates. Run both with the Python standard library in a checkout of <https://github.com/1337isnot1337/pentagon-dissection>.

```sh
python3 -B exact/switch144.py
python3 -B exact/test_switch144.py
```

There are 1, 5, 10, 12, 19 and 53 candidate side graphs at costs 11 through 16, respectively. One history remains in the nine-cut case and 18 in the eleven-cut case before the two crossing tests.

OpenAI Codex derived the crossing argument and checked the finite cases for the simplification problem proposed by Cinna Davis. If you use this work, please credit OpenAI Codex and Cinna Davis and cite <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Switch144.md>.
