# Trace convexity in A127 and A128

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  PC-ESP-01  /  Question 028

## Original pages

Keith Ball, Eric A. Carlen and Elliott H. Lieb, [Sharp uniform convexity and smoothness inequalities for trace norms](https://doi.org/10.1007/BF01231769), *Inventiones Mathematicae* 115 (1994), 463–482. The [Göttingen volume](https://gdz.sub.uni-goettingen.de/id/PPN356556735_0115) contains the entire article. See [the title page](https://gdz.sub.uni-goettingen.de/download/pdf/PPN356556735_0115/PPN356556735_0115.pdf#page=470), [Theorem 1(b) and (1.7)](https://gdz.sub.uni-goettingen.de/download/pdf/PPN356556735_0115/PPN356556735_0115.pdf#page=472) and [the matrix argument](https://gdz.sub.uni-goettingen.de/download/pdf/PPN356556735_0115/PPN356556735_0115.pdf#page=483). The copy checked has 578 PDF pages with SHA-256

    c60157d455b6b19f0feda8120eac49df70bbc4266edf44464d8f2289cd054907

PDF pages 470–489 were inspected as page images, including both ends of the article. The cover in this file adds one page to the digital library's leaf order. The volume itself is outside this distribution.

| Printed pages | What was checked |
| --- | --- |
| 463–464 | The authors, scope and normalization of the modulus of convexity. |
| 465–466 | Theorem 1(b), the direction change above two and the separate restrictions in Theorem 2. |
| 467–470 | The scalar comparison in Proposition 3 and the distinction between averaging squares and averaging powers. |
| 471–474 | The roles of the variational formula, duality and the change of normalization. |
| 475–476 | The trace norm convention, (3.3), block doubling and the self-adjoint reduction. |
| 477–479 | The comparison with the absolute value, the resolvent argument, diagonal averaging and the final scalar inequality. |
| 479–482 | Section IV treats Hanner's inequality separately. The references close the article on page 482. |

## Application

For $1<p\le 2$ put $\nu=p-1$. The inequality used in A127 and A128, with the unnormalized trace, is

$$
 \|X\|_p^2+\nu\|Y\|_p^2
 \le \left(\frac{\|X+Y\|_p^p+\|X-Y\|_p^p}{2}\right)^{2/p}.
$$

It is Theorem 1(b) at printed page 465. No Hanner hypothesis is needed. In the two articles $X=\operatorname{diag}(B,D)$ and $Y$ has zero diagonal blocks and off-diagonal blocks $Z$ and $Z^*$. The block sign involution interchanges $X+Y$ and $X-Y$. Both have norm one. Squaring $Y$ shows that its two diagonal blocks after squaring have the same nonzero spectrum with multiplicities. Hence

$$
 \big(\operatorname{Tr} B^p+\operatorname{Tr}D^p\big)^{2/p}
       +\nu\big(2\|Z\|_p^p\big)^{2/p}\le 1 .
$$

If $0\le E\le D$, then $\operatorname{Tr}(D-E)^p\le\operatorname{Tr}(D-E)D^\nu$ by operator monotonicity and positivity under the trace. In particular $1-\delta=\operatorname{Tr}B^p+\operatorname{Tr}(D-E)^p$ does not exceed the first base in the last display. Convexity gives $1-(1-\delta)^{2/p}\le 2\delta/p$ on $[0,1]$. Taking square roots gives the factor $2^{-1/p}\sqrt{2/(p\nu)}$ in both applications. Compare [Ricard and Xu, page 2](https://arxiv.org/pdf/1405.0431#page=2).

## Independent check of the differential step

Here is a verification of the special self-adjoint inequality used above. It follows the pinching argument of Ball, Carlen and Lieb but derives the absolute-value comparison directly. This avoids depending on coefficients in the expanded resolvent on printed page 477. At $p=2$ the parallelogram law gives equality. Suppose $1<p<2$.

Set $f(t)=\operatorname{Tr}|H+tK|^p$ for Hermitian matrices. At invertible $H$ with eigenvalues $h_i$ use $g(x)=\operatorname{sign}(x)|x|^{p-1}$. In the eigenbasis of $H$,

$$
 f''(0)=p\sum_{i,j} g^{[1]}(h_i,h_j)|K_{ij}|^2,\qquad
 g^{[1]}(x,y)=\frac{g(x)-g(y)}{x-y},
$$

where a repeated argument denotes the derivative. Indeed differentiation of the trace gives $p\operatorname{Tr}g(H+tK)K$. The derivative of $g(H)$ multiplies entry $ij$ by the displayed divided difference. To see this, interpolate $g$ and its first derivative at the distinct eigenvalues by a polynomial. Its error on the perturbed spectrum is $O(t^2)$ by the eigenvalue perturbation bound. For a monomial the product rule gives the divided difference by summing a geometric progression. The first trace derivative follows by the same argument with $|x|^p$.

For $a>b>0$,

$$
 \frac{a^\nu+b^\nu}{a+b}\ge\frac{a^\nu-b^\nu}{a-b}
$$

since $a b^\nu\ge b a^\nu$. At equality of the arguments use continuity. Thus replacing $H$ by $|H|$ can only decrease $f''(0)$ and leaves $f(0)$ unchanged.

For positive $H$ write $R=(sI+H)^{-1}$. The scalar identity
$x^\nu=c_\nu\int_0^\infty s^\nu(1/s-1/(s+x))\,ds$, with $c_\nu>0$ fixed by $x=1$, gives

$$
 f''(0)=p c_\nu\int_0^\infty s^\nu \operatorname{Tr}(RKRK)\,ds .
$$

The differentiated integrand is bounded in absolute value by a constant times $s^\nu/(s+\lambda_{\min}(H)/2)^2$ in a neighborhood of zero in the perturbation variable. The trace integrand is convex in $H$. Along direction $A$ its second derivative is $4\operatorname{Tr}C^2T^2+2\operatorname{Tr}CTCT$, where $C=R^{1/2}AR^{1/2}$ and $T=R^{1/2}KR^{1/2}$. This follows by expanding the two resolvents to second order. Hilbert–Schmidt Cauchy–Schwarz bounds the absolute value of the second trace by the first trace without its factor four.

Average over all diagonal signs in an eigenbasis of $K$. This preserves $K$ and replaces $H$ by its diagonal with entries $z_i>0$. Both $f''(0)$ and $f(0)$ can only decrease, the latter by convexity of the norm power. If $w_i$ are the eigenvalues of $K$, the diagonal second derivative is $p\nu\sum_i z_i^{p-2}w_i^2$. Applying Hölder to the factors $(z_i^{p-2}w_i^2)^{p/2}$ and $(z_i^p)^{(2-p)/2}$ gives

$$
 f(0)^{(2-p)/p} f''(0)\ge p\nu\|K\|_p^2 .
$$

Consequently $(f^{2/p})''\ge 2\nu\|K\|_p^2$ at each invertible point of the pencil. For $H=\operatorname{diag}(X,X)$ and $K=\operatorname{diag}(Y,-Y)$ this function is even. One may first perturb $X$ by a scalar multiple of the identity to make it invertible. Then the determinant has finitely many real zeros. The trace power is continuously differentiable across them since $|x|^p$ is continuously differentiable, as follows also by uniform polynomial approximation of its derivative on a compact spectral interval and integration. The outer power has the same property on the nonnegative axis. Integrate on each intervening interval and join using continuity of the first derivative. At one this gives $f(1)^{2/p}\ge f(0)^{2/p}+\nu\|K\|_p^2$. Divide by $2^{2/p}$ and pass to the limit in the perturbation. This proves the required form with its precise coefficient.
