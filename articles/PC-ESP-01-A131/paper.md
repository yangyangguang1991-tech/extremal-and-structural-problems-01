# Extremal structure and a finite list of candidates in order four

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A131

For two matrices of order four we show that a maximizing Gram pair can be chosen with a single coupled block of order two and two isolated scalars. We give a nonempty finite list of candidates for every fixed exponent between one and two. It has uniformly bounded cardinality over the open interval. The [companion note PC-ESP-01-A132](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A132/paper.md) isolates the value at exponent $3/2$.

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

## The finite test

For $d>1$ determine $X,Y$ from $d=d_+(X)=d_-(Y)$, and put $g=g_+(X)$, $q=g_-(Y)/g$. Require $q>1$. In $0<b<q^{-1/\nu}$ and $0<u<1$ put $\tau=q b^\nu$, $h=H(u)$. Compute $T,t,w,y,z^2$ by the displayed formulas above. Require $z^2>0$, which implies $0<w/t^2<1/4$ and hence specifies a unique $0<v<1$. Test all three equations of (3). Then $C_p(4)$ is the largest $d^{1/p}$ among the surviving triples $(d,b,u)$. The preceding derivation proves necessity and nonemptiness.

## Why each accepted value is attained

Require $z^2>0$ and use its positive square root. Then $t>1$, $0<h<1$, and the two lower diagonal entries $y,y+b$ are positive. Determinants $w,h^2 w$ prove positive definiteness. The trace and determinant identities recover the two spectra, using $\ell^2=hw/u$. Thus the interpolation gives exactly the stated diagonal $G_2$. Let $E=2dS^p-SG-GS-DG$. The isolated scalar equations make the scalar blocks vanish. Equation (3) kills the off-diagonal and lower diagonal entries of $E_2$. Also $[S,E]=0$, since $\tau=(t-1)/(t+b)$ gives $[S^2,G]+[S,DG]=0$ by direct substitution. The remaining upper diagonal entry vanishes because $z\ne0$. Taking traces and using $\operatorname{Tr}DG=0$ gives $d\operatorname{Tr}S^p=\operatorname{Tr}SG=\operatorname{Tr}M^r$ (the last equality uses $\operatorname{Tr}RG=\operatorname{Tr}M^r$). Thus every retained value has a real matrix witness by the projection construction.

## Analytic facts for finiteness

The function
$$
 A(u)=\frac{(1-u^p)^{p/2}}{(1-u^2)^{p-1}(1-u^{2-p})^{(2-p)/2}}
$$
has limit one at zero and strictly positive derivative on $(0,1)$. To see this let $a=-\log u>0$, $f(x)=x/(e^{ax}-1)$. Then
$$
 \frac{d\log A}{da}=\tfrac p2 f(p)-(p-1)f(2)-\tfrac{2-p}2 f(2-p)<0 .
$$
The two weights subtracted sum to $p/2$ and have weighted mean argument $p$. The sign is strict by convexity since $f''(x)$ has the sign of $(ax-2)e^{ax}+ax+2$, positive by differentiating twice from zero.

Also $C(v/(1+v)^2)=1/(1-H(v))$ has a real analytic extension to every positive argument. With $v=e^{-2y_0}$ the argument is $1/(4\cosh^2 y_0)$ and the value is $(1+\tanh y_0\coth(\nu y_0))/2$. Both expressions are analytic in $y_0^2$ at zero, with argument derivative $-1/4$ in that variable. Beyond $1/4$ put $y_0=\mathrm i\theta$, $0<\theta<\pi/2$, giving $(1+\tan\theta\cot(\nu\theta))/2$ at $1/(4\cos^2\theta)$. This proves the extension and $C(0+)=1$.

At each retained tuple equation (1) gives stationarity of $\Phi(S,S+D)$ with respect to the real symmetric $S$. Any variable opposite pair in $D$ is stationary as well by equality of the corresponding diagonal entries of $G$. The quotient is smooth on the open positive definite domain. By Sard's theorem the resulting values $d$ form a null set. On the other hand the scalar tests are definable in the real field with exponentiation, allowing $p$ as parameter and writing positive powers by the exponential and logarithm. By [Wilkie, Theorem 5.2](https://smf.emath.fr/system/files/2017-08/smf_ast_326_131-142.pdf#page=11), every definable subset of the line is a finite union of points and intervals. Projection onto $d$ is definable, so only finitely many values occur.

## Finiteness at one value

For fixed $d$ the data $X,Y,q,g$ are fixed. The first test in (3) reads
$$
 A(u)=J(b)=g\,\tau^{1-r}\left(\frac{1-\tau}{1+b}\right)^\nu,\qquad
 \frac{bJ'(b)}{J(b)}=\nu(1-r)-\nu^2\frac{\tau}{1-\tau}-\nu\frac b{1+b}.
$$
This logarithmic slope decreases strictly from a positive value to negative infinity. Thus $J$ tends to zero at both ends and has a single maximum. Each $b$ gives at most one $u$. If infinitely many $b$ passed all tests, definability would give an open interval in a monotone branch. On that branch the analytic inverse of $A$ determines $u$ down to the endpoint where $J(b_0)=1$, in the direction of decreasing $J$. The point $b_0$ is interior to the original $b$ domain and $u$ tends to zero there.

The second test in (3) becomes
$$
 (1+\tau)T/t=(1-H(u)^2) C(w/t^2).
$$
The analytic extension allows passage through $w/t^2=1/4$ if necessary. By the identity theorem the equality continues to the stated limit. The right side tends to one since $s(u),H(u)\to0$, while the left side tends to a value strictly above one. This contradiction proves finiteness. Cell decomposition of the definable set of quadruples $(p,d,b,u)$, taking $p$ first, gives a uniform finite bound as no later coordinate can have an interval fiber. This argument supplies no numerical size of that bound. Rational exponents allow elimination over the real closed field by introducing positive variables for rational powers. We give no algorithm for arbitrary real exponent inputs.
