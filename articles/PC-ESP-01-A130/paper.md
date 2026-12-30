# A finite scalar formula for Lee's constant in order three between exponents one and two

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A130

For two matrices of order three and any fixed real $1<p<2$ we characterize the optimum by a nonempty finite set of scalar triples. Each value retained by the test is attained. The proof gives a uniform finite bound on the number of triples as $p$ varies, without a numerical bound or an automatic solver for arbitrary real input. A special algebraic isolation at $p=3/2$ appears in the [companion note PC-ESP-01-A129](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A129/paper.md).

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

## The finite formula

For $0<u<1$ write $h=H(u)$, $s=s(u)$ and solve for $0<v<1$ in
$$
 h^2-v^\nu+(1+s^{-1}+h^2)v-(1+s^{-1}+h^2)v^{1+\nu}+v^2-h^2v^{2+\nu}=0.
$$
This is the middle equation in (3) after clearing denominators with $b=0$, $\tau=v/[s(1+v)^2]$ and $1-H(v)=(1+v)(1-v^\nu)/(1-v^p)$. There are at most two roots in this interval counting multiplicity. Indeed the six powers have strictly increasing exponents, so a nontrivial sum has at most five positive roots with multiplicity, by dividing by the lowest power and applying Rolle's theorem inductively. The root one is always present, and inversion followed by multiplication by $v^{2+\nu}$ negates the polynomial in real powers.

Require $0<\tau<1$. Compute $t=T=1/(1-\tau)$, $w=t^2v/(1+v)^2$, $y=(1-h^2)w$ and require $z^2=(t-y)y-w>0$. Compute $g,d$ from the first and third equations of (3). The first equation of (4) gives a unique $X>0$ since the logarithmic derivative of its right side has numerator $\nu X+r$ over $X(X+1)$, and the function ranges from zero to infinity. Retain only triples $(u,v,X)$ satisfying the second equation of (4). Then $C_p(3)$ is the largest $d^{1/p}$ on this set. Necessity and nonemptiness follow from the reduction.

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

## Excluding continuous parameter families

For each fixed $d$, equation (4) determines $X$ and thus $g$ uniquely. Indeed $(1+q/2)(1+q)^{r-1}$ has derivative $(1+q)^{r-2}(\nu+rq)/2>0$ in $q=1/X$. Now
$$
 g=A(u)F(\tau),\qquad F(\tau)=\tau^{r-1}(1-\tau)^{-\nu}.
$$
The function $F$ diverges at both endpoints and has a unique minimum at $\tau_0=(2-p)/p$. At the minimum there is at most one possible $u$. An infinite set of admissible $u$ must therefore contain an interval on one monotone branch by definability. On this branch $\tau(u)$ extends real analytically to all smaller positive $u$, since $g/A(u)$ increases as $u$ decreases. Its limit at zero solves $F(\tau)=g$ and is strictly interior.

On the interval the middle equation of (3) becomes
$$
 1+\tau(u)=(1-H(u)^2)\, C(s(u)\tau(u)).
$$
By the analytic extension proved above and the identity theorem, this remains true down to $u=0$ as a limit from the right. The right side tends to one because $s(u),H(u)\to0$, contradicting the interior limit. Thus the triples are finite. Furthermore the tests with variable $p$ define one set in the same o-minimal structure. Cell decomposition with $p$ as first coordinate gives finitely many cells. Finite fibers exclude interval cells in every later coordinate, so each cell contributes at most one triple per $p$. This gives uniform finiteness. For rational $p$ the tests can instead be made semialgebraic by introducing positive variables for rational powers. Real closed field elimination then permits exact comparisons. No assertion of uniqueness for all exponents is needed.
