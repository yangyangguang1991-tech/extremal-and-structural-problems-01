# An algebraic solution for two matrices of order three at exponent 3/2

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A129

For a pair of matrices of order three at exponent $3/2$ we determine the best quotient by a unique algebraic root. The real and complex optima coincide. Its value lies strictly between $1.036425091174407$ and $1.036425091174408$. The certificate below resolves sixty decimal places. For the general-exponent candidate set see the [companion note PC-ESP-01-A130](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A130/paper.md).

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

## The algebraic equations at exponent three halves

For $x>7$ put
$$
 V=x^2+x+1,\quad W=V^2-x^3,\qquad B_0=(x^2+1)(x+1).
$$
There is a unique $x>7$, $X>0$ satisfying
$$
 G_*(x):=\frac{V^9}{x^3 W^2 B_0^2}=\frac{X^3}{X+1},
 \qquad
 D_*(x):=\frac{(x+1)^4(B_0+2x^2)^2}{16x^3 V^3}
 =\frac{(2X+1)^4}{16X^3(X+1)}.
$$
Then $C_{3/2}(3)=D_*(x)^{1/6}$.

To prove this start with $u=x^{-2}$, $x>1$, $a=x+1/x$, and let $B=t/\sqrt w=\sqrt v+1/\sqrt v$. Substitution gives
$$
 h=1/(a+1),\quad H(v)=1/(B+1),\quad
 1/s(u)=a^2(a+2)/(a+1)^2,\quad \tau=1/(s(u)B^2).
$$
The middle equation in (3) is $B^2-a(a+2)B+a^2(a+2)=0$. Its roots are $a(1+x)$ and $a(1+1/x)$. Replacing $x$ by its reciprocal for the first root leaves $a,h,s(u)$ unchanged, so we may write $B=a(1+1/x)$ with $x$ temporarily on either side of one. It follows that
$$
 h=x/V,\quad B=B_0/x^2,\quad \tau=x^3/V^2,\quad
 t=V^2/W,\quad w=t^2/B^2,\quad y=(1-h^2)w .
$$
The required coupling satisfies
$$
 0<z^2/w=t(1-h^2)-1-t^2(1-h^2)^2/B^2
 =\frac{x^2(x^2+1)(x^3-x^2-x-1)}{W^2}.
$$
The cubic is negative on $(0,1]$ and increasing from a negative value at one to a still negative value at $3/2$. Thus $x>3/2$ and the reciprocal branch is excluded. At this exponent $L=(t+\sqrt w)/\sqrt{t+2\sqrt w}$. Equation (3) now gives $g^4=t^2s(u)/(h\tau)=G_*(x)$ and $d^4=g^4(1+\tau)^4/(16L^4)=D_*(x)$. Equation (4) gives the other sides.

## Selecting the global value

The order-two pair $S=\operatorname{diag}(4,1)$, $R=\operatorname{diag}(5,0)$ is admissible by the two projections, so by padding $d^4\ge20^3/9^4=8000/6561$. The logarithmic derivatives of $D_*$ and $G_*$ multiplied respectively by $(x+1)(B_0+2x^2)xV$ and $VxWB_0$ equal $P(x)$ and $(x^3+x+1)P(x)$ with
$$
 P(x)=x^6-2x^5-5x^4-9x^2-6x-3 .
$$
This polynomial has one sign change, is negative at zero and positive at seven. Both functions first decrease and then increase. Direct substitution gives $\max(D_*(3/2),D_*(7))<8000/6561$, excluding the whole interval at a maximum.

On $x>7$, $G_*$ increases, and $X^3/(X+1)$ increases from zero to infinity, defining a strictly increasing $X(x)$. The second right side decreases strictly in $X$, while $D_*$ increases. Hence there is at most one solution. Existence follows from compactness of the original problem and necessity of the equations for an actual maximum. The recovered $z=\sqrt{(t-y)y-w}$ and the projections above then give a real maximizing pair. The ratio to the sixth power is $d^4$.

## Integer certificates

Run the following with Node.js in the code directory.

```
node lee-order3.cjs
node lee-three-digits.cjs
```

The first program brackets $x$ strictly between $11.626363254958998887$ and its successor in units of $10^{-18}$. At each endpoint it bisects the first equation for $0<X<10$ with mesh $10^{-27}$ and tests the second residual using the endpoint least favorable to the claimed sign. The residual changes from negative to positive. Rational sixth-power comparisons certify the initial enclosure.

The second program starts at $7,13$ and bisects to width at most $10^{-78}$. A common denominator $10^{160}$ is used for the inner computation on $0<X<20$. Indeterminate signs cause failure. Finally both endpoints are tested against sixth powers. The output $K$ gives $K<10^{60}C_{3/2}(3)<K+1$.

```
1036425091174407662560924871143431636183453825703873004860510
```
