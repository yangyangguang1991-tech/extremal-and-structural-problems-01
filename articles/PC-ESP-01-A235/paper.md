# Finite-part identities and uniform density of zeros in the nonconvex range

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A235

For $0<p<1$ we compute the finite part of a double-pole integral at a zero. It yields a two-sided pointwise estimate in terms of a positive convolution and an upper bound for the gap lengths. We include the separation argument from [companion note PC-ESP-01-A234](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A234/paper.md) before using it.

## Problem and prior results

Let $\varphi(0)=1$ minimize the integral of $|\varphi|^p$ on the line among entire functions of type at most $\pi$. Put $W=|\varphi|^p$, $J=\int W$ and $Z=Z(\varphi)$. Taking the real part by entire reflection shows $\varphi$ is real on the line. Translation and normalization give $\|\varphi\|_\infty=1$ and dilation gives exact type $\pi$. We use [Brevig, Chirre, Ortega-Cerda and Seip, Theorem 1.4(a)](https://arxiv.org/pdf/2210.13922#page=4) for the bounded number of distinct zeros in any unit interval. The zeros are real. For a nonreal conjugate pair we could replace $|1-x/z_0|^2$ by $(1-x\Re(1/z_0))^2$ in the real-axis factorization, strictly decreasing the integral while preserving type and normalization.

[Theorem 1.4(b,c) of the same paper](https://arxiv.org/pdf/2210.13922#page=4) gives separation from $p=1/2$ and uniform density from $p=1$. [Theorem 1.4 and the discussion preceding it in Ortega-Cerda, Radchenko and Seip](https://arxiv.org/pdf/2612.21879#page=3) give simplicity and zero asymptotics for all positive exponents, treating $p=2$ by the sinc solution. Together with evenness these asymptotics imply both gap bounds. They also state the Schwartz reproduction identity in [equation (1.9)](https://arxiv.org/pdf/2612.21879#page=4) and indicate its derivation from their growth estimates. We give a local variation argument which needs no asymptotic expansion of the zeros. We use only the two-sided infinitude of the zeros from the classical Cartwright count, as in the [proof of Lemma 8.3](https://arxiv.org/pdf/2210.13922#page=50).

## A comparison for real roots

Let $k\ge2$ and $u_1,\ldots,u_k\in[-1,1]$ include both endpoints, allowing repetitions. Put $A(u)=\prod_l|u-u_l|^p$. For some finite $B>1$,
$$
 \int_{-B}^B\frac{A(u)}{u^2-1}\,du>0 .
$$
Indeed inversion $u=1/v$ takes the positive exterior measure to $|dv|/(1-v^2)$. The identity
$$
 |1-u_l v|^2-|v-u_l|^2=(1-u_l^2)(1-v^2)\ge0
$$
gives $A(1/v)\ge |v|^{-kp} A(v)$ for $0<|v|<1$. This strictly outweighs the inner negative integral, even allowing the positive integral to be infinite. A finite truncation suffices. For converging configurations with both endpoints retained and exponents converging to a positive value one can fix $B$ from the limit. The endpoint singularities are dominated by a constant times $|1-|u||^{p_{\min}-1}$ for a positive lower bound $p_{\min}$ no greater than one. Multiplication by a factor converging uniformly to one on the truncated interval preserves the sign.

## Moving roots and excluding collisions

If $a$ is a multiple root of multiplicity $k\ge2$, perturb by
$$
 \varphi_\delta(x)=\varphi(x)\left(1-\frac{\delta^2x^2}{(x-a)^2}\right).
$$
This is an entire normalized competitor. In the coordinate $y=(x-a)/x$ near the root, the density becomes $|y|^{(k-2)p}|y^2-\delta^2|^p h(y)\,dy$ with a smooth positive $h$ and absolute Jacobian. The derivative of the full integral for small $\delta>0$ equals
$$
 -2p\delta\int\frac{|\varphi_\delta(x)|^p}{y^2-\delta^2}\,dx.
$$
Local translation at the two moving simple roots justifies differentiation. Away from them ordinary domination applies. Put $y=\delta u$ and use the real-root comparison with the remaining $k-2$ positions zero. The term in the integral is positive after integration over $|u|\le B$, and is nonnegative outside. Thus splitting lowers the objective, a contradiction.

For a simple zero $a$, variation by $\varphi(x)(1+\epsilon x/(x-a))$ gives the first equation below. Its only new local singularity is $|x-a|^{p-1}$. Partial fractions give the second for distinct zeros $a,b$,
$$
 \int W(x)\frac{x}{x-a}\,dx=0,\qquad
 \int W(x)\frac{x^2}{(x-a)(x-b)}\,dx=0 .
$$
These identities are also instances of the orthogonality relations in [Brevig et al., Lemma 3.3](https://arxiv.org/pdf/2210.13922).

Suppose pairs of distinct zeros approach each other. They escape compact sets. For each pair retain the zeros within unit distance of the first member. After passage to a subsequence their count is fixed and relative positions converge. Take the entire cluster converging relatively to zero, whose extreme roots are $c_j\pm\delta_j$, with $\delta_j\to0$. The remaining roots stay a fixed distance away from the cluster. Pass to a subsequence with $a_{jl}=c_j+\delta_j u_{jl}$ in the cluster and all $u_{jl}$ converging. Put
$$
 h_j(x)=x^2\left|\frac{\varphi(x)}{\prod_l(x-a_{jl})}\right|^p .
$$
In a fixed small neighborhood of $c_j$ the functions are positive and
$$
 (\log h_j)''(x)=-2/x^2-p\sum_{a\ {\rm outside\ the\ cluster}}(x-a)^{-2}
$$
is uniformly bounded by Hadamard factorization and the unit-interval count. Thus, for fixed $B$,
$$
 h_j(c_j+\delta_j u)/h_j(c_j)
 =\exp(\lambda_j u+O_B(\delta_j^2)),\qquad
 \lambda_j=\delta_j(\log h_j)'(c_j).
$$
We do not presume a bound for the first derivative.

Use the two extreme roots in the second identity. After division by the positive factor $\delta_j^{kp-1}h_j(c_j)$, with $k$ the cluster size, the part on $[-B,B]$ is
$$
 \int_{-B}^B\frac{\prod_l|u-u_{jl}|^p}{u^2-1}
 e^{\lambda_j u+O_B(\delta_j^2)}\,du.
$$
The omitted part is nonnegative. If a subsequential limit of $\lambda_j$ is zero, choose $B$ by the real-root comparison. For a finite nonzero limit the limiting integral diverges positively on one exterior ray, so again some finite $B$ works. Dominated convergence applies on the chosen interval in both cases. If $|\lambda_j|\to\infty$, take $B=3$. The negative part costs at most $C e^{|\lambda_j|}$ whereas $2\le|u|\le3$ with the favorable sign contributes at least $c e^{2|\lambda_j|}$. All cases contradict orthogonality. This proves separation.

## A finite part in the nonconvex range

In this section $0<p<1$. Put
$$
 Q(y)=\int\frac{W(x)}{1+(x-y)^2}\,dx,\qquad
 \Delta(y)=\min(1,\operatorname{dist}(y,Z)).
$$
Two elementary estimates are
$$
 \sup_{|z-y|\le2}|\varphi(z)|^p\le C Q(y),\qquad
 Q(y)\le2(1+(y-t)^2)Q(t).
$$
The second follows from comparison of kernels. For the first take the Poisson majorant for the $p$th power of the bounded analytic function $e^{i\pi z}\varphi(z)$ in the upper half-plane, and reverse the sign below. Average over a unit disk about each point by subharmonicity. In the near part $|x-y|\le6$ integrate the Poisson kernel horizontally first, which costs at most one at each height. Farther away the kernel is at most $C/(1+(x-y)^2)$. Exponential factors stay bounded on these disks. Cauchy's estimates give the corresponding derivative bounds on a smaller disk.

Hadamard factorization gives $(\log W)''=-p\sum_{a\in Z}(x-a)^{-2}$ in every gap. Each unit interval splits into a bounded number of segments on which $W$ increases then decreases, allowing either part to be empty. Its variation on each segment is at most twice the maximum. Since $W$ is locally absolutely continuous even at the roots and $\sum_{j\in\mathbb Z}Q(j)\le C J$, we have $\int|W'|<\infty$, $W\to0$ at infinity and $\varphi'\in L^p$.

At a zero $a$ use the variation
$$
 f(z)=\frac z{z-a}\left(\varphi'(z)-\frac{\varphi(z)}{z-a}\right).
$$
The apparent pole is removable and $f(0)=0$. This function has finite power integral and preserves type in the variation. The product $|\varphi|^{p-1}|f|$ is integrable by $C(|W'|+W)$ away from $a$ and the local power $|x-a|^{p-1}$ near $a$. The inequality $||1+v|^p-1|\le C_p|v|$ follows by splitting at $|v|=1/2$. Thus dominated differentiation gives the absolutely integrable combination
$$
 0=\int\frac{x}{x-a}\left(\frac1p W'(x)-\frac{W(x)}{x-a}\right)\,dx.
$$
Set $A_a=|\varphi'(a)|^p$ and
$$
 I_a=\lim_{\epsilon\downarrow0}\left[
 \int_{|x-a|>\epsilon}\frac{W(x)}{(x-a)^2}\,dx-
 \frac{2A_a}{1-p}\epsilon^{p-1}\right].
$$
The limit exists by $W(a+u)=A_a|u|^p(1+O_a(u))$. Integrate the derivative term by parts outside the deleted interval. The two inner boundaries contribute $-2aA_a\epsilon^{p-1}/p+o(1)$, exactly canceling the divergent part of $a(1/p-1)\int W(x)/(x-a)^2\,dx$. The remaining equation and first root variation give
$$
 a(1/p-1)I_a=\int\frac{W(x)}{x-a}\,dx=-J/a,\qquad
 I_a=-\frac{pJ}{(1-p)a^2}.
$$

## Size at zeros and a polynomial lower bound

Choose $0<\rho<1$ less than a quarter of the separation. Write $h_a(u)=W(a+u)/|u|^p$ with the positive removable value at zero. On $[-\rho,\rho]$ the other-root sum gives $-C\le(\log h_a)''\le0$ uniformly. The geometric mean bound gives
$$
 h_a(u)+h_a(-u)\ge 2A_a e^{-Cu^2/2}.
$$
Insert this in the local finite part. The error of this lower comparison after subtracting the constant integrates against $|u|^{p-2}$ because it is $O(A_a u^2)$. Thus
$$
 I_a\ge\int_{|x-a|\ge\rho}\frac{W(x)}{(x-a)^2}\,dx-C_\rho A_a .
$$
The identity implies $A_a\gtrsim J/a^2+\int_{|x-a|\ge\rho}W(x)/(x-a)^2\,dx$. Conversely the disk estimates give $A_a\le C Q(a)$ and $W(a+u)\le C|u|^pQ(a)$ for $|u|\le1$. Choose $\rho$ small enough that the part of $Q(a)$ from $|u|<\rho$ is at most $Q(a)/2$. The far part is controlled by the last lower bound on $A_a$. Hence $A_a\asymp Q(a)$. The second derivative estimate and Taylor's theorem now give a fixed $\eta>0$ with $4\eta$ less than the separation and
$$
 W(a+u)\asymp |u|^p Q(a)\qquad(|u|\le2\eta).
$$

If $x$ belongs to a gap and $c$ lies outside its open interior, then
$$
 W(x)\ge c_1 Q(c)\Delta(x)^p(1+|x-c|)^{-2}.
$$
Near the endpoints use the last estimate and the kernel comparison. In the middle, trimmed by $\eta$ at each end, the function $\log W(x)+2\log(1+|x-c|)$ is concave and hence bounded below by the lesser endpoint value. This uses no upper gap bound. Set $c=0$, handling the one gap containing zero by compactness and the endpoint estimates. We obtain $W(x)\gtrsim\Delta(x)^p/(1+|x|)^2$.

## Reproduction

Let $\Phi=W/(J\varphi)$ away from the discrete zero set. For $0<p<1$ the lower bound and separation yield
$$
 \int_y^{y+1}|\varphi(x)|^{p-1}\,dx
 \le C(1+|y|)^{2(1-p)/p},
$$
since $\Delta^{p-1}$ has bounded integral on each unit interval. Thus $\Phi$ defines a tempered distribution. For any entire $f$ of type at most $\pi$ whose restriction to the line is Schwartz, we claim
$$
 f(0)=\int f(x)\Phi(x)\,dx .
$$
For real $f$ put $g=f-f(0)\varphi$. In the variation by $tg$ the difference quotient is bounded almost everywhere by $C_p|\varphi|^{p-1}|g|$, an integrable function by the preceding estimate. Differentiation at zero gives the identity. Apply it to the real and imaginary parts using entire reflection for complex $f$.

## A positive test excludes long gaps

Take a nonnegative real Schwartz function $k$ of type at most $\pi$, positive near zero, for example the square of the inverse Fourier transform of a nonzero even nonnegative smooth function compactly supported in $(-\pi/2,\pi/2)$. Suppose gaps of length $2R\to\infty$ have midpoints $c$. Put $\beta=(1-p)/p$. Reproduction gives
$$
 J k(-c)=\int k(x-c)\operatorname{sgn}\varphi(x)\,W(x)^{-\beta}\,dx.
$$
On the gap the integrand has constant sign. The disk estimate near $c$ bounds the integral in absolute value from below by $c_2 Q(c)^{-\beta}$ on a fixed central subinterval. Outside the gap, apply the lower bound with this $c$ separately in every other gap. The absolute integral is at most
$$
 C Q(c)^{-\beta}\int_{|x-c|\ge R} k(x-c)(1+|x-c|)^{2\beta}
 \Delta(x)^{p-1}\,dx=o(Q(c)^{-\beta}).
$$
Here separation gives the uniform unit-interval estimate and $k$ decays rapidly. But $|c|\to\infty$ and $0<Q(c)\le J$, a contradiction. Thus the gaps are bounded above.

Choose an endpoint $c$ of the gap containing $y$. It now has bounded distance from $y$, so the comparison yields $W(y)\gtrsim Q(y)\Delta(y)^p$. The reverse bound follows from the disk estimate away from zeros and the local two-sided estimate near them. In summary,
$$
 |\varphi'(a)|^p\asymp Q(a),\qquad W(y)\asymp\Delta(y)^pQ(y),\qquad
 |\varphi(y)|\gtrsim\frac{\operatorname{dist}(y,Z)}{(1+|y|)^{2/p}}.
$$
Constants may depend on the fixed exponent and minimizer. No numerical separation constant is asserted.
