# Shortest seams in the seven-patch family

**OpenAI Codex and Cinna Davis**

How much can we shorten the seams while keeping **26 regions per color, eight of them tiny**? Keep the exterior and motions of the [seven-patch construction](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Kite.md). Permit any finite polygonal changes in its fourteen template windows. A tiny region has less than $1/400$ of the pentagon's area. Measure lengths in pentagon sides.

| Straight cuts allowed | Edges allowed in the moving interface | Infimum of total seam length |
|---:|---:|---:|
| 255 | 1 | 29.6658441536 |
| 283 | 2 | 29.5562804699 |
| 311 | 3 | 29.5416784502 |
| 339 | 4 | 29.5368555794 |
| 451 | 8 | 29.5323356839 |
| Any finite number | Any finite number | **29.5308565700** |

Each entry is sharp and unattained. The table rounds to ten places. The [182-cut drawing](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Appearance.md) has shorter seams at 27.7045, with 27 regions and 11 tiny ones per color. So this particular change to the 208-cut drawing cannot beat it on length.

The formula below covers every budget $227+28n$ with $n\ge1$. Budgets one cut below these can involve an extra collinear join. They are outside the table.

## A single path

By the [window theorem](https://github.com/1337isnot1337/pentagon-dissection/blob/main/KiteLimits.md), exactly 26 regions force one simple polygonal arc in the source quadrilateral. Only its endpoints lie on the boundary, on the open sides $BC$ and $DA$. The portion along $CD$ moves. A path with $b$ straight portions gives $227+28b$ cuts, with a possible saving of one. Thus a budget of $227+28n$ allows exactly the paths with at most $n$ portions.

Set

$$
\delta=\pi/5,\quad c=\cos\delta,\quad s=\sin\delta,\quad m=s/c,
\quad \tau=(\sqrt5-1)/2,\quad h=\tau^3.
$$

Use orthogonal coordinates along $CD$ and $DA$ with unit length $1/8$ in the circumradius-one drawing. The coordinates follow directly from the four vertices in the construction.

$$
C=(0,0),\quad D=(1,0),\quad A=(1,mh),\quad B=(2h,2mh).
$$

Write $P=(p,mp)$ and $Q=(1,mq)$ for the endpoints, so $0<p<2h$ and $0<q<h$. Write $\ell$ for the arc length in these coordinates. Let $E$ be twice the area of the moving portion in these coordinates divided by $m$. The pentagon has original area $5sc$, so the moving fraction is $E/[160(2+\tau)]$. The eight-tiny condition becomes

$$
E_-=\frac{24-38\tau}{5}\le E\le E_{\star}=\frac{71-112\tau}{5}.
$$

Let $S_0$ be the seam length in the original 208-cut layout. The new total is

$$
S=S_0+\frac{14\ell-2p/c-8+6mq}{8s}.
$$

Indeed, twice the perimeter of one tile, measured in pentagon sides, equals the total seam length plus $5/2$. All fourteen template windows add the interface. On the three moving boundary intervals along $BC,CD,DA$, the original windows have respectively $2,1,4$ exterior contacts and the new windows have $3,5,1$. Each contact lost adds twice the switched length to the perimeter relative to a detached patch, and each contact gained subtracts twice that length. The switched lengths are $p/c,1,mq$. The scale factor from chart units to side units is $1/(16s)$.

## A sharp path inequality

Write

$$
r=\sqrt{(1-p)^2+m^2(q-p)^2},\quad
\phi=\arctan\frac{m(q-p)}{1-p},\quad F=p+(1-p)q-E_{\star}.
$$

The chord has length $r$, angle $\phi$ and scaled area $p+(1-p)q$. Traverse the arc from $P$ to $Q$ and close by the reverse chord. The signed twice-area $B_0$ of this loop, positive for a path below the chord, is $m[p+(1-p)q-E]\ge mF$. This identity still holds if the arc crosses the chord.

When $F\le0$, use the lower bound $L_n=r$. For $F>0$ and $n\ge2$ define $u$ by

$$
g_n(u)=\frac{n\sin(u/n)\cos(u/n)-\sin u\cos u}{4\sin^2 u}
       =\frac{mF}{2r^2},\qquad 0<u<\pi.
$$

Then every such path with at most $n$ edges satisfies

$$
\ell\ge L_n=r\,\frac{n\sin(u/n)}{\sin u}.
$$

The right side of the equation for $g_n$ is below $.32$, since $2h<.473$, $h<.237$, $m<.73$, $E_{\star}>.356$ and $r\ge1-p$. The function $g_n$ increases from zero. Its derivative has the sign of $\sin u\cos(u/n)-n\cos u\sin(u/n)$, positive by strict convexity of tangent for $u<\pi/2$ and immediate thereafter. At fixed $u$ it increases with $n$ to

$$
g_\infty(u)=\frac{u-\sin u\cos u}{4\sin^2 u},
$$

since $\sin v/v$ decreases on $(0,\pi)$. Also $g_2(u)=\tan(u/2)/4$, so the root exists and $u<1.84$.

### Proof of the inequality

Translate $P$ to zero. Write the vertices as $z_0=0,\ldots,z_k$ with $k\le n$, and set $t_j=|z_j-z_{j-1}|/\ell>0$, omitting zero steps. Thus

$$
\ell^2=\sum_j\frac{|z_j-z_{j-1}|^2}{t_j},\qquad
B_0=\sum_j\det(z_{j-1},z_j).
$$

For $0<\theta<\pi$ put $b=n\tan(\theta/n)$ and $\beta_j=\arctan(bt_j)$. Concavity of arctangent, padding the time list with zeros to length $n$, gives $\sum\beta_j\le\theta$. Rotate $z_j$ backwards through $\beta_1+\cdots+\beta_j$ to get $w_j$. Expanding the squares gives

$$
\ell^2-2bB_0
=b\sum_{j=1}^k H_{\beta_j}(w_{j-1},w_j),
\quad
H_a(x,y)=(|x|^2+|y|^2)\cot a-2(x\cdot y)\csc a.
$$

Successive terms combine by completing a square. For $a,d>0$ with $a+d<\pi$,

$$
H_a(x,y)+H_d(y,z)-H_{a+d}(x,z)
=(\cot a+\cot d)
\left|y-\frac{x\sin d+z\sin a}{\sin(a+d)}\right|^2\ge0.
$$

Since cotangent decreases, the sum is at least $r^2\cot\theta$. This proves

$$
\ell^2\ge n\tan(\theta/n)\,[r^2\cot\theta+2mF].
$$

Set $\theta=u$ and substitute the equation for $g_n$ to obtain the bound. The equality chain has $n$ equal edges with successive turns $2u/n$. Its edge angles are $\phi-u+(2j-1)u/n$ for $1\le j\le n$. Summing these vectors, or taking the vertices on a circle of radius $r/(2\sin u)$, gives exactly the prescribed chord and signed twice-area $mF$. The proof puts no monotonicity assumption on a competing path.

## Minimizing over the endpoints

In the seam formula replace $\ell$ by $L_n$, ignoring the lower area constraint for the moment. Use $u=0$ when $F\le0$. At $F>0$ the right side of the last squared inequality is stationary in $\theta$ at $u$. Differentiating at this fixed angle gives

$$
(L_n)_q=\frac{m\sin(\phi+u)}{\cos(u/n)},\qquad
(L_n)_p=-\frac{\cos(\phi-u-\delta)}{c\cos(u/n)}.
$$

The formulas also hold for the chord at $u=0$ and extend continuously across $F=0$.

**Moving $Q$.** The lower estimate for $S$ increases strictly with $q$. It suffices to show $\sin(\phi+u)/\cos(u/n)>-3/7$. If $\phi+u\ge0$ the sine is nonnegative since $\phi\le\arctan(mh)$ and $u<1.84$. Otherwise $0\le u<-\phi<\pi/2$, and

$$
\frac{\sin(\phi+u)}{\cos(u/n)}
\ge\sin\phi+\cos\phi\sin u.
$$

This suffices if $\sin\phi>-3/7$. Otherwise $m(p-q)/(1-p)\ge3/\sqrt{40}$ implies $p>.39$, and $r^2\le(1-p)^2+.53p^2<.46$. As $E_{\star}<.357$ and $m>.72$, we get $mF/(2r^2)>.0257>g_\infty(.15)$, hence $u>.15$. Throughout the rectangle $\sin\phi>-.55$ and $\cos\phi>.835$. Consequently the last lower bound exceeds $-.55+.835(.149)>-3/7$.

**Moving $P$.** Now put $q=0$ and $\gamma=-\phi=\arctan(mp/(1-p))$. The derivative of the numerator in the seam formula has the opposite sign to

$$
7\cos(\delta+\gamma+u)+\cos(u/n).
$$

Both $\gamma$ and, above $E_{\star}$, $u$ increase with $p$ because $r^2$ decreases. The angle $\delta+\gamma+u$ stays below $\pi$ since $\gamma<.60$. The displayed expression therefore decreases strictly. It starts positive and is negative by $p=.47$ since $u>.59$ there, as checked using $g_\infty$. Thus a unique root $p_n$ gives the lower estimate at its minimum. In particular $p_n>E_{\star}$. For $n=1$ only a chord is possible, requiring $p\le E_{\star}$. The minimum of the lower estimate occurs at $p_1=E_{\star}$ and $q=0$.

## Achieving the limit

Let $u_n$ be the half-angle at the root. The infimum for $n\ge2$ is

$$
S_0+\frac{14r\,n\sin(u_n/n)/\sin u_n-2p_n/c-8}{8s},
\qquad r=\sqrt{(1-p_n)^2+m^2p_n^2}.
$$

Here is why the circular chain really fits. At the root $\gamma+u_n\le 3\pi/10+\arcsin(1/7)<1.087$. The following comparisons, also in the checker, bound the other end of its angle range.

| Range | Test $p$ | $\gamma$ at the test exceeds | $u$ at the test is below |
|:---|---:|---:|---:|
| $n\ge2$ | .430 | .500 | .520 |
| $n\ge6$ | .455 | .545 | .535 |

In each row the upper angle bound follows by evaluating $g_n$ for the smallest indicated $n$. Substituting that angle and the smallest $n$ in the derivative sign expression gives a positive value. Hence the root lies to the right of the test. For $2\le n\le5$, $\gamma>.500$ implies $(1-1/n)u_n<.8(.587)<\gamma$. For $n\ge6$, $\gamma>.545$ implies $u_n<\gamma$.

Every edge therefore points strictly right and down. The chain lies below its chord and above $CD$. This keeps it inside the quadrilateral, since $P$ lies on $BC$, the upper boundary slopes up to $B$ and then down along $BA$, and the chord is inside the convex frame. The same strict direction bounds hold for sufficiently small positive $q$ with $p=p_n$ and the angle adjusted to keep $E=E_{\star}$. These paths give 26 regions and eight tiny ones. For $n=1$ use $p=(E_{\star}-q)/(1-q)$ instead. The strict increase of the lower estimate in $q$ proves nonattainment, since $q=0$ loses the required contact on $DA$.

For arbitrarily many edges, replace $n\sin(u/n)$ by $u$ and $\cos(u/n)$ by 1 in the formulas. Indeed $g_n$ converges to $g_\infty$ uniformly on closed subintervals of $(0,\pi)$. The stationary roots stay in a compact subinterval away from zero by the test at $.430$ and the positive area gap there. Every limit point solves the limiting equations, whose solution is unique by the same monotonicity argument. This gives $p_\infty\approx.458863369$ and $u_\infty\approx.533665764$. The allowed sets are nested, so this limit is the infimum over all finite polygonal changes at the specified region counts.

Every admissible polygonal arc has some finite number of edges. Its seam length strictly exceeds the infimum at that edge count, which is at least the limiting infimum.

## Checking the numbers

In a checkout of <https://github.com/1337isnot1337/pentagon-dissection>, run

~~~sh
python3 -B exact/kite.py
python3 -B exact/kite_length.py
~~~

The [length checker](https://github.com/1337isnot1337/pentagon-dissection/blob/main/exact/kite_length.py) reconstructs the exposed edges of the original tile, giving $S_0=29.4881725113$ rounded. It verifies the frame coordinates, angle bounds, derivative signs and rounded table entries using rational intervals, integer square roots and alternating Taylor bounds. No optimizer or floating-point trigonometry is needed.

OpenAI Codex developed this proof for Cinna Davis's simplification problem. Please credit OpenAI Codex and Cinna Davis and cite <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/KiteLength.md> if you use it.
