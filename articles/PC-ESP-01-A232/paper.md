# The optimal linear point-evaluation bound and a weighted entropy inequality

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A232

## The optimal linear coefficient

For bandwidth $\pi$ write $\mathcal C_p$ for the reciprocal of the least $p$th power integral among entire functions of exponential type at most $\pi$ with value 1 at zero. The question in [Brevig, Chirre, Ortega-Cerda and Seip, Conjecture 9.2](https://arxiv.org/pdf/2210.13922#page=56) asks for some $A>0$ with
$$
 \mathcal C_p\ge\frac p2(1+A(2-p)),\qquad 1\le p\le2 .
$$
We give a computer-assisted proof that the largest possible $A$ is $\gamma-1/2$, where $\gamma$ is Euler's constant. In fact, with $h=2-p$ we obtain
$$
 \boxed{\displaystyle
 \frac{2\mathcal C_p}{p}\ge\frac{1+(\gamma-1/2)h}{1-h^2/400}.}
$$
The trial family and the precise choice of its parameter were suggested by the authors of that conjecture. [Ortega-Cerda, Radchenko and Seip, Theorem 1.2](https://arxiv.org/pdf/2612.21879#page=2) prove continuous differentiability and strict negativity of the derivative of $\mathcal C_p/p$. Their result already gives the existence of a positive linear coefficient by compactness and the endpoint derivative. The issue addressed here is optimality of the coefficient. The second part of this paper gives a separate weighted theorem and does not depend on the finite computation.

## Endpoint slope

Let $J(p)=1/\mathcal C_p$, $B(p)=2/(pJ(p))$. At 2 the normalized minimizer is $\sin(\pi x)/(\pi x)$ by Hilbert space reproduction, so $J(2)=B(2)=1$. The derivative of the objective for this fixed trial equals $J'(2)$ because the two differentiable functions agree at 2 and the trial dominates $J$ on both sides. The trial objective is
$$
 M(q)=\frac2\pi\int_0^\infty|\sin t/t|^q\,dt,\qquad q>1.
$$
Periodizing the full-line integral with $\sum_{j\in\mathbb Z}(t+j\pi)^{-2}=\csc^2 t$ yields
$$
 \frac2\pi\int_0^\infty(\sin t/t)^2\log|\sin t|\,dt
 =\frac1\pi\int_0^\pi\log\sin t\,dt=-\log 2 .
$$
For $-1<s<1$ the Laplace representation of $t^{s-2}$ and $2\sin^2 t=1-\cos(2t)$ give
$$
 \frac2\pi\int_0^\infty(\sin t/t)^2t^s\,dt
 =\frac1{\pi\Gamma(2-s)}\int_0^\infty\frac{4u^{-s}}{u^2+4}\,du
 =\frac{2^{-s}}{\Gamma(2-s)\cos(\pi s/2)}.
$$
Small perturbations of the powers provide integrable majorants for differentiation. With [the digamma value at 2](https://dlmf.nist.gov/5.4#ii) this gives $J'(2)=\gamma-1$ and $-B'(2)=\gamma-1/2$. Any admissible $A$ is at most this last number.

## The Gamma trial integral

Set $r=2/p$, $b=(1+r)/2$, $D_b=\Gamma(b)^2$ and take the [family in Section 7.1 of Brevig et al.](https://arxiv.org/pdf/2210.13922#page=40)
$$
 g_b(z)=\frac{D_b}{\Gamma(b-z)\Gamma(b+z)},\qquad
 A_0(p)=\int_{\mathbb R}|g_b(x)|^p\,dx .
$$
The function is entire and even with value 1 at zero. Reflection of the Gamma function gives
$$
 g_b(z)=\frac{D_b}{\pi}\sin(\pi(b-z))\frac{\Gamma(1-b+z)}{\Gamma(b+z)}.
$$
By the [Gamma ratio asymptotic](https://dlmf.nist.gov/5.11#iii) in the closed right half-plane the ratio is $O(|z|^{-r})$ there at infinity. Thus the type is at most $\pi$ and $rp=2$ gives integrability. Write
$$
 Q(p)=\tfrac p2(1+(\gamma-1/2)(2-p)) A_0(p)-1 .
$$
The analyticity shown below, $A_0(2)=J(2)$ and $A_0\ge J$ on both sides of 2 imply $A_0'(2)=J'(2)$. Hence $Q(2)=Q'(2)=0$ exactly. We will bound $Q(p)/(2-p)^2$ by $-1/400$ including its removable limit. Since $J\le A_0$, this proves the displayed result.

For $0\le s\le1$ put
$$
 \begin{aligned}
 f_p(t)&=\left(\frac{\Gamma(t)}{\Gamma(t+r)}\right)^p,\qquad
 R_p(u)=\sum_{j\ge0}f_p(j+1+u),\\
 D(p,s)&=2b\left(\frac{D_b b}{\Gamma(b(2-s))\Gamma(1+bs)}\right)^p\\
 &\quad+\left(D_b\frac{\sin(\pi s/2)}{\pi s}\right)^p
 \left(R_p(s/2)+R_p(1-s/2)\right).
 \end{aligned}
$$
Then $A_0(p)=\int_0^1 s^p D(p,s)\,ds$. On the central half-gap take $x=b(1-s)$ and use $\Gamma(1+bs)=bs\Gamma(bs)$. On each exterior interval take $x=b+j+u$, $0<u<1$, split at $1/2$ and map both halves to the unit interval. The factor 2 from evenness cancels their factor $1/2$. This proves the identity and leaves no fractional-power endpoint in the function to be interpolated in $s$.

## Uniform complex bounds for the two interpolations

Use the ellipse of parameter 2 in each normalized coordinate $2s-1$ or $2p-3$. Thus $|s-1/2|\le5/8$ or $|p-3/2|\le5/8$. We need one complex variable at a time with the other in its real interval. Powers use the analytic logarithms agreeing with real logarithms at positive arguments. We verify the deliberately loose bound $10^{20}$ for $D$ on the $s$ ellipse and for $Q$ on the $p$ ellipse.

In both cases $|p|\le17/8$, $|r|<2.3$, $\Re r>0$, $|b-1|<0.65$, $|b|<1.65$. For complex $p$ the disk for $1/p$ has center $96/119$ and radius $40/119$, which gives these estimates. The three Gamma arguments $b,b(2-s),1+bs$ have real part at least $0.8$ and distances from 1 at most $0.65,2.3,1.7$, respectively. The digamma series
$$
 \psi(z)+\gamma=(z-1)\sum_{j\ge0}\frac1{(j+1)(j+z)}
$$
integrated along the segment from 1 gives $|\log\Gamma(z)|\le |z-1|+1.1|z-1|^2$ there, since $\sum_{j\ge0}1/(0.8(j+1)^2)<2.1$. Also $|\log b|<1.2$ by the power series at 1. These bounds give less than $10^{17}$ for the central term.

For the tails let $z=j+1+u$. In the two uses of $R_p$, $\Re z\ge j+15/16$. The [digamma integral](https://dlmf.nist.gov/5.9#ii) gives $|\psi(z)-\log z|\le1/\Re z$ by bounding $1/(1-e^{-t})-1/t$ between 0 and 1. Integration from $z$ to $z+r$ along the straight segment gives
$$
 |p(\log\Gamma(z+r)-\log\Gamma(z))-2\log z|
 \le\frac{2+|r|}{\Re z}.
$$
Consequently $|R_p(u)|\le\sum_{j\ge0} e^5/(j+15/16)^2<500$ with locally uniform convergence. For complex $p$ the sine quotient is real between $1/\pi$ and $1/2$. For complex $s$ it has no zeros on the ellipse, with the value at zero filled in, and its modulus is bounded by $e^{\pi|\Im s|/2}/2$ using the cosine integral. These estimates bound the exterior term by $10^9$. The integral defining $A_0$ is analytic on the $p$ ellipse by local uniform domination, since $\Re p\ge7/8$. Including the scalar prefactor gives the stated bound on $Q$.

## Certifying the infinite sums

At real nodes compute the first $M=192$ summands of $R_p(u)$ from the first Gamma ratio by the multiplier $(t/(t+r))^p$. We specify the remaining error since asymptotic equivalence by itself would be insufficient for this step. Put $L=16$, $D_0(t)=t^2 f_p(t)$. The Gamma recurrence gives, at $v=1/t$,
$$
 \log D_0(t)-\log D_0(t+1)=d(v)=p\log(1+rv)-2\log(1+v).
$$
Take $P(v)=\sum_{k=1}^L a_kv^k$ so that $P(v)-P(v/(1+v))$ agrees with $d(v)$ through degree $L+1$. Both linear terms vanish. At degree $n=2,\ldots,L+1$ the new coefficient $a_{n-1}$ has multiplier $n-1$. The earlier terms contribute
$$
 -\sum_{i=1}^{n-2}(-1)^{n-i}\binom{n-1}{i-1}a_i.
$$
The script checks $\sum|a_k|7^{-k}<1$. On $|v|=1/8$ both arguments of $P$ have modulus at most $1/7$ and $|d(v)|<2$ by the logarithm series. Hence the difference residual is bounded by 4 there. Cauchy's estimate gives an error at $t\ge M$ of at most $4(8/t)^{L+2}/(1-8/M)$. Telescope to infinity using $D_0(t)\to1$ and the integral test. With
$$
 a=\frac{4\cdot8^{L+2}}{1-8/M}\left(\frac1M+\frac1{L+1}\right)
$$
we have $|\log D_0(t)-P(1/t)|\le a t^{-L-1}<1$. Exponentiation thus costs at most $9a t^{-L-1}$ since $|P|\le1$. Also $|e^P|<3$ on the same circle. If $h_j=[v^j]e^{P(v)}$, compute $h_0=1$ and $jh_j=\sum_{i=1}^j i a_i h_{j-i}$. The tail of $R_p$ starting at $j=M$ is enclosed by
$$
 \sum_{k=0}^L h_k\zeta(k+2,M+1+u)\ \pm\
 \left(9a+\frac{3\cdot8^{L+1}}{1-8/M}\right)
 \left(\frac1M+\frac1{L+2}\right)M^{-L-2}.
$$
Here $\zeta(s,q)$ denotes the Hurwitz zeta function. This radius is obtained by summing the bound for the normalized ratio after division by $t^2$. It is checked to be below $10^{-20}$ for each of the two sums.

## Interpolation, endpoint cancellation and a sign test

Use $N=156$ nodes in each variable. For an analytic function bounded by $H_0=10^{20}$ on the indicated ellipse, the coefficient of $T_k$ for $k\ge1$ has modulus at most $2H_0\,2^{-k}$ by Laurent expansion. With $\theta_j=(2j+1)\pi/(2N)$ and $j=0,\ldots,N-1$, sample at $\cos\theta_j$. On these nodes every $T_k$ for $k\ge N$ either vanishes or agrees with a lower mode up to sign, by reducing and reflecting the frequency modulo $2N$. Consequently the interpolation error on the real interval is at most $8H_0\,2^{-N}$, twice the absolute tail.

For $s_j=(1+\cos\theta_j)/2$ write $m_k=\int_0^1 s^p T_k(2s-1)\,ds$. Compute these moments by the integer Chebyshev recurrence in powers of $s$ and the integrals $1/(p+l+1)$. The quadrature weights
$$
 w_j=\frac1N\left(m_0+2\sum_{k=1}^{N-1}m_k\cos(k\theta_j)\right)
$$
integrate the interpolant exactly by discrete cosine orthogonality. Widen the resulting interval for $A_0$ by $8H_0\,2^{-N}$ since the weight has integral at most one.

For $p_j=(3+\cos\theta_j)/2$ enclose the actual nonconstant Chebyshev coefficients $c_k$ of $Q((3+x)/2)$ for $1\le k<N$ by
$$
 \frac2N\sum_{j=0}^{N-1} Q(p_j)\cos(k\theta_j)\ \pm\ 4H_0\,2^{-N}.
$$
The error is the absolute tail, since each aliased mode has multiplier of absolute value at most one in a nonconstant coefficient. To avoid dividing a rounding error by a small number use the exact contact at $p=2$. Subtract the constant and tangent of every Chebyshev term at $x=1$. With $h=2-p$ the resulting functions are
$$
 R_k(h)=\frac{T_k(1-2h)-1+2k^2h}{h^2},\qquad k\ge2.
$$
The Chebyshev series can be differentiated twice on the real interval by the coefficient decay and Markov's inequality. Thus $Q(p)/h^2=\sum_{k\ge2}c_k R_k(h)$. Applying Markov's inequality twice and using Taylor's formula gives $\|R_k\|_\infty\le2k^4$ on $[0,1]$.

Take $K=16$. If $\sum_{k=2}^K c_k R_k(h)=\sum_{j=0}^{K-2} u_jh^j$, its Bernstein coefficients at degree $d=K-2$ are
$$
 v_i=\sum_{j=0}^i u_j\frac{\binom{i}{j}}{\binom{d}{j}},\qquad 0\le i\le d .
$$
This follows by expanding the Bernstein basis, which is nonnegative and sums to one. The remaining uniform error is bounded by
$$
 2\sum_{k=K+1}^{N-1}k^4 |c_k|+12H_0 N^4 2^{-N},
$$
since the ratio of successive terms $k^4 2^{-k}$ is less than $2/3$ from $N$ onward. In the supplied certificate every $v_i$ is below $-251/100000$ and the remaining bound is less than $10^{-9}$. These strict inequalities imply the claimed bound even at the removable endpoint.

## Reproducing the finite proof

In an isolated Python 3.11 environment install the exact requirement in the code directory and run

```
python -m pip install -r requirements.txt
python -B gamma-bound.py
python -B gamma-bound.py --refine
```

The program uses [Arb real balls through python-flint](https://python-flint.readthedocs.io/en/latest/arb.html) version 0.9.0 for arithmetic, Gamma, zeta, trigonometric functions and Euler's constant. No decimal input approximating the unknown coefficient is needed. The integer polynomials are exact. Node and moment precision is 640 bits and the remaining arithmetic uses 136 bits. In the second mode $(N,M,L,K)=(176,128,20,18)$, the precisions are 760 and 180 bits, and the summand multiplier is computed by exponentiating a difference of logarithms. Both modes verify the same inequalities. They share the analytic bounds and arithmetic library. Only one successful mode is required for the certificate.

## A separate comparison for real power weights

We include the first variation and mapping argument from [companion note PC-ESP-01-A233](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A233/paper.md) and the reflection comparison used in [companion note PC-ESP-01-A231](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A231/paper.md). We prove strict decrease of the weighted ratio by bounding its logarithmic derivative away from zero at each fixed exponent. The real dimension parameter below may be less than one.

For the unweighted case, [Brevig, Chirre, Ortega-Cerda and Seip](https://arxiv.org/pdf/2210.13922#page=4) establish real zeros and local count bounds. [Ortega-Cerda, Radchenko and Seip, Theorems 1.1 and 1.2](https://arxiv.org/pdf/2612.21879#page=2) prove uniqueness, evenness and the derivative inequality by conformal methods. Their work also proves simplicity for all positive exponents. We make no claim of priority for these conclusions or for use of a conformal map. The reflection in Sections 5.2 and 5.3 of [Ortega-Cerda, Radchenko and Seip](https://arxiv.org/pdf/2612.21879#page=13) includes a regularized angular integral and the paired derivative comparison in the unweighted problem. We use the corresponding geometry with a rotated coordinate and spell out the weighted estimates.

## Power weights and type

Fix $m>0$ and $p>0$. Write $\alpha=m-1$ and define
$$
 J=J_m(p)=\inf_{F(0)=1,\ \operatorname{type}(F)\le\pi}
   \int_{\mathbb R}|x|^{m-1}|F(x)|^p\,dx,\qquad
 \mathcal C_{p,m}=1/J .
$$
The competitors are complex entire functions. Write $F$ for a minimizer, $V=|F|^p$ and $W(x)=|x|^\alpha V(x)$. We first establish existence, simplicity of the zeros and the first variation without assuming symmetry or separation.

Choose a positive integer $k$ with $kp>|\alpha|+2$ and $0<\epsilon<1/10$. For any competitor of finite integral $E$, the functions $F(z)\operatorname{sinc}(\epsilon(z-j))^k$, $j\in\mathbb Z$, have finite unweighted power integral and type at most $\pi+k\epsilon$. Here $\operatorname{sinc} z=\sin z/z$. The [fixed-type point bound](https://arxiv.org/pdf/2210.13922#page=1) and Bernstein growth estimate bound their $p$th powers at $x+iy$ by
$$
 C e^{p(\pi+k\epsilon)|y|}
 \int_{\mathbb R}|F(t)|^p(1+|t-j|)^{-kp}\,dt .
$$
On $|z-j|\le4$ the sinc factor is bounded below in modulus. Put $M_j=\max_{|z-j|\le4}|F(z)|$. Comparing polynomial weights and summing gives
$$
 \sum_{j\in\mathbb Z}(1+|j|)^\alpha M_j^p
 \le C_\epsilon\int(1+|t|)^\alpha |F(t)|^p\,dt\le C'_\epsilon E .
$$
For $\alpha\le0$ the last comparison is immediate. For $\alpha>0$ the unweighted integral is finite by continuity and the tail bound from the weight. The unweighted point bound permits absorption of its contribution on a sufficiently short interval about zero, and elsewhere the weight is bounded below. On the whole vertical strip $|\Re z-j|\le1/2$ the sinc factor also has a positive lower bound by compactness and exponential growth. Hence
$$
 |F(z)|^p\le C_\epsilon E(1+|\Re z|)^{-\alpha}e^{p(\pi+k\epsilon)|\Im z|}.
$$
A high power of a narrow sinc is a competitor. Normal families and Fatou now give a minimizer, with type bounded by letting $\epsilon\downarrow0$. Dilation by a factor $s>1$ reduces the objective by the factor $s^{-m}$, so the type is exactly $\pi$. Taking real parts via reflection gives reality on the line. A nonreal conjugate pair would allow us to replace $|1-x/z_0|^2$ in the real factorization by $(1-x\Re(1/z_0))^2$ while preserving type and normalization and strictly decreasing the objective. Thus all zeros are real.

## Simplicity without a separation hypothesis

Suppose $a$ is a root of multiplicity $k\ge2$. Set $\lambda=kp$ and write $W(a+t)=c|t|^\lambda(1+O(t))$ with $c>0$. Compare with
$$
 F_\epsilon(z)=F(z)\frac{1-\epsilon^2/(z-a)^2}{1-\epsilon^2/a^2},\qquad 0<\epsilon<|a|/2.
$$
For $\lambda>1$ the change in the objective divided by $p\epsilon^2$ tends to $J/a^2-\int W(x)/(x-a)^2\,dx$. The inner region $|x-a|\le2\epsilon$ costs $O(\epsilon^{1+\lambda})$ since $\lambda-2p\ge0$, and elsewhere $CW(1+|x-a|^{-2})$ dominates the quotient. Moving one zero by the normalized factor $(1-h/(z-a))/(1+h/a)$ gives $\int W(x)/(x-a)\,dx=-J/a$ by the analogous first derivative estimate. Strict Cauchy-Schwarz makes the limit negative.

For $\lambda=1$ the annulus $2\epsilon<|x-a|<r$ with fixed small $r$ gives $-2cp\epsilon^2\log(1/\epsilon)+O(\epsilon^2)$ by Taylor expansion. Its quadratic remainder is controlled by $\epsilon^4\int_{2\epsilon}^r t^{-3}dt$. The other regions and normalization cost $O(\epsilon^2)$.

For $0<\lambda<1$ rescale by $x-a=\epsilon u$. The change divided by $c\epsilon^{1+\lambda}$ tends to
$$
 \int_{\mathbb R}|u|^\lambda(|1-u^{-2}|^p-1)\,du
 =\mathrm B(\tau-p,p+1)+\mathrm B(-\tau,p+1),\qquad \tau=(1+\lambda)/2 .
$$
Indeed the rescaled integrand is bounded at zero and dominated by $C|u|^{\lambda-2}$ at infinity, while the exterior of a fixed neighborhood and normalization cost $O(\epsilon^2)$. Substitution by $u^2$ inside the unit interval gives the first beta term minus $1/\tau$. Substitution by $u^{-2}$ outside and integration by parts give $1/\tau-(p/\tau)\mathrm B(1-\tau,p)$. The second beta term in the display denotes the Gamma quotient. Its ratio to the first is $-\sin(\pi(\tau-p))/\sin(\pi\tau)<-1$ by reflection and $1/2\le\tau-p<\tau<1$. In each case the objective decreases, proving simplicity.

## A complex first variation

In $I_j=[j-1/2,j+1/2]$ let $N_j$ count zeros. Divide $F$ on the disk $|z-j|<4$ by their finite Blaschke product. Each factor has modulus at most $4/(16-1/4)<1/2$ on $I_j$, so $\max_{I_j}|F|\le2^{-N_j}M_j$. Hadamard factorization gives $(\log|F|)''=-\sum_a(x-a)^{-2}$ between zeros. Hence on each such segment $V$ first increases and then decreases, possibly with one part empty. It is locally absolutely continuous at the zeros. Thus
$$
 \int_{I_j}|V'|\le2(N_j+1)2^{-pN_j}M_j^p\le C_p M_j^p .
$$
The weighted sum bound and Cauchy estimates imply $\int |x|^\alpha(|V'|+|F'|^p)\,dx<\infty$. At zero use $F(0)=1$ and $\alpha>-1$.

For $\Im z>0$ put
$$
 R(z)=F'(z)/F(z),\qquad C(z)=\int\frac{W(x)}{x-z}\,dx,\quad S(z)=J/z+C(z),\quad U(z)=z^2S(z).
$$
Vary $F$ by $h_z(x)=x(F'(x)-R(z)F(x))/(x-z)$ and by $i h_z$. Both have a removable pole, vanish at zero and preserve type. They have finite weighted power integral. For $p\le1$ the estimate $||1+u|^p-1|\le C_p|u|$ follows by splitting at $|u|=1/2$. Thus the difference quotients are dominated by $C_z|x|^\alpha(|V'|+V)$ using real values of $F,F'$ on the line. For $p>1$ one can add $C_p|x|^\alpha |h_z|^p$. The two real variations give
$$
 0=\int\frac{x}{x-z}\left(|x|^\alpha V'(x)-pR(z) W(x)\right)\,dx .
$$
Integrate by parts, using $x|x|^\alpha\to0$ at zero and a smooth cutoff at large radius, where the error tends to zero by integrability of $W$. This gives $z C'-\alpha C=pR z S$, or
$$
 S'-(pR+(m-1)/z)S=-mJ/z^2,\qquad
 \Im U(z)=(\Im z)\int\frac{x^2 W(x)}{|x-z|^2}\,dx>0 .
$$
The second identity follows directly by combining the kernels before taking imaginary parts. Let $g=\log F$ on the upper half-plane, with limit zero at the origin. With arguments of $U,z$ in $(0,\pi)$ put
$$
 \omega=\frac{m\pi}2+i\log\pi-i\big(\log U-(m+1)\log z-pg\big)=\xi+i\eta .
$$
Then $\omega'=imJ/U$ has positive real part. Integrating over segments in the half-plane proves univalence.

## The upper end and both real tails

Let $P=\pi p$. Locally uniformly in the upper half-plane as $Y\to\infty$,
$$
 R(Yz)\to-i\pi,\qquad U(Yz)\to imJ/P,\qquad \omega'(Yz)\to P .
$$
For the first limit choose an integer $l\ge\max(0,-\alpha/p)$. The strip estimate shows that
$$
 A+(\pi+k\epsilon)\Im z-\log|F(z)/(z+i)^l|
$$
is positive harmonic for sufficiently large $A$. In the Herglotz representation, evaluate at $Yz$ and divide by $Y$. The Poisson part tends locally uniformly to zero by domination of the rescaled kernel by $C_K/(1+t^2)$ for $z$ in a compact set $K$. Only the linear term survives. Thus $Y^{-1}\log|F(Yz)|\to\sigma\Im z$ with $\sigma\le\pi$ by arbitrariness of $\epsilon$. Discarding the nonnegative Poisson part gives $|F(z)|\le C|z+i|^l e^{\sigma\Im z}$. Real symmetry and exact type force $\sigma=\pi$. Interior convergence of harmonic derivatives gives the stated limit for $R$. Dominated convergence gives $Y^2S'(Yz)\to0$, since the two leading kernels cancel. The differential identity gives the other two limits. In particular $g(iY)/Y\to\pi$ and $\omega((s+i)Y)=P(s+i)Y+o(Y)$ uniformly for bounded real $s$, by integration of the derivatives.

Both real rays contain infinitely many roots. Indeed
$$
 -\Im R(x+iy)=\sum_a\frac{y}{(x-a)^2+y^2}
$$
by the real Hadamard product. If only finitely many roots were positive, compare $x=Y$ and $x=0$ at $y=Y$. Positive roots contribute $o(1)$. For $a\le0$ the ratio of the first contribution to the second is $(a^2+Y^2)/((Y-a)^2+Y^2)<1$. Jensen's count $O(1+T)$ in radius $T$ bounds the second sum over $|a|>LY$ by $O(1/L)$ by dyadic subdivision. Choose fixed $L$ making it smaller than $\pi/4$. For $-LY\le a\le0$ the ratio is bounded by a fixed number below one. This contradicts the common limit $\pi$. Reflect for the other ray. On every horizontal line integration of $-\Im R$ now makes $-\Im g$ range from negative to positive infinity. Indeed each positive root contributes at least $\pi/2$ on the right ray and each negative root does likewise to the left. The other arguments in $\xi$ are bounded, so $\xi$ has the same range.

## Boundary identification

Write $c_n=(m+1)\pi/2+nP$ for $n\ge0$, and $b=\min(P/2,\pi/2)$. We show that $\omega$ maps the upper half-plane onto a symmetric domain with every vertical section extending to positive infinity. Its finite lower boundary on the positive side is
$$
 \begin{aligned}
 \xi&=c_n+r,\qquad \eta=\log\cos r,\\
 -\pi/2&<r\le b\quad(n=0),\qquad
 -b\le r\le b\quad(n\ge1),
 \end{aligned}
$$
excluding endpoints with zero cosine. Reflect this graph in $\xi=0$ for the negative side. All remaining vertical lines have lower end at negative infinity.

On the positive real interval after $n$ zeros, $\Im g=-n\pi$ and $\Im S=\pi W$ from above by local Holder continuity away from zero. In the open interval this gives
$$
 -\pi/2<r=\xi-c_n<\pi/2,\qquad
 \eta=\log\cos r,\qquad
 \Re S=-\pi W\tan r,\qquad
 \frac{d\xi}{dx}=\frac{mJ\pi x^2 W}{|U|^2}>0 .
$$
On the negative ray the sign of $\Im g$ reverses and $\arg z=\pi$, giving the reflected arcs without any assumption of evenness. To locate their ends put $L=S/(z^{m-1}e^{pg})$, so $L'=-mJ/(z^{m+1}e^{pg})$. At a simple root $a$, $L'$ is a nonzero constant times $(z-a)^{-p}(1+O(z-a))$ on the upper side. If $p<1$ then $L$ has a continuous nonzero limit since $|L|\ge\pi$ on the arcs. A continuous logarithm therefore joins the neighboring arcs. Equal heights and spacing $P$ force $r=P/2$ on the left and $-P/2$ on the right of each positive root. For $p=1$ there is a logarithm and for $p>1$ a nonzero leading multiple of $(z-a)^{1-p}$. In either case $\eta\to-\infty$, so the monotone open arcs terminate at the corresponding angles $\pm\pi/2$.

At zero $z C(z)=o(1)$ uniformly from above. To see this put $r_0=|z|$ and rescale $|x|\le2r_0$ by $x=r_0t$. The result after multiplication by $z$ is $O(r_0^m)$. For a nearly real direction subtract the density at $\Re z/r_0$ locally near $1$ or $-1$ and integrate the constant explicitly. The rescaled remainder there has a uniform derivative bound. The rest contributes $O(r_0\int_{2r_0}^1 t^{m-2}\,dt+r_0)=o(1)$. Hence
$$
 \omega(z)=m\pi/2-m\arg z+i(m\log|z|-\log(J/\pi))+o(1).
$$
The central downward channel thus has width $m\pi$.

For any fixed $\xi$ and $y>0$ there is a unique $x(y)$ with real image coordinate $\xi$ by strict monotonicity and the horizontal range above. Along it $d\eta/dy=|\omega'|^2/\Re\omega'>0$. The scaled limit gives $x(y)=o(y)$ at infinity and $\eta\to+\infty$. As $y\downarrow0$, bracket $x(y)$ by real points on the open arcs with real image coordinates to either side. This forces convergence to the specified arc point, corner, common root of the adjacent intervals or origin. The local expansions then give exactly the claimed lower ends. The same conclusions for bounded varying real image coordinates follow by subsequences and bracketing. In particular bounded $\xi$ at bounded height $y$ requires bounded $x$: integrate the contributions of any fixed finite set of roots in the formula for $-\Im R$ and use bounded $\Im g(iy)$ for bounded $y$. Arbitrarily many such contributions have a uniform positive lower bound once $|x|$ is large.

## Uniqueness and the symmetry axis

For two minimizers the composition $\omega_1^{-1}\circ\omega_2$ is an upper half-plane automorphism. It fixes zero since $iy$ for $y\downarrow0$ maps down the center of the central channel. It fixes infinity since the image of $iY$ for $Y\to\infty$ has height tending to positive infinity and none of the finite boundary limits has that behavior. Thus it is a positive dilation and the common leading derivative $P$ forces the factor to be one. The derivative identity gives $U_1=U_2$, so their boundary imaginary parts give equal moduli of the minimizers on the line. Reality and normalization imply equality near zero and hence everywhere. Reflection $F(-z)$ now gives evenness. The imaginary axis maps to $\xi=0$ and the first quadrant maps to the positive half of the domain. In particular
$$
 F(z)=\prod_{j\ge1}(1-z^2/\tau_j^2)
$$
with positive zeros in increasing order, by Hadamard factorization and evenness.

## Differentiating the minimum

We now prove, with $m>0$ fixed,
$$
 \frac{d}{dp}\log\frac{\mathcal C_{p,m}}{p^m}
 =-\frac{mJ+p\int W\log|F|}{pJ}<0\qquad(p>0).
$$
All tail estimates in this paragraph are uniform on $0<p_0\le p\le p_1<\infty$. A common high power of a sinc gives a uniform upper bound for $J$. For compactness uniform in the exponent, choose a positive integer $k$ with $kp_0>|m-1|+1$. Multiply $F$ separately by $\operatorname{sinc}(\pi(z-a))^k$ for $a=0,1/2$. Both products belong to the ordinary unweighted power space and their power integrals with weight $\min(1,|x|^{\max(m-1,0)})$ are bounded by $CJ$. Their real suprema are finite. By Bernstein's derivative bound each product stays above half its supremum in modulus on some interval of fixed length, whose weight integral has a uniform positive lower bound. Thus the suprema are uniformly bounded. Half-plane growth and $\max(|\sin\pi z|,|\cos\pi z|)\ge c e^{\pi|\Im z|}$ imply
$$
 |F(z)|\le C(1+|z|)^k e^{\pi|\Im z|}.
$$

Test with $F((1-\delta)x)\operatorname{sinc}(\pi\delta x)$. Changing variables gives
$$
 \int W(u)\big(1-|\operatorname{sinc}(\pi\delta u/(1-\delta))|^p\big)\,du
 \le [1-(1-\delta)^m]J .
$$
Take $\delta=1/R$ for $R>2$ to get $\int_{|u|>R} W=O(R^{-1})$. On $R<|x|\le2R$, weighted Holder with $m/(m+1)<s<1$ therefore gives
$$
 \int_{R<|x|\le2R}|F|^{ps}|x|^{m-1}\,dx=O(R^{m-(m+1)s}).
$$
Using the polynomial bound, the corresponding integral at $p(1+\epsilon)$ is $O(R^{-1/2})$ for $kp_1\epsilon<1/2$. These two powers dominate $|F|^q(1+|\log|F||^2)$ up to constants for $q$ sufficiently close to $p$, with zero values filled in. Dyadic summation gives uniform weighted tail control.

Normality, Fatou and testing with the fixed limiting minimizer show continuity of $J_m(p)$, and uniqueness gives local uniform convergence of minimizers. The entropy integral is continuous by the tail estimates. Testing each minimizer at the other exponent and using the uniform integrated second-order Taylor bound proves $J_m'(p)=\int W\log |F|$. This proves the derivative identity.

## Reflection in a vertical line

Let $\Omega$ be the image of the first quadrant under $\omega$ and put $Z=\omega^{-1}$, $H(w)=\arg Z(w)$. Thus $0<H<\pi/2$, with boundary values zero on each finite lower arc and $\pi/2$ on the vertical axis. For each $n\ge1$ put $c=c_n$. Reflect the part of $\Omega$ where $c<\xi<2c$ by $w^*=2c-\bar w$. The image lies in $\Omega$. To verify this, periodically extend the pattern of arcs with $n\ge1$ to the left with period $P$, filling uncovered lower ends by $-\infty$. This pattern is symmetric about $c$ and agrees with the actual lower boundary to its right. To its left the actual lower boundary is no higher. If $P\ge\pi$, it omits some earlier arcs. If $P<\pi$, the extra left part of the first arc has height at most $\log\cos(P/2)$, the minimum of the periodic pattern.

On the indicated part of the strip the harmonic difference $H(w^*)-H(w)$ is strictly positive. It vanishes at $\xi=c$, is nonnegative on the lower boundary and strictly positive on the open right edge. The domain is connected above the arcs. Apply the minimum principle and its strict version, truncating at both ends with the positive barrier
$$
 \epsilon\cos(\lambda(\xi-3c/2))\cosh(\lambda\eta),\qquad 0<\lambda<\pi/c .
$$
The difference is bounded and one can remove any exceptional corner by a positive logarithmic barrier on the truncation before letting $\epsilon$ tend to zero.

On the gap $I_n=(\tau_n,\tau_{n+1})$ write $x(r)=Z(c+r+i\log\cos r)$, $-b<r<b$. The open arcs are regular, and the derivative identity gives nonzero derivative there. For $0<r<b$ the harmonic difference vanishes on the right arc. Hopf's lemma gives strictly positive inward normal derivative. The Cauchy-Riemann equations for $\log Z$ identify the inward normal derivative of $H$ with the rightward tangential derivative of $\log|Z|$. Reflection preserves arc length and both arc parameters have length factor $1/\cos r$. Therefore
$$
 \frac{x'(-r)}{x(-r)}>\frac{x'(r)}{x(r)}>0\qquad(0<r<b).
$$
Here $x'(-r)$ denotes the derivative evaluated at $-r$. The boundary equation for $d\xi/dx$ gives
$$
 W(x)\,dx=\frac{mJ}{\pi}\cos^2 r\left(\frac{x'(r)}{x(r)}\right)^2 dr.
$$
For any bounded positive nonincreasing $K$ on the positive ray, pairing $r$ and $-r$ now gives
$$
 \int_{I_n} K(x) W(x)\tan r(x)\,dx<0\qquad(n\ge1).
$$
Absolute integrability on each gap follows from $\pi W\tan r=-\Re S$, continuous at finite positive points. No endpoint derivative is needed.

## A contour identity with a summable error

We give the large-radius estimates without assuming an asymptotic expansion of the zeros. For fixed $p,m$ the local sinc estimate and the tail bound $\int_{|x|>T/2}W=O(1/T)$ give
$$
 \sup_{|z-j|\le4}|F(z)|^p\le C T^{-\alpha-1}\qquad
 (T/2\le|j|\le2T).
$$
Indeed on $|t|\ge T/4$ the polynomial weight comparison in the local estimate costs $C T^{-\alpha}(1+|t-j|)^{|\alpha|}$, and the remaining kernel is bounded. On $|t|<T/4$ use $(1+|t-j|)^{-kp+|\alpha|}=O(T^{-2})$ and the finite integral with $(1+|t|)^\alpha$. The same reasoning allows any fixed positive lower and upper multiples of $T$. Cauchy's derivative bound and the power inequality applied after scaling $F$ by $T^{(\alpha+1)/p}$ give
$$
 \sup_{[x-1,x+1]} W+[W]_{C^{0,\min(1,p)}([x-1,x+1])}\le C/T
 \qquad(T/2\le|x|\le 2T).
$$
Consequently $S(z)=O(1/T)$ uniformly on $|z|=T$ in the closed upper half-plane for large $T$. For $|\Re z|<T/2$ use $|C(z)|\le J/\Im z$. Otherwise subtract $W(\Re z)$ over the unit neighborhood of $\Re z$ and use the local Hölder bound and the explicit constant integral. In the remaining region use a denominator of size at least $T/4$ for $|t|\le T/4$ and the $O(1/T)$ tail for the rest.

Let $n(x)$ be the positive gap number, with $n=0$ before the first zero, and extend $n(x)\tan r(x)$ evenly. Define $K_R(x)=R^2/(x^2+R^2)$. The boundary imaginary part of $p g S$ is $\pi W(p\log|F|+P n\tan r)$. Integrating $p g S K_R$ on the upper semicircle gives
$$
 \int K_R W(p\log|F|+P n\tan r)\,dx=pR\,g(iR)\Im S(iR).
$$
Indeed $gS=O(z)$ at zero by evenness and $S\sim J/z$. At the other real zeros there are at most logarithmic singularities, so small indented arcs disappear. The residue contribution at $iR$ is $\pi R p g(iR)S(iR)$ after multiplication by $2\pi i$. To pass to infinity choose radii $T$ a fixed positive distance from the absolute values of all zeros. Such a radius occurs in every sufficiently large dyadic interval by the linear Jensen count and deletion of sufficiently short intervals around those values. On each such semicircle $|g|=O(T\log T)$ by the product. Terms with $\tau_j\le2T$ cost $O(\log T)$ each and the remainder costs $O(T^2\sum_{\tau_j>2T}\tau_j^{-2})=O(T)$. The arc contribution is $O_R(\log T/T)$. For fixed $R$ the real integral is absolutely convergent by the entropy tail estimate, $n(x)=O(1+|x|)$ and $W\tan r=O(1/|x|)$ at infinity.

The right side tends to $-mJ$ since $g(iR)/R\to\pi$ and $R^2S(iR)\to-imJ/P$. Every positive gap with $n\ge1$ has strictly negative angular integral and the central gap contributes zero. Retaining finitely many gaps, applying dominated convergence there and then increasing the finite set yields
$$
 0<2P\sum_{n\ge1} n\left(-\int_{I_n}W\tan r\,dx\right)
 \le mJ+p\int W\log|F| .
$$
The sum of nonnegative quantities is thus convergent. This proves the strict derivative sign while avoiding interchange of an unregularized signed integral and a limit.

## Ball bandwidth

For integer $m=d\ge1$ let $\mathcal C_{p,d}^{\rm ball}$ denote the power point-evaluation constant for Fourier support in the Euclidean ball of radius $\pi$ in angular frequency. Restriction to lines through zero and polar integration give the sharp lower bound for the normalized integral. Indeed the even line minimizer extends by $F(\sqrt{z\cdot z})$ using its even series. For these weights $F$ is bounded on the real axis by its unweighted power integrability. The inequality $|\Im\sqrt{z\cdot z}|\le|\Im z|$, Bernstein growth and the Paley-Wiener-Schwartz theorem give the required spectral support. The extension attains the lower bound, so
$$
 \mathcal C_{p,d}^{\rm ball}=\frac{2}{|\mathbb S^{d-1}|}\mathcal C_{p,d},\qquad
 \frac{d}{dp}\log\left(\mathcal C_{p,d}^{\rm ball}/p^d\right)<0 .
$$
Dilation permits any fixed positive radius. In particular for $0<p<2$ the ball constant is strictly greater than $(p/2)^d\mathcal C_{2,d}^{\rm ball}$, with the reverse inequality for $p>2$. The argument gives no corresponding statement for arbitrary spectral shapes. For the distinct problem at exponent one see [Gorbachev](https://arxiv.org/abs/2608.22578).
