# The rank-one gap as the exponent approaches two from below

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A133

The advantage over rank-one pairs is exponentially small as the Schatten exponent approaches two from below. We determine its leading coefficient in orders three and four, together with the limiting shape of the coupled block and the exponential scale of its smaller product eigenvalue.

For complex matrices of order $n$ and $1<p<2$ let
$$
 C_p(n)=\max_{(A,B)\ne(0,0)}\frac{\|A+B\|_p}{\||A|+|B|\|_p},
 \qquad |A|=(A^*A)^{1/2},\quad\|A\|_p^p=\operatorname{Tr}|A|^p .
$$
We treat the two-summand case of [Bourin and Zhang, Problem 5.9](https://arxiv.org/pdf/2610.30538#page=17). [Qiu](https://arxiv.org/pdf/2608.17565#page=12) discusses numerical examples. The [Evidence Press sharp-constants manuscript](https://evidencepress.org/releases/schatten-sum-of-moduli-constants/) gives the square and rank-one optima and the order-three lower bound $1.036425091174$ at exponent $3/2$. The [dimension manuscript](https://evidencepress.org/releases/schatten-strict-dimension-growth/) establishes strict size growth and invertibility. We include these latter inputs so the reduction can be checked directly.

Write $d_n=C_p(n)^p$ and $\epsilon=2-p$. Define
$$
 \lambda=1+\sqrt2,\quad c=\lambda^2,\quad
 L_0=(\lambda+1)\lambda^{-1/(\lambda-1)},\quad
 E_3=\frac1{2(c-2)},\qquad E_4=\frac c{c(c-2)-1}.
$$
For $n=3,4$ we prove
$$
 C_p(n)-C_p(2)\sim
 \frac{\lambda L_0^2 E_n}{2\sqrt{\lambda/2}\,(1+c)}\,\lambda^{-4/\epsilon}.
$$
Replacing $E_n$ by $E_4-E_3>0$ gives the difference between the two orders. The value $C_p(2)$ is the rank-one benchmark in either order. Any rank-one pair compresses to order two by restricting its joint domain and range separately, and the maximizing projection in order two below has rank one on each side. The argument does not estimate the supremum over unrestricted sizes. The corresponding structural analyses are also given in [article PC-ESP-01-A130](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A130/paper.md) and [article PC-ESP-01-A131](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A131/paper.md).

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

## Order three

Here $d>1$ excludes $D=0$. Rescale and conjugate to $D=\operatorname{diag}(1,-1,0)$ and $G=\operatorname{diag}(g,g,g_0)$. The commutator in (1) gives $S_{+-}=0$ and, whenever $S_{i0}\ne0$,
$$
 (S_{ii}+S_{00})(g_0-g)=D_{ii}g .
$$
The opposite signs exclude simultaneous coupling. If there were no coupling the zero direction could be dropped to increase the quotient. Coupling only the positive endpoint to zero would give $R\ge S$ on that block. Then $M\ge S^2$ there and operator antitonicity of the power $r-1$ implies $G\le S^{p-1}$. For the zero coordinate vector $e$ we would have by (1) and scalar Jensen
$$
 d\, e^* S^p e=g_0 e^*S e\le(e^*S e)^p\le e^*S^p e,
$$
impossible. Removing a phase leaves a real pair
$$
 S=[X]\oplus S_2,\qquad S_2=\begin{pmatrix}t-y&z\\z&y\end{pmatrix},\qquad
 R=S+\operatorname{diag}(1,-1,0),\qquad X,z>0.
$$
The real projections onto the line of $(e_1+e_2)/\sqrt2$ and its orthogonal complement realize the same value. Thus the complex maximum is also the real maximum.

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

## The order-two scale

At $p=2$ the same projection reduction holds by convexity. The squared quotient is $1+\operatorname{Tr}(SD)/\operatorname{Tr}S^2$. For $D\ne0$ denote the positive spectral compression of $S$ by $U$ and put $x=\|U\|_2/\|D_-\|_2$. In the negative subspace $S_{--}\ge D_-$ because $R\ge0$. Since $\|D_+\|_2=\|D_-\|_2$, Cauchy-Schwarz and pinching give, whenever the quotient exceeds one,
$$
 1+\operatorname{Tr}(SD)/\operatorname{Tr} S^2\le
 \frac{x^2+x}{x^2+1}\le\lambda/2.
$$
Equality is realized by $S=\operatorname{diag}(\lambda,1)$ and $D=\operatorname{diag}(1,-1)$, with padding. By continuity on the fixed compact set $\operatorname{Tr}(|A|+|B|)=1$, each fixed $d_n$ for $n\ge2$ tends to $\lambda/2$.

In order two normalize $D=\operatorname{diag}(1,-1)$. Here $G$ is scalar, so (1) implies commutation. For $S=\operatorname{diag}(X_2,Y_2)$, $Y_2=1+a_2$, the scalar equations are
$$
 d_2=d_+(X_2)=d_-(Y_2),\qquad g_+(X_2)=g_-(Y_2).
$$
We have $X_2\to\lambda$, $Y_2\to1$. This follows from the unique scalar branches and their limits since $d_-$ has limit below one away from one at bounded arguments and tends uniformly to one at infinity. Thus $g_-(Y_2)=(1+a_2)^r a_2^{-\epsilon/2}\to\lambda$, so $a_2^\epsilon\to1/c$. In particular $a_2$ is exponentially small.

Taking the ratios of the equations gives $X_2^p/(2X_2+1)=Y_2^p/(2Y_2-1)=1+O(a_2)$. Implicit differentiation at the limit yields
$$
 X_2=\lambda+\frac{\epsilon\lambda^2\log\lambda}{2(\lambda-1)}+O(\epsilon^2).
$$
Expand $\log g_+(X_2)=\log X_2-(\epsilon/2)\log(X_2(X_2+1))$ and equate it with $\log g_-(Y_2)$. The result is
$$
 a_2\sim L_0\lambda^{-2/\epsilon}. \tag{5}
$$

## Concentration in orders three and four

Use the preceding real block form with $S_{2,11}=1+a$, meaning the upper left entry of the coupled block. The isolated scalars are $X$ and, only in order four, $bY$. In order three put $b=0$ and omit the last scalar. Thus $t=1+a+y$, $T=t+b$. By (4), $X\to\lambda$, and in order four $Y\to1$. The identity
$$
 H(e^{-2x})=\sinh(\epsilon x)/\sinh(px)\le\epsilon/p\qquad(x>0)
$$
and $T/t\ge1$ show from (3) that $\tau\to0$, $b/t\to0$. Hence $t,T\to1$. We also have
$$
 1\le A(u)=\frac{(1-u^p)^{p/2}}{(1-u^2)^{p-1}(1-u^{2-p})^{(2-p)/2}}
 \le\frac{p^{p/2}}{2^{p-1}\epsilon^{\epsilon/2}}\longrightarrow1 .
$$
Indeed for $x=-\log u$ and $f(t)=t/(e^{xt}-1)$ the logarithmic derivative in $x$ is $p f(p)/2-(p-1) f(2)-(2-p)f(2-p)/2<0$ by strict convexity. The sign of $f''$ is that of $(xt-2)e^{xt}+xt+2>0$. Taking the endpoint limits proves the bounds.

The first equation of (3) gives $\tau^\epsilon\to1/c$. In order four $\tau=b^\nu g_-(Y)/g_+(X)$ and $g_-(Y)=2d_nY^p/(2Y-1)\to\lambda$. Thus $b^\epsilon\to1/c$ and $b/\tau\to1/c$. In order three the latter ratio is zero. Denote its limit by $\kappa$.

Set $s=s(u)$. Then $0<s\le1$, $v/\tau=s+o(1)$ and $y/\tau=s+o(1)$ by the formulas for $w,y$. No subsequence can have $s\to1$. Otherwise $a/\tau\to0$ and $H(v)/\tau\to c-1$, so (3) gives $h^2/\tau\to c-2-\kappa>0$. But $h^2 w=a(y+b)-z^2\le a(y+b)=o(\tau^2)$ and $w/\tau\to1$. This is impossible. Hence $a$ and $\tau$ are comparable, $a^\epsilon\to1/c$ and $y,b=O(a)$. Since $(1-u^p)/(1-u^2)\in[p/2,1]$, the upper limit of $u^\epsilon$ is strictly below one. Thus $u$ too is exponentially small.

## Second-order change in the quotient

Put $\theta=y/a$, $\beta=b/a$, $Z=z^2/a^2$. These variables are bounded with $0\le Z\le\theta+\beta$. Write $N=\operatorname{Tr} M^r$, $P=\operatorname{Tr} S^p$. Use $N_0,P_0$ for the scalar pair retaining only $X,1+a$ and differences $1,-1$. The two eigenvalues of the coupled $S_2$ are
$$
 1+a+a^2Z+O(a^3),\qquad a\theta-a^2Z+O(a^3).
$$
For $S_2 R_2$ the trace is $a+a^2[1+2Z+\theta(\theta+\beta)]$, and the determinant is $a^3\theta(\theta+\beta-Z)+O(a^4)$. The larger root is $a+O(a^2)$ since the product is $O(a^3)$ and the trace is $a+O(a^2)$. It follows that
$$
 \mu_+=a+a^2[1+(2+\theta)Z]+O(a^3),\qquad
 \mu_-=a^2\theta(\theta+\beta-Z)+O(a^3).
$$
Using $a^{-\epsilon/2}\to\lambda$, $a^{-\epsilon}\to c$ and $Y\to1$ when present gives
$$
 \frac{N-d_2 P-(N_0-d_2P_0)}{\lambda a^2}=E(\theta,\beta,Z)+o(1),
$$
$$
 E=Z+\theta(\theta+\beta)-\frac c2(\theta^2+\beta^2)
    +(\lambda-1)\theta(\theta+\beta-Z).
$$
In these units the large product root contributes $(2+\theta)Z+o(1)$ beyond $a+a^2$ raised to $r$ and the small root contributes $\lambda\theta(\theta+\beta-Z)+o(1)$. The change in the denominator term contributes $-Z-c(\theta^2+\beta^2)/2+o(1)$. The tail numerator is $o(a^2)$ in order four since $Y\to1$. All small roots are scaled before taking powers. On a bounded nonnegative interval the powers converge uniformly, including at zero. This also covers a singular trial block in the lower bound.

Since $N_0-d_2P_0\le0$ and $P\to c+1$, we obtain $0<d_n-d_2=O(a^2)$. The derivative of $d_+$ stays bounded away from zero near $\lambda$, giving $X-X_2=O(a^2)$. The original interpolation coefficient now gives
$$
 g_+(X)=T\mu_+^{-\epsilon/2}\frac{1-u^p}{1-u^2}
       =a^{-\epsilon/2}(1+o(\epsilon)).
$$
Here $T=1+O(a)$, $\mu_+=a+O(a^2)$ and the exponential bound on $u$ supplies the needed error. Compare logarithms with $g_+(X_2)=a_2^{-\epsilon/2}(1+a_2)^r$. The difference in the two logarithms on the left is $O(a^2)$, hence $a/a_2\to1$.

## Matching bounds and the limiting parameters

The expression $E$ is affine in $Z$. At $Z=0$ it is $-(\theta-\lambda\beta)^2/2$. At $Z=\theta+\beta$ it becomes
$$
 \theta+\beta-\tfrac12\left((c-2)\theta^2-2\theta\beta+c\beta^2\right).
$$
For order three the unique maximum under $\beta=0$ is $E_3$ at $\theta_*=1/(c-2)$. For order four put $\Delta=c(c-2)-1$. The quadratic part is negative definite and the maximum $E_4$ occurs at $\theta_*=(c+1)/\Delta$, $\beta_*=(c-1)/\Delta$. In order three set $\beta_*=0$. Thus $\limsup (d_n-d_2)/a_2^2\le\lambda E_n/(1+c)$.

For the reverse bound set $X=X_2$, $a=a_2$, $\theta=\theta_*$, $\beta=\beta_*$, $Z=\theta+\beta$, and in order four $Y=1$. Then $\det S_2=a\theta-a^2\beta>0$ for small $\epsilon$, $R_2$ is positive semidefinite with determinant zero, and the difference spectrum remains paired. These are admissible trials. Now $N_0-d_2P_0=0$, so the same expansion gives the matching lower bound. The mean value theorem for the power $1/p$ and (5) prove the stated equivalent.

For any maximizing choices in this block form the scaled parameters must converge to $(\theta_*,\beta_*,\theta_*+\beta_*)$. Indeed every accumulation point must attain the strictly positive maximum just computed, which is unique by the two endpoint formulas. Since $a/\tau+y/\tau=T\to1$, this implies $s(u)\to\theta_* /(1+\theta_*)$. We thus obtain a separate spectral conclusion
$$
 \left(\frac{\mu_-}{\mu_+}\right)^{\epsilon/2}
 =u^\epsilon\longrightarrow \frac{\theta_*}{1+\theta_*}.
$$
This gives the exponential rate of the smaller eigenvalue without a claim about its prefactor. All limiting estimates here follow from the displayed equations and need no numerical root selection.
