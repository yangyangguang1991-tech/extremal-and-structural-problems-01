# Lee's constant for two matrices of order four at exponent 3/2

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A132

For two real or complex matrices of order four, the best quotient at exponent $3/2$ satisfies
$$
 1.036437086237640<C_{3/2}(4)<1.036437086237641 .
$$
We characterize it by a unique common root and give integer certificates to sixty decimal places. The general-exponent analysis also appears in the [companion note PC-ESP-01-A131](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A131/paper.md). We include the structural proof to make the computation independent.

For complex matrices of order $n$ and $1<p<2$ let
$$
 C_p(n)=\max_{(A,B)\ne(0,0)}\frac{\|A+B\|_p}{\||A|+|B|\|_p},
 \qquad |A|=(A^*A)^{1/2},\quad\|A\|_p^p=\operatorname{Tr}|A|^p .
$$
We treat the two-summand case of [Bourin and Zhang, Problem 5.9](https://arxiv.org/pdf/2610.30538#page=17). [Qiu](https://arxiv.org/pdf/2608.17565#page=12) discusses numerical examples. The [Evidence Press sharp-constants manuscript](https://evidencepress.org/releases/schatten-sum-of-moduli-constants/) gives the square and rank-one optima and the order-three lower bound $1.036425091174$ at exponent $3/2$. The [dimension manuscript](https://evidencepress.org/releases/schatten-strict-dimension-growth/) establishes strict size growth and invertibility. We include these latter inputs so the reduction can be checked directly.

## Projection and stationarity equations

Normalizing the denominator gives a compact feasible set by $|A|,|B|\le S=|A|+|B|$. Fix the left polar rotations. On the support of $S$ write $|A|=S^{1/2}P S^{1/2}$ and $|B|=S^{1/2}(I-P)S^{1/2}$. A positive contraction is a convex combination of projections by spectral decomposition, so convexity of the numerator allows a maximizing projection. With $P_1=P$, $P_2=I-P$, write $Z=\sum_i U_i S^{1/2}P_i$ for the two rotations $U_i$. The sum of the two matrices is $Z S^{1/2}$. Set $R=Z^* Z$. Then $P_i(R-S)P_i=0$ and the quotient power is
$$
 \Phi(S,R)=\frac{\operatorname{Tr}(S^{1/2}R S^{1/2})^{p/2}}{\operatorname{Tr} S^p}.
$$
Conversely take $A_i=R^{1/2}P_i S^{1/2}$. Squaring gives $|A_i|=S^{1/2}P_i S^{1/2}$, so this formula also realizes positive semidefinite pairs. The compression condition is equivalent to the spectrum of $D=R-S$ consisting of opposite pairs with possible zeros. Indeed conjugation by $2P-I$ negates $D$. In reverse take the spans of normalized sums and differences within opposite pairs, assigning the kernel arbitrarily.

For clarity, strict growth can be seen directly in this setting. Make the maximizing sum $T$ positive by a common left rotation. Then $\ker S\subseteq\ker T$. If the inclusion is strict choose a unit $u\in\ker T\cap\operatorname{ran}S$ with $A_i u\ne0$, and a unit $w$ not orthogonal to either $u$ or $A_i u$. Rotate only $A_i$ on the left by $\exp(\mathrm i t w w^*)$. Pinch the new sum to the line of $u$ and its complement. This is contractive by averaging with reflection conjugation. For the two angles $\pm t$ the scalar block contributes a positive multiple of $|t|^p+o(|t|^p)$ to the pinched norm power. The other blocks average to $T+O(t^2)$, so their average norm power is at least $\|T\|_p^p-O(t^2)$. This contradicts optimality since $p<2$.

Some summand has rank below $\operatorname{rank} S$ by the projection choice. Pick a unit $y$ in $\operatorname{ran} T$ perpendicular to its image and solve $T^{p-1}u=y$. Append a zero coordinate $e$. Retain this summand's rotation on its initial support and map $e$ to $y$, completing unitarily. Add $t vv^*$ to its modulus, $v=u+Le$. With $d=C_p(n)^p$, the derivative at zero of numerator power minus $d$ times denominator power is $p(L-d\,u^*S^{p-1}u)$ since the image of $u$ is perpendicular to $y$. Here trace differentiation on the self-adjoint dilation gives $p\operatorname{Re}\operatorname{Tr}T^{p-1}Z'$ for a direction $Z'$ even at a singular $T$, as $|s|^p$ is continuously differentiable. Large fixed $L$ and small $t>0$ give strict growth. If $S$ were singular, the Gram construction restricted to its support would attain the same quotient at smaller order. Thus $S,T,R$ are invertible for this choice of maximizer.

Set $r=p/2$, $\nu=p-1$, $M=S^{1/2}R S^{1/2}$ and $G=S^{1/2}M^{r-1}S^{1/2}$. The gradients of the numerator in $R,S$ are $rG$ and $r S^{-1/2}M^r S^{-1/2}$, the latter by symmetry and polar decomposition. Varying $D$ on its unitary orbit gives $[G,D]=0$. Varying each opposite pair together gives equal diagonal entries of $G$ at its two endpoints in a simultaneous eigenbasis, and $\operatorname{Tr}GD=0$. One can split a pair of zero eigenvalues in the same way. Finally add the same Hermitian increment to both matrices. The sum of the gradients equals $pd S^\nu$, and left multiplication by $S$ followed by taking the commutator with $S$ gives
$$
 2d S^p=SG+GS+DG,\qquad [S^2,G]+[S,DG]=0. \tag{1}
$$

## Order four

The spectrum of $D$ has two opposite pairs, possibly including a zero pair. If the nonzero magnitudes coincide, every positive eigenvector in a joint eigenbasis can be paired with any negative one, forcing $G$ scalar. On a two-dimensional zero space the splitting variation makes $G$ scalar there. If $G$ is scalar throughout, (1) forces $S$ to commute with $D$. Decomposing into opposite pairs bounds the quotient by $C_p(2)$, impossible. Thus in a suitable basis
$$
 G=\operatorname{diag}(g,g,j,j),\qquad D=\operatorname{diag}(a,-a,b,-b),\qquad g>j>0,\quad a,b\ge0.
$$
Within either group the commutator forces no coupling between distinct signs. In a zero pair diagonalize the corresponding compression of $S$. For an entry $S_{ik}\ne0$ between the first and second groups, the commutator now gives
$$
 (g-j)(S_{ii}+S_{kk})=jD_{kk}-gD_{ii}. \tag{2}
$$
The graph of nonzero off-diagonal entries is bipartite with at least the edge from the first positive to the second negative missing. Hence it is a forest. In fact it is a matching. Remove phases along its trees to make the edges negative real. For $\lambda>0$, $(S+\lambda I)^{-1}$ is strictly positive entrywise within each connected component by expanding in powers of $I-(S+\lambda I)/c$ for $c>\|S+\lambda I\|$. If two vertices were at distance two then $(S^p)_{ik}>0$ by
$$
 S^p=\frac{\sin(\pi(p-1))}{\pi}
 \int_0^\infty \lambda^{p-2} S^2(S+\lambda I)^{-1}\,d\lambda ,
$$
since $S^2(S+\lambda I)^{-1}=S-\lambda I+\lambda^2(S+\lambda I)^{-1}$. This contradicts the zero right side of (1) in that position.

A zero pair would leave at least one endpoint isolated by (2) and the matching property. At an isolated zero endpoint (1) gives $d=1$, so $a,b>0$. A positive-positive edge would give $R_2\ge S_2$ in that block and $G_2\le S_2^{p-1}$ by operator antitonicity of the power $r-1$. For the distinct eigenvalues $s_1>s_2$ of $S_2$ put $L=(s_1^p-s_2^p)/(s_1-s_2)$. The off-diagonal equation and the trace comparison give
$$
 2dL=g+j\le s_1^{p-1}+s_2^{p-1}<2L .
$$
The last difference after clearing denominators equals $(s_1+s_2)(s_1^{p-1}-s_2^{p-1})>0$. This excludes that edge.

### Ruling out a negative-negative edge

Define
$$
 d_\pm(x)=(1\pm1/(2x))(1\pm1/x)^{r-1},\qquad
 g_\pm(x)=x^r(x\pm1)^{r-1}.
$$
An isolated scalar with difference $b_0>0$ has entries $b_0 X,b_0(X+1)$, where $d=d_+(X)$ by (1). Its contribution to numerator minus $d$ times denominator in the powered quotient equals $b_0^p g_+(X)/2$. For a negative difference $-b_0$ the corresponding entries are $b_0Y,b_0(Y-1)$ and the contribution is $-b_0^p g_-(Y)/2$, with $d=d_-(Y)$. Both $X>0$ and $Y>1$ are uniquely determined for $d>1$. Differentiation in $q=1/x$ gives derivatives $(1+q)^{r-2}(\nu+rq)/2$ and $(1-q)^{r-2}(-\nu+rq)/2$ of the two functions, with common value one at $q=0$ for the functions themselves.

If the two negatives were joined, both positives would be isolated. In the negative block let $B_0=S_2-R_2>0$ have eigenvalues $b_1>b_2>0$ (equality was already excluded), and put $t=\operatorname{Tr}S_2$. Keep $S_2$, $\det R_2$ and $\operatorname{Tr}(S_2R_2)$ fixed while varying $\sigma=\operatorname{Tr} R_2$. This is possible in both directions because the matrices do not commute. In an eigenbasis of $S_2$ the diagonal of $R_2$ is determined linearly by the two traces. The fixed determinant determines a strictly positive squared off-diagonal modulus nearby. This preserves both contributions of the negative block.

Since $\det B_0=\det S_2+\det R_2-t\sigma+\operatorname{Tr}(S_2R_2)$, the product $(t-b_1)(t-b_2)$ is fixed. Multiply the factors by $e^u,e^{-u}$ locally. Both are positive and their sum has nonzero derivative at zero because $b_1\ne b_2$, giving a valid reparametrization. Rescale the isolated positives to maintain the spectral pairing. Optimality would require a local maximum of $b_1^p+b_2^p$. Its vanishing first derivative gives
$$
 (t-b_1)b_1^\nu=(t-b_2)b_2^\nu=q_0,\qquad
 t=\frac{b_1^p-b_2^p}{b_1^\nu-b_2^\nu}.
$$
The second derivative is $p q_0\{\nu t(1/b_1+1/b_2)-2p\}>0$. Indeed for $b_1/b_2=e^{2w}$ the factor $t(1/b_1+1/b_2)$ equals $2\cosh(w)\sinh(pw)/\sinh(\nu w)>2p/\nu$ by strict increase of $\sinh x/x$. This is impossible.

### The surviving edge

No edges would again reduce to order two. The only possible edge joins the first negative and the second positive. Divide through by $a$, rename the rescaled variables and remove the phase. We obtain
$$
 S=[X]\oplus S_2\oplus[bY],\qquad S_2=\begin{pmatrix}t-y&z\\z&y\end{pmatrix},\qquad
 R=S+\operatorname{diag}(1,-1,b,-b),\quad z>0.
$$
Now $d=d_+(X)=d_-(Y)$, $g=g_+(X)$, $j=b^\nu g_-(Y)$. The two isolated scalars each normalized to unit difference together give a legal order-two pair, whose quotient power is strictly below $d$. Their signed contributions give $g_+(X)<g_-(Y)$ and hence $0<b<1$. All entries can be real and the projections onto sums and differences can be real, proving equality of the two field optima.

## The coupled block

Write $R_2=S_2+\operatorname{diag}(-1,b)$ with $b=0$ in order three. Set $T=t+b$, $w=\det S_2$ and $h=\sqrt{\det R_2/w}$. Denote the eigenvalues of $M_2=S_2^{1/2}R_2S_2^{1/2}$ by $\ell^2,\ell^2 u^2$, where $0<u<1$. They cannot coincide since then $G_2$ would be a multiple of the nondiagonal $S_2$. Define
$$
 H(u)=\frac{u^\nu-u}{1-u^p},\qquad
 s(u)=u^{2-p}\left(\frac{1-u^p}{1-u^2}\right)^2,\qquad
 A(u)=s(u)^{\nu/2}H(u)^{r-1}.
$$
Interpolation at the two eigenvalues gives $M_2^{r-1}=\alpha I+\beta M_2^{-1}$ with
$$
 \alpha=\ell^{p-2}\frac{1-u^p}{1-u^2},\qquad
 \beta/\alpha=\ell^2 u^2\frac{u^{p-2}-1}{1-u^p}.
$$
Diagonality of $G_2=\alpha S_2+\beta R_2^{-1}$ forces $\beta/\alpha=\det R_2$. Since $\ell^2 u=hw$, this gives $h=H(u)$, $\alpha=\sqrt{s(u)}(hw)^{r-1}$ and
$$
 G_2=\alpha(S_2+\operatorname{adj} R_2)=\alpha\operatorname{diag}(T,t-1).
$$
Let $\tau=(t-1)/T\in(0,1)$, so $G_2=\operatorname{diag}(g,\tau g)$. The trace of $S_2R_2$ is $T(t-1)-(1+h^2)w$ and $s(u)^{-1}=(u+h)(1+uh)/u$. Comparing trace and determinant with the eigenvalues and expanding $\det R_2$ gives
$$
 T=\frac{1+b}{1-\tau},\qquad t=T-b,\qquad
 w=T^2\tau s(u),\qquad y=\frac{(1-h^2)w+b(t-1)}{1+b},\qquad
 z^2=(t-y)y-w.
$$
Let $v\in(0,1)$ be the smaller eigenvalue of $S_2$ divided by the larger, so $v/(1+v)^2=w/t^2$. With $L=(t/(1+v))^\nu(1-v^p)/(1-v)$, interpolation gives
$$
 S_2^p=L\left(S_2-\frac wt(1-H(v))I\right).
$$
Compare the off-diagonal and lower diagonal entries of (1), using the formula for $y$. Together with $g=\alpha T$ these yield
$$
 g=A(u) T^\nu \tau^{r-1},\qquad
 (1+\tau)\frac Tt(1-H(v))=1-h^2,\qquad
 2dL=g(1+\tau). \tag{3}
$$
The isolated positive scalar satisfies
$$
 g=X^r(X+1)^{r-1},\qquad d=(1+1/(2X))(1+1/X)^{r-1}. \tag{4}
$$

## Two scalar equations

Specialize to $p=3/2$. In this section write $\rho=\sqrt\tau$ and $c=C_{3/2}(4)=d^{2/3}$. Given $d>1$, determine $X>0$, $1<Y<3/2$ by
$$
 d^4=\frac{(2X+1)^4}{16X^3(X+1)}=\frac{(2Y-1)^4}{16Y^3(Y-1)}.
$$
These are the unique positive-branch solutions of the isolated scalar equations, since $d_-(3/2)<1$. Define
$$
 P=\sqrt{X^3/(X+1)},\quad Q=\sqrt{Y^3/(Y-1)},\quad V=1+h,\quad N=1-h^2 .
$$
Thus $P=g_+(X)^2$, $Q=g_-(Y)^2$ and $b=\rho^4 P/Q$. For $u=x^{-2}$ with $x>1$ we have $h=1/(x+1+1/x)\in(0,1/3)$ and
$$
 s=\frac{h}{(1-h)^2(1+h)},\qquad T=\frac{1+b}{1-\rho^2},\quad
 \mu=t/T=1-\frac{b(1-\rho^2)}{1+b},\qquad \sqrt w/T=\rho\sqrt{s}.
$$
At this exponent $1-H(v)=t/(t+\sqrt w)$ and $L=(t+\sqrt w)/\sqrt{t+2\sqrt w}$. Substituting in (3) and using the middle equation to simplify the last gives
$$
 P=\frac{T\sqrt V}{N\rho},\qquad 1+\rho^2=N(\mu+\rho\sqrt s),\qquad
 4d^2=\frac{\sqrt V}{\rho}(1+\rho^2+\rho\sqrt{hV}).
$$
It follows that the smaller root of $\rho+1/\rho=m$ is required, where
$$
 m=(4d^2-\sqrt h\,V)/\sqrt V,\qquad \rho=2/(m+\sqrt{m^2-4}).
$$
The two remaining equations are
$$
 \begin{aligned}
 F(h,d)&=h^2+\rho^2+N(1-\rho^2)\frac b{1+b}-\rho\sqrt{hV}=0,\\
 G(h,d)&=P\rho(1-\rho^2)N-(1+b)\sqrt V=0.
 \end{aligned}
$$
Here $G(h,d)$ is a scalar residual, separate from the gradient matrix.

## A box containing every maximizing solution

An explicit lower witness is $S=[x]\oplus S_2\oplus[b(1+v)]$, $R=S+\operatorname{diag}(1,-1,b,-b)$ with
$$
 S_2=\begin{pmatrix}1+u&z\\ z&y\end{pmatrix},\qquad
 10^8(x,u,y,z,b,v)=(462801184,7164997,1004186,3210468,564455,6931700).
$$
The letters here are local to this witness. The block determinants are positive. The chain certificate below at length one yields $c>1.036437086000$ and hence $d>1.05513$. This construction is also given in the [companion note PC-ESP-01-A124](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A124/paper.md). Conversely $P\ge1/[\rho(1-\rho^2)]\ge3\sqrt3/2$ from the first scalar identity. Since $X>P$ we have $X>5/2$ and $d<1.2(1.4)^{-1/4}<1.11$. Therefore all maxima give roots in
$$
 0<h<1/3,\qquad 1.05513<d<1.11.
$$
Here $m>2$ by the endpoint bounds. Integer subdivision below encloses every common root of this box in the open rectangle
$$
 0.0978<h<0.0979,\qquad 1.0551505<d<1.0551506 .
$$

## Uniqueness in the small rectangle

Differentiation gives
$$
 \begin{aligned}
 P_d&=-2P(2X+1)/d,& Q_d&=2Q(2Y-1)/d,\\
 \rho_h&=\frac{\rho^2}{1-\rho^2}
 \left(\frac{2d^2}{V^{3/2}}+\frac{1+2h}{2\sqrt{hV}}\right),&
 \rho_d&=-\frac{\rho^2}{1-\rho^2}\frac{8d}{\sqrt V},\\
 b_h&=4b\rho_h/\rho,& b_d&=4b(\rho_d/\rho-(X+Y)/d).
 \end{aligned}
$$
Using the two endpoints of $d$ to bracket $X,Y$ by bisection to width $10^{-7}$, and monotonicity of $\rho$ in $h,d$, gives the following outward bounds. Subsequent lines follow by substitution, retaining the unrounded endpoint intervals.
$$
 \begin{gathered}
 4.62<X<4.64,\quad 1.06<Y<1.08,\quad 4.17<P,Q<4.23,\\
 0.273<\rho<0.275,\quad 1.047<\sqrt V<1.049,\quad 0.327<\sqrt{hV}<0.329,\\
 0.29<\rho_h<0.32,\quad 0.64<-\rho_d<0.67,\quad
 0<b<0.006,\quad 0<b_h<0.029,\quad 0<-b_d<0.2 .
 \end{gathered}
$$
Put $E=b/(1+b)$, $J=2\rho(1-NE)-\sqrt{hV}>0$. The bounds give
$$
 \begin{aligned}
 F_d&=J\rho_d+N(1-\rho^2)b_d/(1+b)^2<0,\\
 F_h&=2h(1-(1-\rho^2)E)+J\rho_h+N(1-\rho^2)b_h/(1+b)^2
 -\rho(1+2h)/(2\sqrt{hV})<-0.19,\\
 G_h&=PN(1-3\rho^2)\rho_h-2hP\rho(1-\rho^2)-b_h\sqrt V-(1+b)/(2\sqrt V)>0.18,\\
 G_d&=P_d\rho(1-\rho^2)N+PN(1-3\rho^2)\rho_d-b_d\sqrt V<0 .
 \end{aligned}
$$
Between two roots with increasing $d$, the first equation would require decreasing $h$. The second residual would then decrease strictly. Equal $d$ also determines at most one $h$. Existence follows from compactness, necessity and the enclosure of all roots, so this unique solution gives the optimum without assuming sufficiency of every intermediate equation.

## Reproduction

Run in the code directory with Node.js and Python 3.8 or later.

```
node lee-chain.cjs
node lee-order4.cjs
node lee-four-digits.cjs
python lee-signs.py
```

The first program uses characteristic quadratics of the witness block and of its product with the corresponding block of $R$, with outward integer square roots. The second starts with the full box, rounds the upper endpoint $1/3$ upward, and brackets $X,Y$ by integer signs at each $d$ endpoint. It encloses $P,Q$ by monotonicity. Products, quotients and square roots of nonnegative intervals round outward. A box is discarded only if opposite sides of at least one residual equation have disjoint enclosures. The split is in $h$ when its width exceeds a fixed multiple of the width in $d$, and in $d$ otherwise. Both closed children include their common edge.

At decimal precisions 23, 26 and 28 and split factors 50, 33 and 11, the respective numbers of tested boxes are 6,437, 3,711 and 1,775. The retained counts are 10, 8 and 5. Retention requires strict inclusion in the small rectangle and strict comparison of $d^2$ with the cubes of both claimed endpoints for $c$. The third program instead requires width at most $10^{-69}$ in $d$ inside the small rectangle. It encloses the union of all retained $d$ intervals and compares the outer extremes with cubes at scale $10^{60}$. At precisions 85 and 97 and split factors 11 and 21, the visited and retained counts are $(8425,10)$ and $(11553,16)$. Both give $K<10^{60}c<K+1$ with

```
1036437086237640402393074897815729066525229502978329799719964
```

The final program checks all 17 interval comparisons in the uniqueness argument using rational endpoints, including the four derivative signs. For each rational square root it encloses the value between consecutive multiples of $10^{-22}$. The two endpoint bisections are independent of the subdivision programs.
