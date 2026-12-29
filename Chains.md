# A finite list even for irrational turns

**OpenAI Codex and Cinna Davis**

> **Update.** The subsequent proof at <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Opposite.md> rules out this configuration for every rotation. We keep the earlier argument below because it gives a finite list directly from endpoint chains.

For the four-copy pentagon problem, only one configuration could involve an irrational fraction of a turn. Two copies would be related by a half-turn and the other two by a pentagon mirror. Here we prove that **a budget of $M$ straight cuts leaves only finitely many possible rotations even in this configuration**. If a turn has infinite order, its unit complex number $r$ has algebraic degree at most $4\lfloor M/4\rfloor$ and its field contains the fifth roots of unity.

For example, to beat 168 cuts, such a rotation has degree at most 164, divisible by four. No rotation with rational sine and cosine and infinite order can work. The argument does not decide whether any of the candidates give tilings.

## The four placements

Let $z=\exp(2\pi i/5)$, $p_j=z^j$ and $P$ their convex hull. As in <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Mixed.md>, the copies are

$$
T,\qquad \bar T,\qquad a+r(T-Q),\qquad a-r(T-Q),
$$

where $a$ is real, $Q$ is complex and $|r|=1$. We allow $T$ to be a finite union of nondegenerate closed polygons with any number of components. The four parts cover $P$ with disjoint interiors. Write $M$ for the number of maximal straight interior seams, counting through crossings and stopping at gaps.

There are finitely many $r$ for which $r^{10}$ has order at most $2M+4$. In the rest of the argument assume

$$
r^{10k}\ne1\qquad(1\le k\le 2M+4).
$$

This includes every rotation of infinite order. We will also show that $Q$ has only finitely many possible values in this range, each in $\mathbb Q(r)$.

## Pairing two translated copies of the pentagon

Write $S(x)=\bar x$, $H(x)=-x$, $R(x)=rx$ and $D_v(x)=x+v$. Use these symbols also for their actions on indicator functions, taking an indicator to that of the transformed set. All indicator identities hold away from the finitely many edges. Write

$$
T'=T-Q,\qquad C=(1+H)R T',\qquad w=2(Q-\bar Q)=4i\operatorname{Im}Q.
$$

Here $C$ denotes the union of the last two parts shifted by $-a$. It is invariant under $H$ by construction. It is invariant under $S$ too, since the other two parts together are symmetric about the real axis and $a$ lies on it.

After translation by $-Q$ the tiling gives

$$
D_{-Q}P=(1+D_{-w/2}S)T'+D_{a-Q} C.
$$

Apply $1+H$ to both sides. Use $(1+H)T'=R^{-1} C$, $S R^{-1} C=R C$ and $H D_v=D_{-v}H$. The result is

$$
(1+H)D_{-Q}P
=(D_{a-Q}+D_{Q-a})C + R^{-1}C+D_{-w/2}RC
+(D_w-1)D_{-w/2}SHT'.
$$

Indeed the last term corrects the shift of $SHT'$ from $-w/2$ to $+w/2$. It is the difference of two copies a vector $w$ apart. The next step uses the specific displacement of this difference.

## Following one side through successive directions

For a polygonal set and an unoriented line direction, record the signed endpoint counts as point masses. At a point, travel counterclockwise around a small circle and add entries minus exits across the two rays of the given direction. This adds across tilings, changes sign under reflection, and vanishes in the middle of an unbroken straight side. See Section 1 of <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Reflections.md>.

Choose a side from $p_i$ to $p_{i+1}$ for $i=0,1,2$. Write $d$ for its direction and $d_k=r^k d$. In direction $d_k$ write $E_k,A_k,Z_k$ for the signed point lists of $(1+H)D_{-Q}P$, $C$ and $D_{-w/2}SHT'$, respectively. Put

$$
L=D_{a-Q}+D_{Q-a},\qquad U=D_{-w/2} R,\qquad V=R^{-1}.
$$

The indicator equation becomes

$$
E_k=L A_k+U A_{k-1}+V A_{k+1}+(D_w-1)Z_k .
$$

The shifts of the indices are important. A rotation by $r$ brings direction $d_{k-1}$ into $d_k$, and its inverse brings $d_{k+1}$ there.

For $0<|k|\le M+2$, $d_k$ is no pentagon side direction, so $E_k=0$. Indeed the ratios of side directions, with either choice of sign, are tenth roots of unity.

## Sharing the cuts among three families

There are five side directions. Reflection pairs the first two with the last two and fixes the third, which is vertical. Take each side direction and rotate it by $r^k$ for $0<|k|\le M+2$. All the resulting directions are distinct. Equality at different indices $k,l$ would give $r^{10(k-l)}=1$. Equality at the same index forces the original sides to agree.

Consider the boundary network of the **three** sets $T,ST,C+a$ inside the pentagon. This network is contained in the original cuts and is symmetric under $S$. Call a direction occupied if the network contains an interval of that direction. In each nonvertical family count the occupied indices for the chosen side, including both signs of $k$. In the vertical family count only positive occupied indices, since $S$ pairs index $k$ with $-k$. Denote the counts by $t_0,t_1,t_2$. Each counted index costs two different directions, including its mirror. Hence

$$
2(t_0+t_1+t_2)\le M.
$$

At any unoccupied index in the range, $A_k=Z_k=0$. Indeed $A_k$ comes from the boundary of $C$, and $Z_k$ from that of $T$ reflected and translated up to a half-turn. The same observation will apply to lists of lengths on lines.

First, $w\ne0$. If $w=0$, consider the family for the first side. Among the first $M+2$ positive indices some two consecutive indices are unoccupied. Otherwise each disjoint pair would cost a counted index, more than $\lfloor M/2\rfloor$ in total. The same holds on the negative side. At $k\ne0$ the recurrence is homogeneous, so either pair of consecutive zeros propagates toward zero by solving for the next list. This gives $A_{-1}=A_0=A_1=0$ and then $E_0=0$. But

$$
E_0=[1-Q]+[Q-1]-[z-Q]-[Q-z]
$$

with brackets denoting point masses. Vanishing would require $Q=(1+z)/2$, whereas $w=0$ makes $Q$ real.

**One unoccupied index now suffices.** At such an index $k$,

$$
U A_{k-1}=-V A_{k+1}.
$$

Every $A_j$ is invariant under $H$ since $C$ is centrally symmetric and a half-turn preserves unoriented directions and the signs of the counts. Thus the left side is symmetric about $-w/2$, the right side about zero. Their common finite support would be invariant under translation by $w\ne0$. It must be empty. This proves $A_{k-1}=A_{k+1}=0$.

## Bounding the lengths of the resulting sums

In family $i$ let $j>0$ be the first positive unoccupied index. We have $j\le t_i+1$ and $A_{j-1}=A_j=0$. Descending from $k=j-1$ to 1 gives $A_1$ and $A_0$ by

$$
A_{k-1}=-U^{-1}\big(L A_k+V A_{k+1}+(D_w-1)Z_k\big).
$$

When $j=1$ they already vanish. From the negative side, the first unoccupied index has absolute value at most $t_i+1$ as well. Use the equation solved for $A_{k+1}$ to obtain $A_{-1}$. Substituting into the equation for $E_0$ leaves a sum of translated and rotated point differences.

Each elementary difference has displacement $\pm w r^k$ for some $|k|\le t_i$. A contribution from $Z_k$ starts with displacement $w$ at index $k$. Each move to a new index multiplies that displacement by $r$ to the change of index. On arrival at zero the factor is therefore $r^{-k}$, with a possible change of sign.

A coarse bound on the number of these differences, counting multiplicities, is

$$
B=(M+5)^2\,4^{M+2}.
$$

Every nonzero endpoint count of $T$ is at an intersection of two of the at most $M+5$ supporting lines of the drawing including the sides. Otherwise there is at most one line locally, and entries and exits cancel. The absolute count in a direction is at most two, so each $Z_k$ has total absolute weight less than $(M+5)^2$. Each substitution makes at most three copies of earlier lists and adds one difference list. There are at most $M$ substitution levels. The final equation uses four copies of resulting lists and one further difference list. These counts fit the displayed bound.

For the chosen side the list is

$$
E_0=[p_i-Q]+[Q-p_i]-[p_{i+1}-Q]-[Q-p_{i+1}].
$$

Make an edge for each elementary difference, joining its two positions. Every connected component has total coefficient zero. Thus $p_{i+1}-Q$ is joined to either $p_i-Q$ or $Q-p_i$. A coincidence counts as an empty path, and repeated positions keep their multiplicities. Summing along a simple path gives

$$
p_{i+1}-Q=\epsilon_i(p_i-Q)+w f_i(r),
$$

where $\epsilon_i=\pm1$ and $f_i$ is an integer Laurent polynomial with exponents in $[-t_i,t_i]$ and sum of absolute coefficients at most $B$.

## The polynomial for the turn

Subtract the conjugate of each equation. Since $\bar w=-w$ and $Q-\bar Q=w/2$, this gives

$$
(p_{i+1}-\bar p_{i+1})-\epsilon_i(p_i-\bar p_i)=w H_i(r),
\qquad H_i(X)=f_i(X)+f_i(X^{-1})+(1-\epsilon_i)/2 .
$$

Put $\tau=z+z^{-1}=(\sqrt5-1)/2$. In units of $z-z^{-1}$ the three left sides are

$$
1,\qquad \tau-\epsilon_1,\qquad -\tau(1+\epsilon_2).
$$

Take the two smallest $t_i$. Both are at most $N=\lfloor M/4\rfloor$, since two larger ones would already exceed the cut budget.

* If a selected left side vanishes, it is the third one with $\epsilon_2=-1$. Then $X^N H_2(X)$ is a nonzero integer polynomial vanishing at $r$, since the constant coefficient of $H_2$ is odd.
* Otherwise the ratio $\lambda$ of the two selected left sides is irrational and belongs to $\mathbb Q(\sqrt5)$. For the last two, for example, the ratio is $-(1-\epsilon_1/\tau)/2$. Now $X^N(H_i(X)-\lambda H_j(X))$ vanishes at $r$ and is nonzero because the two Laurent polynomials are integral and $H_j(r)\ne0$.

The degree in either case is at most $2N$ over $\mathbb Q(\sqrt5)$. Multiplying by the polynomial with $\sqrt5$ replaced by $-\sqrt5$ gives a nonzero rational polynomial of degree at most $4N$. The coefficient and exponent bounds leave only finitely many such polynomials.

There is also a field restriction. Apply the path equations for the first two sides in succession. Of the three numbers $p_0-Q,p_1-Q,p_2-Q$, two have the same sign in front of $1-Q$ modulo $w\mathbb Z[r,r^{-1}]$. Subtract them to obtain $z^j-z^k=w f(r)$ with $0\le j<k\le2$. Divide by the conjugate, using $\bar r=1/r$ and $\bar w=-w$, to get

$$
z^{j+k}=f(r)/f(r^{-1}).
$$

The exponent is one of $1,2,3$, so $z\in\mathbb Q(r)$ and then $w\in\mathbb Q(r)$. The fifth cyclotomic polynomial has degree four and is irreducible by Eisenstein after shifting by one. Thus four divides the degree of $r$.

## Where can the turn start?

The first side equation already gives $w=(z-z^{-1})/H_0(r)$, so its possible values form a finite list. To locate the real part of $Q$, use the vertical side and record signed lengths on parallel lines.

For each direction $d_k$ use the unit normal $n_k=-r^k$. At height $h$ record the total edge length on the line $\operatorname{Re}(\bar n_k x)=h$ with outward normal $n_k$, minus the length with opposite normal. This adds across tilings. The same recurrence holds, with translations projected onto the current normal and with $R$ carrying $n_k$ to $n_{k+1}$. The endpoint proof already gave zeros of $A$ at the two required consecutive indices on either side. A zero endpoint list means no boundary intervals in that direction, since the jumps along each parallel line vanish and the intervals are bounded. Thus the corresponding length lists vanish there too.

Now $E_0$ consists of the side length at height $h=\operatorname{Re}Q-\operatorname{Re}z^2$ and its negative at $-h$. The same expansion joins these heights by at most $B$ steps. The steps can have real weights, but there are at most $M+5$ contributing lines per initial length list and every component still has total weight zero. Projection of the displacements onto $n_0=-1$ therefore gives

$$
2(\operatorname{Re}Q-\operatorname{Re}z^2)=\operatorname{Re}(w g(r))
$$

for an integer Laurent polynomial $g$ with the same bounds as $f_2$, allowing either sign. This includes $h=0$ via the empty path. Since $\mathbb Q(r)$ is closed under conjugation and $Q-\bar Q=w/2$, this proves the assertion about $Q$. The real target $a$ remains a separate parameter.

## Checks and attribution

Run `python3 -B exact/test_chains.py` from the repository root. It checks the translated operator equation on 540 configurations of point masses, the occupancy and expansion bounds, both endpoint signs and the chord identity.

Gemini 4 Neon research assistants independently derived the recurrence, the algebraicity and fifth-root obstructions, and the projected length argument for $Q$. OpenAI Codex bounded the displacement sums, used the central symmetry at missing directions and the two least occupied families to obtain the degree bound, and wrote the checks. If you use this argument, please credit OpenAI Codex and Cinna Davis and cite <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Chains.md>.
