# Uniqueness of weighted point-evaluation extremizers under local perturbations

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A230

## Claim and relation to earlier work

Fix $p>0$ and $\alpha>-1$. Among complex entire functions of exponential type at most one with $F(0)=1$, consider
$$
 J(H)=\inf_F\int_{\mathbb R}|F(x)|^p |x|^\alpha e^{H(x)}\,dx .
$$
For any fixed $R>0$ we prove uniqueness and existence whenever $H$ is real, supported on $[-R,R]$ and sufficiently small in $C^2$. The allowed size can depend on $R,\alpha,p$. Every minimizer is real on the line and is even when $H$ is even. For each fixed smooth compactly supported direction $V$ the map $t\mapsto\log J(H+tV)$ has locally Lipschitz derivative near zero, after the smallness condition specified below. We also bound the effect of excess integral on local averages.

For $H=0,\alpha=0$ these questions include [Brevig, Chirre, Ortega-Cerda and Seip, Conjectures 9.4 and 9.5](https://arxiv.org/pdf/2210.13922#page=58). [Bondarenko, Ortega-Cerda and Seip](https://arxiv.org/pdf/2610.19132#page=3) announced the unweighted result. [Ortega-Cerda, Radchenko and Seip, Theorem 1.1](https://arxiv.org/pdf/2612.21879#page=2) now give a conformal proof. See also [Instanes on the circle problem](https://link.springer.com/article/10.1007/s13348-026-00516-z). The argument here uses periodic zero coordinates and a bound uniform in the degree. Uniqueness in finite dimensions by itself would not imply uniqueness in the limit.

## The periodic problem

For large integers $n$ use period $2\pi n$, put $d(x)=2n|\sin(x/(2n))|$ and periodically extend $H$ after placing its support inside the principal period. Write
$$
 E_H(T)=\int_{-\pi n}^{\pi n}|T(x)|^p d(x)^\alpha e^{H(x)}\,dx,\qquad
 T(x)=\sum_{j=-n}^n c_j e^{ijx/n},\quad T(0)=1 .
$$
A minimizer exists by compactness of sublevel sets in the finite-dimensional space. Taking the real part strictly lowers the objective unless $T$ is real on the line. With $y=\cot(x/(2n))$ the real choices correspond exactly to $T=(1+y^2)^{-n}P(y)$ with $P$ real monic of degree $2n$, by the half-angle formulas and dimensions. Apart from a constant the problem minimizes $\int |P|^p\,d\omega$ for
$$
 d\omega(y)=(1+y^2)^{-np-\alpha/2-1}\exp(H(x(y)))\,dy .
$$
Moving any pair of nonreal conjugate roots to their real part strictly lowers the integral.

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

Suppose a minimizer has a root $c$ of multiplicity $k\ge2$. Split two copies to $c\pm\delta$. For sufficiently small $\delta>0$ the differentiated objective is
$$
 -2p\delta\int\frac{|P_\delta(y)|^p}{(y-c)^2-\delta^2}\,d\omega(y).
$$
The moving roots are simple and the first weak derivatives are locally integrable. Equivalently translate the coordinates near these roots before differentiation. On $|y-c|\le B\delta$ rescale by $y=c+\delta u$ and apply the comparison with other cluster roots at zero. The remaining density, divided by its value at $c$, tends uniformly to one. The contribution outside is nonnegative inside the integral. This gives strict decrease from the unsplit objective, a contradiction. Hence every minimizer has ordered roots $0<a_1<\cdots<a_{2n}<2\pi n$.

## Diagonal Hessian at a stationary configuration

Write
$$
 \begin{aligned}
 T_{\boldsymbol a}(x)&=\prod_i\frac{\sin((a_i-x)/(2n))}{\sin(a_i/(2n))},\quad
 f(\boldsymbol a,H)=\log E_H(T_{\boldsymbol a}),\\
 b_i(x)&=\frac p{2n}\left(\cot\frac{a_i-x}{2n}-\cot\frac{a_i}{2n}\right).
 \end{aligned}
$$
Let expectation refer to the normalized integrand. In the open ordered region $f$ is twice continuously differentiable in root coordinates. In a small neighborhood of each root translate by $a_i$ with a smooth cutoff. This leaves a fixed singular factor $|u|^p$ times a twice continuously differentiable function. Exponent derivatives add only logarithms. Near the marked point the root factors are nonzero. Thus $f_i=\mathbb E b_i$ and $f_{ij}=\operatorname{Cov}(b_i,b_j)$ for $i\ne j$. The mixed derivatives involve two distinct, integrable first-order singularities. With $y_i=\cot(a_i/(2n))$ one has
$$
 b_i=\frac p{2n}\frac{1+y_i^2}{y-y_i}.
$$
For distinct indices $b_i b_j$ is a linear combination of $b_i,b_j$. At stationarity every off-diagonal entry vanishes.

Translate all the roots and the integration variable simultaneously. The numerator factors of $T$ remain unchanged, the normalizing factors cancel in expectation and the constant cotangent in $b_i$ contributes $p/d(a_i)^2$. As
$$
 b_i(x)\frac{\cot(x/(2n))-\cot(a_i/(2n))}{2n}=\frac p{d(a_i)^2},
$$
stationarity gives
$$
 f_{ii}=\sum_j f_{ij}=\frac{(1+\alpha)p}{d(a_i)^2}+\mathbb E[b_i H'] .
$$
When $\alpha<0$ use the distributional derivative of the weight in the numerator only. The denominator derivative multiplies zero. Near the marked point $b_i(x)=O(x)$, so the integration by parts boundary terms are $O(|x|^{1+\alpha})$ and the resulting integral is absolutely convergent. The simultaneous translation fixes the other singularities. This avoids a separate square integral of $b_i$, which may diverge.

For $U$ supported in $[-R,R]$ and periodically extended, one has at a stationary point
$$
 |\mathbb E[b_i U]|=|\mathbb E[b_i(U-U(a_i))]|
 \le C_R\|U\|_{C^1}p/d(a_i)^2.
$$
Indeed $|b_i|=p d(x)/(d(a_i)d(x-a_i))$. If the difference is nonzero, the smaller of $d(x),d(a_i)$ is at most $R$ and the larger is at most $R+d(x-a_i)$. The difference is bounded by $C\|U\|_{C^1}\min(1,d(x-a_i))$. The constant is independent of $n$ and $p$.

In particular require $C_R\|H\|_{C^2}<(1+\alpha)/4$. In any fixed additional direction $V$ of support radius $R'$ we may take $|t|$ small enough that $C_{R'}|t|\|V\|_{C^2}<(1+\alpha)/4$. The two estimates add, even when $R'>R$. At every stationary point for $H+tV$,
$$
 f_{ii}\ge\frac{(1+\alpha)p}{2d(a_i)^2}.
$$

## Continuation without boundary loss

Fix $n$ and the target exponent. Vary the exponent between the target and 2 and multiply the entire perturbation $H+tV$ by a parameter between zero and one. We show that the ordered stationary points stay in a compact subset of the open region.

First remove the root normalizations in the expectation. The resulting denominator extends continuously and positively to the closed configuration simplex even with collisions, so it has a positive minimum. If a root approaches the marked point at circular distance $\epsilon$, the equation for this root requires
$$
 \mathbb E\cot((a_i-x)/(2n))=\cot(a_i/(2n)).
$$
Choose $0<\beta<\min(1,p,2)$ with $p$ the target. After reflection if needed, the left side has modulus at most a constant times
$$
 1+\int_{|x|\le c}|x|^\alpha |x-\epsilon|^{\beta-1}\,dx
 =O(1+|\log\epsilon|+\epsilon^{\alpha+\beta})=o(\epsilon^{-1}).
$$
Split at $2\epsilon$ to see the bound. The right side has order $\epsilon^{-1}$, a contradiction.

If roots collide, take convergent subsequences in the $y$ coordinates. Select the whole cluster tending to one point and write its extreme coordinates as $c\pm\delta$. The stationary equations for these two coordinates, divided by the constant numerators of their kernels and subtracted, give
$$
 \int\frac{|P(y)|^p}{(y-c)^2-\delta^2}\,d\omega(y)=0 .
$$
Here the density and exponent may vary along the sequence. Rescale by $\delta$ and pass to a subsequence of all relative positions. Other factors have positive smooth limits near the cluster, so the real-root comparison contradicts the zero integral.

At each stationary point the positive diagonal Hessian gives a unique local continuation by the implicit function theorem. Compactness now makes the number finite and locally constant. At exponent 2 and zero perturbation the monic problem is strictly convex quadratic. Simple roots give invertible root-to-coefficient coordinates by the Vandermonde determinant. Thus there is just one stationary point there and throughout the rectangle. It must be the minimizer. The same finite-dimensional proof applies to circle polynomials of any degree $m$ normalized at 1. Multiply by $e^{-imx/(2n)}$ before taking the real part. The shifted frequencies are symmetric even for odd $m$. On $0<x<2\pi n$ the substitution gives $(1+y^2)^{-m/2}$ times a monic degree-$m$ polynomial. The modulus is periodic and the root formulas are unchanged.

## Uniform control of the minimum

Keep the target $p$ fixed and let $h_n(t)$ be the logarithm of the minimum with weight $H+tV$. Differentiation along the stationary branch gives
$$
 h_n'=\mathbb E V,\qquad
 h_n''=\operatorname{Var}(V)-\sum_i\frac{(\mathbb E[b_i V])^2}{f_{ii}}.
$$
For $l=\lfloor n/k\rfloor$ and an integer $k$ with $kp>\alpha+1$, the trial polynomial
$$
 \left(\frac{\sin((2l+1)x/(2n))}{(2l+1)\sin(x/(2n))}\right)^k
$$
is bounded by $C_k(1+|x|)^{-k}$ on the principal period. Thus the minima are uniformly bounded above. Here $d(x)\asymp |x|$ on that period.

For any such bandlimited periodic polynomial let $M=\max |T(x)|(1+d(x))^{\alpha/p}$. Convolve on the line with a Schwartz kernel whose Fourier transform is smooth, compactly supported and equal to one on $[-1,1]$ in angular frequency. It reproduces $T$. The ratio $(1+d(x))/(1+d(y))$ and its reciprocal are bounded by $1+|x-y|$ by the chord triangle inequality. Differentiating the kernel gives
$$
 |T^{(j)}(x)|\le C_j M(1+d(x))^{-\alpha/p}.
$$
At a maximizer of the weighted modulus the first derivative bound gives an interval of fixed length on which the modulus is at least half its central value. The integral of $d^\alpha$ there is bounded below by a constant times the central $(1+d)^\alpha$, also near zero since $\alpha>-1$. Consequently $M^p\le C\int_{-\pi n}^{\pi n}|T|^p d^\alpha$. For the minimizing $T$ this bounds the first two derivatives at zero and keeps the minimum away from zero. By the product,
$$
 \sum_i d(a_i)^{-2}=-(\log|T|)''(0)=T'(0)^2-T''(0)\le C .
$$
The bounds for $f_{ii}$ and $\mathbb E[b_i V]$ therefore give $|h_n''(t)|\le C$ on the chosen interval, independently of the degree.

## Passing to the real line

We prove $\exp h_n(t)\to J(H+tV)$. The periodic extensions of the minimizers have uniform polynomial growth on the line by the bound on $M$ and $d(x)\le|x|$. Choose the reproducing kernel supported in frequency in $[-1-\eta,1+\eta]$. Integration by parts in Fourier inversion and convolution bound the extensions by
$$
 C_\eta(1+|z|)^{N_\eta}e^{(1+\eta)|\Im z|}.
$$
Normal limits are normalized and of type at most one since $\eta>0$ is arbitrary. Fatou's lemma on expanding periods gives the lower limit inequality.

For the reverse inequality take any admissible $F$ of finite integral. It has polynomial growth on the line. Indeed choose $j$ with $jp>|\alpha|+1$ and multiply separately by the $j$th powers of $\operatorname{sinc} x$ and $\operatorname{sinc}(x-\pi/2)$, where $\operatorname{sinc} x=\sin x/x$. Both products have finite unweighted power integral and hence are bounded by the Plancherel-Polya estimate. At least one numerator has modulus at least $1/\sqrt2$. Thus $|F(x)|\le C(1+|x|)^j$. Choose $k$ with $k-j>1$ and $(k-j)p>\alpha+1$, and set
$$
 F_\delta(x)=F((1-\delta)x)\operatorname{sinc}(\delta x/k)^k .
$$
This has type at most one and decays as $O_\delta((1+|x|)^{j-k})$. Periodize with period $2\pi n$. The coefficients are proportional to its Fourier transform at $l/n$, hence vanish for $|l|>n$ by the Paley-Wiener theorem. Normalize at zero, where the periodization tends to one. Summing the translated decay bounds on the principal period gives the same polynomial bound uniformly in $n$. Dominated convergence gives the objective of $F_\delta$. Now let $\delta\downarrow0$, changing variables to $(1-\delta)x$ to dominate by a constant times the original weighted density. This proves the asserted convergence and existence.

## Local uniqueness and a stability estimate

Uniform bounds on $h_n'$ and $h_n''$ give a locally uniformly convergent subsequence of the derivatives. The limiting primitive is fixed, so $h(t)=\log J(H+tV)$ is differentiable with locally Lipschitz derivative. For any minimizer $F$ at zero, let $\mu_F$ be the probability measure proportional to $|F|^p |x|^\alpha e^H\,dx$. We have
$$
 h(t)\le h(0)+\log\int e^{tV}\,d\mu_F,
$$
with equality at zero. Taking derivatives gives $h'(0)=\int V\,d\mu_F$. The initial smallness condition on $H$ left room for every compactly supported smooth direction, with a possibly different interval of $t$. Thus all minimizing densities agree. Entire reflection and taking real parts show every minimizer is real on the real axis. They are positive near zero, so the identity theorem gives uniqueness. For even $H$, reflection of the variable gives evenness.

For a general normalized competitor $G$ put $\epsilon=\log(E_H(G)/J(H))$ with the line integral now used for $E_H$. The same test inequality has an additional $\epsilon$ on the right. The second derivative of the log moment generating function is bounded by $\|V\|_\infty^2$. Using both signs of $t$ and the Lipschitz bound for $h'$ gives
$$
 \left|\int V\,d(\mu_G-\mu_F)\right|\le \epsilon/|t|+C_V|t|.
$$
Take $|t|=\sqrt\epsilon$ for small positive $\epsilon$. The resulting square-root bound is uniform on bounded $C^2$ sets of directions with a fixed support radius. It controls these test integrals without assuming convexity of the power.

## Frequency balls

For $H=0$ take $\alpha=d-1$ with integer $d\ge1$. In the unit Euclidean frequency ball problem with angular frequencies, polar coordinates reduce the lower bound to the one-dimensional problem on lines through zero. For the even solution $f$ define $F(z)=f(\sqrt{z\cdot z})$ using its even series. The function $f$ is bounded on the real axis by unweighted integrability away from zero and continuity near zero. Since $|\Im\sqrt{z\cdot z}|\le|\Im z|$, Bernstein growth and the Paley-Wiener-Schwartz theorem give the required spectral support. This radial extension attains equality. Every minimizer therefore agrees with it on almost every line by the proved uniqueness and hence everywhere by continuity.

For the unweighted multivariate $L^1$ case, [companion note PC-ESP-01-A220](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A220/paper.md) gives another argument and treats perturbation of the spectral set. The weight perturbations above concern the physical variable.
