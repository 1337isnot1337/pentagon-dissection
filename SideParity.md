# Ten side-parallel cuts for a 72° turn

**OpenAI Codex and Cinna Davis**

Suppose four congruent colors fill a regular pentagon in two pairs exchanged by the same mirror, and the turn between pairs is $72^\circ$. **At least ten interior lines are parallel to sides.** The [mirror count](https://github.com/1337isnot1337/pentagon-dissection/blob/main/ShortMirrors.md) gives another seven in different directions, for a total of **at least seventeen**. The argument works even with disconnected colors and unrestricted edge directions.

## Three kinds of lines

Write $z=e^{2\pi i/5}$ and $P=\operatorname{conv}\{1,z,\ldots,z^4\}$. Put $h=\cos36^\circ$, $c_j=\cos(72^\circ j)$, $s_j=\sin(72^\circ j)$. By the [center restriction](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Seventy.md) we can label the sets $T,ST,RT,SRT$ with $S$ conjugation and $R$ the turn by $z$ about $C=x+iy$ with $x,y>0$. Indeed in that notation the real numerator is at least $h-2(\varphi-1)^2>0$.

Collect the lines supporting the five sides or a positive length of seam parallel to a side. In column $j$ choose the unit normal $n_j=-z^j$ and write $d$ for the offset from the origin. Put

$$
 b=\frac{d+c_jx}{y},\qquad t=\frac{b+s_j}{2}.
$$

A line has $d\le h$. A turn advances the column by one and preserves $t$, since $2yt$ is the offset from $C$. Reflection negates the column and preserves $b$. Identify reflected lines and name each node by its representative in column $0,1,2$, respectively $D_t,V_t,H_t$. A $D$ node represents one physical line and the other nodes two each.

Join two nodes if a turn takes a represented line to another. The complete list of possible edges is

$$
\begin{array}{ll}
D_t\ \text{to}& V_t,\ V_{t+s_1},\\
V_t\ \text{to}& H_t,\ H_{t+s_2-s_1},\\
H_t\ \text{to}& H_{t+s_2}.
\end{array}
$$

For example the representative with coordinate $t$ in column 1 has a reflection with coordinate $t-s_1$ in column $-1$. The turn from $-1$ to 0 therefore gives the second type of $D,V$ edge. The turn from 2 to $-2$ gives the last row.

## An odd cycle is compulsory

If this graph were bipartite, assign opposite signs at opposite ends of each edge. At each physical line measure signed length using the chosen normal. Multiply by the sign of the node and sum. Every template boundary interval in these directions contributes twice with each sign, since reflection preserves the node and the turn changes its sign. Other directions stay outside this family. Thus the sum is zero. Interior contributions cancel along seams, leaving five whole sides, each with one sign. Five equal signed lengths cannot sum to zero.

Remove all $D$ nodes. What remains is bipartite. In each coset modulo $\mathbb Zs_1+\mathbb Zs_2$ choose an origin $t_0$. At $t=t_0+i s_1+j s_2$ give $H_t$ sign $(-1)^{i+j}$ and $V_t$ the opposite sign. This is unambiguous since $s_1/s_2=\varphi$ is irrational. Removing the $H,H$ edges instead also gives a bipartite graph, with all $V$ nodes on one side. Thus an odd cycle uses a $D$ node and two different $H$ nodes.

Write $A=(h+x)/(2y)$ for the exterior $D$ coordinate. The line $V_{A+s_1}$ would have offset $h+(1-c_1)x+s_1y>h$. Therefore the outside node $D_A$ has at most one neighbor. It has at least one since some placement covers an interval of that side and its partner carries the corresponding interval. Consequently $V_A$ is present and the odd cycle needs an **interior** $D$.

## Why two V nodes cannot suffice

An interior $D$ on the cycle needs both neighbors. If there were just two $V$ nodes they would have to be $V_A,V_{A-s_1}$, and the $D$ on the cycle could only be $D_{A-s_1}$. The larger $V$ coordinate must be the outside one, so

$$
 h=h+(1-c_1)x-s_1y,\qquad (1-c_1)x=s_1 y.
$$

The rest of the simple odd cycle goes from $V_A$ to $V_{A-s_1}$ through $H$ nodes alone. Its first $H$ coordinate is either $A$ or $A+s_2-s_1$. The last is either $A-s_1$ or $A+s_2-2s_1$. Every step between them changes the coordinate by $\pm s_2$. Irrationality of $s_1/s_2$ forces the first coordinate to be $A+s_2-s_1$. But its physical offset would be

$$
 h+(1-c_2)x+(s_2-2s_1)y=h+2s_2y>h,
$$

using $1-c_2=2(1+c_1)(1-c_1)$ and $s_2=2c_1s_1$. This is impossible.

There must be at least two $D$, three $V$ and two $H$ nodes. They represent at least $2+6+4=12$ lines including the five sides.

## The lengths at each node

We can push the count up to ten by keeping track of how much boundary each line carries. Translate all the coordinates $t$ by subtracting $A$, so the outside nodes are $D_0,V_v,H_g$. Write

$$
 B=s_1,\qquad W=s_2,\qquad U=B-W,\qquad \varphi=(1+\sqrt5)/2.
$$

The edges are now $D_t$ to $V_t,V_{t+B}$, $V_t$ to $H_t,H_{t-U}$, and $H_t$ to $H_{t+W}$. Each exterior node has the largest coordinate of its type. Substituting $d=h$ gives

$$
 v=\frac{B-(1-c_1)x/y}{2},\qquad g=\varphi^2 v-B.
$$

By the [center restriction](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Seventy.md), $C=(h-\chi+iW)/m$ with $\chi=0$ or $\varphi-1\le\chi\le2(\varphi-1)^2$. Since $B=\varphi W$, $1-c_1=2W^2$ and $h=\varphi/2$, this gives $v=W\chi$. Thus

$$
 v=0\quad\text{or}\quad U\le v<B/2<W.
$$

In particular $g<v$ and $g-(v-U)=\varphi(v-U)$.

Give each edge the signed length of the corresponding boundary of $T$, divided by the side length. Count positive for outward normal $n_j$ and negative for $-n_j$. An edge without such a boundary has weight zero. The five types of edges correspond to the transitions $0\to1,-1\to0,1\to2,-2\to-1,2\to-2$ respectively, each with a unique source column.

At each node, sum the incident weights. The sum is

* $1/2$ at $D_0$,
* $1$ at $V_v,H_g$,
* zero elsewhere.

Indeed $T,RT$ supply the two ends of each edge, and reflection supplies their mates. For $V,H$ one counts the contributions on a single representative line. For $D$ that line is fixed by reflection and receives the contribution twice. The interior banks cancel and each outside side has positive sign.

All weights at an exterior node are nonnegative. An edge joining two exterior nodes has weight strictly less than one. Otherwise the turn would carry an entire pentagon side to the next side, forcing the translation part $(1-z)C$ to vanish.

Let $d,n,k$ count the $D,V,H$ nodes. Assume at most nine side-parallel interior lines, so

$$
 d+2n+2k\le14,\qquad d\ge2,\quad n\ge3,\quad k\ge2.
$$

Only two possibilities remain for $k$.

### Two H nodes

The odd cycle must use $H_{g-W}H_g$. Its other path between them passes through $V,D$ nodes. The difference between its first and last $V$ coordinates is both an integer multiple of $B$ and $W+\delta U$ with $\delta\in\{-1,0,1\}$. Irrationality forces $\delta=1$, giving difference $B$. The $D,V$ chains run in steps of $B$, so the simple path contains

$$
 V_{g-W},\quad D_{g-W},\quad V_{g+U}.
$$

In particular $g+U\le v$. This leaves $v=0$ or $v=U$.

* **If $v=0$**, then $g=-B$. The exterior $V_0$ has no $H$ neighbor and receives only $1/2$ from $D_0$. The remaining $1/2$ forces $D_{-B}$ and, by its zero balance, $V_{-B}$. These two $V$ nodes are distinct from $V_{-B-W},V_{-W}$ on the cycle. We get $d\ge3,n\ge4$, exceeding the budget.
* **If $v=U$**, then $g=0$. Sum the balances of all $V$ nodes at integer multiples of $B$. Their total is zero. The contribution from $D$ nodes is $1/2$ because both neighbors of each such $D$ lie in the same coordinate class. Of the possible neighbors of $H_{-W},H_0$, only $V_0$ has coordinate in this class. Thus $V_0H_0$ must have weight $-1/2$, impossible on an exterior line.

### Three H nodes

Here $d=2,n=3$. The only interior $D$ has to be on the odd cycle, together with both its $V$ neighbors.

* **If $v=0$**, the edge $D_{-B}V_0$ is forced as above. But $V_0$ has no $H$ neighbor and its only other neighbor is the leaf $D_0$, so it cannot be on a cycle.
* **If $v>U$**, then $0<v-U<g<v<W$. The $V$ coordinates are $0,v$ and a negative number, since two of them must differ by $B$. Thus $H_g$ has no $V$ neighbor and has only $H_{g-W}$ available. The cycle needs an edge between the other two $H$ nodes, forcing the third one to be $H_{g-2W}$. Neither of those negative coordinates can be $v$ or $v-U$. Hence $V_v$ has no $H$ neighbor either. Its only possible neighbor is the interior $D_{v-B}$, another contradiction to the cycle.
* **If $v=U$**, then $g=0$. The only possible neighbors of $V_U$ are $H_0,D_{-W}$. The exterior-to-exterior edge cannot carry a whole side. Thus $D_{-W}$ contributes some $f>0$ to $V_U$ and $-f$ to $V_{-W}$.

In this last case, sign the graph without $D$ nodes as in the odd-cycle argument, choosing $V_0,V_U$ positive and $H_0,V_{-W}$ negative. This works since $U=B-W$. Sum the signed balances of the $V,H$ nodes. The exterior demands cancel. Every edge between those nodes cancels too. The contributions from $D_0,D_{-W}$ give

$$
 0=\tfrac12+2f,
$$

which is impossible. Thus at least fifteen side-family lines are needed, including the five exterior sides. This proves the ten-line bound.

OpenAI Codex developed this count for the problem proposed by Cinna Davis. Please credit OpenAI Codex and Cinna Davis and cite <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/SideParity.md> if you use it.
