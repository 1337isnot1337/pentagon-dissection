# A cut budget leaves only finitely many orientations

**OpenAI Codex and Cinna Davis**

Fix a regular pentagon with vertices the fifth roots of unity. A tile may be any finite union of nondegenerate closed polygons. Four isometric copies cover the pentagon with disjoint interiors. Count the maximal straight segments of the interior seams, joining through crossings and stopping at gaps.

**Theorem.** With at most $M$ segments there are only finitely many possible lists of relative linear parts of the four placements. This holds even if the cuts can have arbitrary slopes and the tile has arbitrarily many components.

Here are explicit bounds. Use one copy as the reference and write the linear parts as $L_i w=u_i w$ for direct copies and $L_i w=u_i\bar w$ for indirect ones. The $u_i$ are unit complex numbers called phases. The reference placement is the identity.

* With **two direct and two indirect copies**, or **three direct and one indirect with no antipodal direct pair**, there is a single positive integer $q\le10(M+3)^2$ such that every $u_i^q=1$.
* With **three direct copies including an antipodal pair**, use the other direct copy as reference. After a symmetry of the pentagon the four linear parts are $w,\bar w,rw,-rw$. Either $r^{10}$ has order at most $2M+4$, or $r$ lies on the finite list in <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Chains.md>. In the latter case its algebraic degree is at most $4\lfloor M/4\rfloor$ and divisible by four.

Changing the reference to an indirect copy exchanges the two orientation counts. It preserves finiteness since it just composes all linear maps on the right with the inverse of the chosen one. Four direct copies are impossible by <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Reflections.md>. The reduction for the antipodal pair, meaning two direct phases differing by a factor $-1$, is proved in <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Mixed.md>.

To beat 168 cuts the first bound is **289,000**. In the second case an infinite-order phase would have degree at most **164**. These are necessary conditions. The theorem leaves translations and the shape of the tile to be determined.

## 1. Group the edge normals

Write $T$ for the reference tile, with placements $g_i(w)=L_iw+b_i$, $0\le i\le3$. Write $\sigma_i=1$ or $-1$ according as the placement is direct or indirect. In particular $g_0$ is the identity and $\sigma_0=1$.

Identify unit normals that differ by a tenth root of unity, writing $[w]$ for the class with coordinate $w^{10}$. All pentagon edge normals belong to $[1]$. Make a graph on the classes of the edge normals occurring in the drawing. For each normal $w$ of a boundary segment of $T$, join $[w]$ to $[L_i w]$ for each $i=1,2,3$. We keep the label $i$ and direction of the edge, allowing loops.

Use just the component containing $[1]$, with connectivity ignoring edge directions. It has $m\le M+1$ vertices, since any other class in it needs at least one interior cut. The four images of any one normal are either all in this component or all outside.

Give the vertices real numbers $t_v$ and the placements real numbers $\theta_i$, subject to

$$
t_{[1]}=0,\qquad \theta_0=0,\qquad
t_{[L_i w]}=\sigma_i t_{[w]}+\theta_i
$$

for all edges in the component. We will show that only the zero assignment is possible. The coefficients are integers, so if a nonzero solution exists there is a nonzero integer solution. Take such a solution for now.

## 2. Carry the integers through the endpoint equations

Use the frames and the endpoint matrix of Sections 2 and 3 of <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Reflections.md>. Retain just the columns $h$ with $[h(1)]$ in our component, their output rows $L_i h$, and all rows in $D_5$ and $-D_5$.

To see why the restriction works, a column $h$ takes some pentagon side direction to a boundary direction of $T$. Hence $[h(1)]$ is the class of the corresponding tile normal, since every pentagon normal is a tenth root of unity. Each output has class $[L_i h(1)]$ in the same component. Thus no discarded column contributes in the retained rows. All five right sides survive and each column still has sum four at the evaluation sending every translation to 1. The divisibility argument of Section 3 applies unchanged. The evaluated matrix has a nonzero integer kernel vector.

Now label a direct frame $h(w)=v w$ by $(v,t_{[v]})$, and an indirect frame $h(w)=v^{-1}\bar w$ by $(v,-t_{[v^{-1}]})$, keeping the two kinds separate. Left multiplication by $L_i$ multiplies the label by $(u_i,\theta_i)$ for a direct **output** and by its inverse for an indirect output. This follows from the edge equations, with label multiplication defined by $(v,t)(v',t')=(vv',t+t')$.

Consequently the kernel relation of Section 5 there still holds on finitely supported lists over the unit circle times $\mathbb Z$. In detail, let $A$ and $B$ be the formal sums of the labels $(u_i,\theta_i)$ over the direct and the indirect placements respectively. With star denoting inversion of labels, the two lists of column coefficients are killed by

$$
\begin{pmatrix}A&B\\B^*&A^*\end{pmatrix}.
$$

No two distinct frames of the same kind have the same label. Thus $AA^*-BB^*$ kills a nonzero finite list. For a formal label $v$, multiplication by $1-v$ can do this only if $v$ has finite order, and $1+v$ requires finite even order. Follow any nonzero coefficient around its orbit to see the repetition or alternation. In either case the integer coordinate of $v$ must be zero.

* For direct labels $1,x,y$ and one indirect label, the determinant factors as $(1+x)(1+y^{-1})(1+y/x)$. Some direct pair therefore has equal integer coordinates and relative phase of finite even order.
* For direct labels $1,r$ and indirect labels $s,t$, put $q=s/t$. The factors are $(r-q)(1-(rq)^{-1})$. After swapping the indirect labels if necessary the integer coordinate of $r$ equals that of $q$.

From now on letters for rotations denote their complex phases, with the integer coordinates written separately.

## 3. Keep track of the boundary lengths

For a unit normal $w$ and line $w\cdot x=c$, let $j_T(w,c)$ be the boundary length facing $w$ minus that facing $-w$ on this line. Use the measurements

$$
D_T(w)=\sum_c j_T(w,c),\qquad J_T(w)=\sum_c c\,j_T(w,c).
$$

For integer $k$ form the Laurent polynomials

$$
G_{T,k}=\sum_w w^kD_T(w)X^{t_{[w]}},\qquad
F_{T,k}=\sum_w w^kJ_T(w)X^{t_{[w]}}.
$$

Sum over both signs of every normal in the selected component, once per distinct unit vector. The same definitions apply to the pentagon $P$ and the placed tiles. The measurements add because the two sides of every shared boundary cancel. For side length $\ell$ and apothem $h$, the pentagon gives $G_{P,k}=-10\ell$ on odd multiples of five and zero otherwise, and $F_{P,k}=10h\ell$ on even multiples of five and zero otherwise.

For the chosen $k$ put

$$
A=\sum_{\sigma_i=1} u_i^k X^{\theta_i},\qquad
B=\sum_{\sigma_i=-1} u_i^k X^{\theta_i}.
$$

Star now conjugates coefficients and replaces $X$ by $X^{-1}$. For $Y=G_{T,k}$ and $c=G_{P,k}$, the edge equations yield

$$
A Y+B Y^*=c,\qquad (AA^*-BB^*)Y=c(A^*-B).
$$

The second identity follows by eliminating $Y^*$ with the starred equation. These formulas also hold for $Y=F_{T,k}$ and $c=F_{P,k}$ if $G_{T,k-1}=G_{T,k+1}=0$. Indeed a translation by $b$ adds $(w\bar b+w^{-1}b)D(w)/2$ to $J(w)$, so the two neighboring sums for each placed copy suffice. For $k=0$ only $G_{T,1}=0$ needs checking since the lengths and exponents are real.

## 4. Two direct and two indirect copies

Write the phases as $1,r$ and $s,t$, with $q=s/t$. Section 2 permits the assignments $\theta_r=a,\theta_t=d,\theta_s=a+d$.

Suppose $a\ne0$. If $r=q$, both coefficients for $G_{T,5}$ contain the factor $1+r^5X^a$, impossible since the right side is a nonzero constant. Otherwise the determinant for $G_{T,1}$ is

$$
(r-q)X^a+(\bar r-\bar q)X^{-a}\ne0 .
$$

Thus $G_{T,1}=0$ and $F=F_{T,0}$ satisfies $10h\ell=(1+X^a)(F+X^dF^*)$, impossible at $X^a=-1$.

This leaves $a=0$. Suppose $d\ne0$. If $q=r$ or $q=r^{-1}$, exchange the indirect copies if needed so $q=r$. At $k=5$ the coefficients are $A=1+r^5$ and $B=t^5 X^d A$. If $A=0$ both vanish, impossible. Otherwise the determinant is zero, requiring $\bar A=B$, impossible with the two different exponents. In all other cases the determinant for $G_{T,1}$ is $2\operatorname{Re}(r-q)\ne0$, so $10h\ell=2F+2X^dF^*$. Applying star and multiplying by $X^d$ leaves the right side fixed and changes the left side.

## 5. Three direct copies with no antipodal pair

Choose one of the equal-integer pair from Section 2 as reference. This preserves the graph components, since each group of four images still forms a star, now with a different center. For a new direct reference $j$, subtract $\sigma_i\theta_j$ from each $\theta_i$ and retain the vertex values. This change is reversible.

Write the direct phases as $1,r,x$, the indirect phase as $s$, and their integers as $0,0,a,b$, respectively. Here $r$ has finite even order and $r\ne-1$. If $a\ne0$, the determinant for $G_{T,1}$ is nonzero by its $X^a$ term, $x(1+\bar r)X^a$. Hence $G_{T,1}=0$. The equation for $F=F_{T,0}$ gives

$$
2X^{-a}(1+X^a)^2 F=10h\ell(2+X^{-a}-X^b).
$$

At any $X_0$ with $X_0^a=-1$ the right side must have a double zero. Its value gives $X_0^b=1$ and its logarithmic derivative operator $X\,d/dX$ gives $a=b$, a contradiction.

Thus $a=0$. If some relative phase of two direct copies has order twice an odd number $p$, take $k=5p$. Two of their $k$th powers cancel. Hence $A=1+r^k+x^k$ has modulus one, as does the coefficient of $B=s^k X^b$. The determinant vanishes and $G_{P,k}\ne0$, so $\bar A=s^k X^b$, forcing $b=0$.

Otherwise no odd power of a relative direct phase is $-1$. For odd $j$, $|1+r^j+x^j|\ne1$, since four unit numbers summing to zero pair into opposites. Let $e$ be the even order of $r$, now divisible by four, and take $k=5e/2$. The determinants at $k\pm1$ are nonzero and their pentagon length sums vanish, hence $G_{T,k-1}=G_{T,k+1}=0$. At $k$ itself, $r^k=-1$ and $F_{P,k}=10h\ell$. Using $F_{T,k}$ now forces $\bar A=s^kX^b$ as before.

In both orientation counts all $\theta_i$ vanish. Connectivity and $t_{[1]}=0$ force all $t_v=0$, a contradiction. The system in Section 1 has full column rank.

## 6. An explicit common denominator

Fix an indirect placement $j$ with phase $s$. Change variables to

$$
y_v=t_v-\theta_j/2,\qquad
b_i'=\begin{cases}\theta_i&\sigma_i=1,\\ \theta_i-\theta_j&\sigma_i=-1.\end{cases}
$$

Here $b_0'=b_j'=0$, and $y_{[1]}$ recovers $\theta_j$. The equations are now $y_{\rm dest}-\sigma_i y_{\rm src}-b_i'=0$, with $m$ vertex columns and two label columns. Take $m-1$ rows of a spanning tree. They are independent by removing leaves. Extend them by three rows to an invertible square matrix and let $D$ be its absolute determinant.

Expand along the last two columns. Their supports are disjoint, so there are at most $(m+2)^2/4$ nonzero terms before evaluating the remaining minors. Each such minor is a signed incidence matrix on $m$ vertices with $m$ edges. Removal of the two rows can leave at most three components. A nonsingular minor requires equally many edges and vertices in each component. Each is thus a tree with one extra edge. Removing leaves leaves a cycle with at most two determinant terms of magnitude one, also allowing parallel edges or a loop with coefficient $0$ or $2$. Consequently

$$
D\le 2^3(m+2)^2/4=2(m+2)^2.
$$

The first $m$ columns sum to zero modulo two, so $D$ is even. Every cofactor of a label column is even by the same argument.

Finally use the actual unit complex numbers

$$
Y_{[w]}=w^{10}/s^5,\qquad
B_i=\begin{cases}u_i^{10}&\sigma_i=1,\\ (u_i/s)^{10}&\sigma_i=-1.\end{cases}
$$

They satisfy $Y_{\rm dest}Y_{\rm src}^{-\sigma_i}B_i^{-1}=1$ on each edge. Taking products of these equations with the integer exponents in the adjugate gives $Y_v^D=1$. For either label variable we may divide the corresponding adjugate row by two, giving $B_i^{D/2}=1$. Since $Y_{[1]}=s^{-5}$, we have $s^{5D}=1$ and therefore $u_i^{5D}=1$ for every placement. This proves the claimed bound $5D\le10(M+3)^2$.

## Checks and attribution

Run `python3 -B exact/test_orientations.py` in the repository root. It checks 4,320 frame products and 1,620 signed graphs, including both label cofactors for all 651 nonsingular matrices. The bounds above hold for all sizes.

Gemini 4 Neon research assistants contributed the Laurent polynomial obstruction in the earlier angle proof, independent arguments for a quadratic determinant bound and checks of the case distinctions. OpenAI Codex restricted the endpoint matrix to the component containing the pentagon normals, proved the rank statement with integer labels and used signed incidence minors to bound the common exponent. If you use this result, please credit OpenAI Codex and Cinna Davis and cite <https://itsdavis.com/> and <https://github.com/1337isnot1337/pentagon-dissection/blob/main/Orientations.md>.
