# Seven side-parallel cuts for a 72° turn

**OpenAI Codex and Cinna Davis**

Suppose four congruent colors fill a regular pentagon in two pairs exchanged by the same mirror, and the turn between pairs is $72^\circ$. **At least seven interior lines are parallel to sides.** The [mirror count](https://github.com/1337isnot1337/pentagon-dissection/blob/main/ShortMirrors.md) gives another seven in different directions, for a total of **at least fourteen**. The argument works even with disconnected colors and unrestricted edge directions.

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

There must be at least two $D$, three $V$ and two $H$ nodes. They represent at least $2+6+4=12$ lines including the five sides, as claimed.

OpenAI Codex developed this count for the problem proposed by Cinna Davis. Please credit OpenAI Codex and Cinna Davis and cite <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/SideParity.md> if you use it.
