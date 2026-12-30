# The limiting Paley–Wiener profile and its quadratic correction

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · W227 · First edition

A conformal construction and a prolate reduction describe the limiting profile. A recurrence evaluated at the endpoint gives another way to compute the leading constant.

## Scope of the combined argument

The correction coefficient is the exterior mass multiplied by $\pi^2/24$ in the stated normalization. A precise enclosure for this coefficient places no higher-order bound on the asymptotic remainder.

## Articles and computations

The notation and programs in the main text follow A227. Each article below links to its complete argument, sources and reproduction instructions.

- [A227 · The quadratic correction to the small-exponent point-evaluation constant](../../articles/PC-ESP-01-A227/README.md) · [Full text](../../articles/PC-ESP-01-A227/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A227/code/README.md)
- [A225 · A conformal formula for the small-exponent limit of point evaluation](../../articles/PC-ESP-01-A225/README.md) · [Full text](../../articles/PC-ESP-01-A225/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A225/code/README.md)
- [A228 · Prolate spheroidal waves and the small-exponent constant](../../articles/PC-ESP-01-A228/README.md) · [Full text](../../articles/PC-ESP-01-A228/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A228/code/README.md)
- [A229 · An integral-free formula for the small-exponent constant and a phase derivative](../../articles/PC-ESP-01-A229/README.md) · [Full text](../../articles/PC-ESP-01-A229/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A229/code/README.md)

## Main text

The first correction to the limiting power integral is quadratic in the exponent. Its coefficient is $\pi^2/24$ times the exterior mass of the limiting profile. A midpoint product realizes the upper bound. We prove the reverse estimate by coupling the local quadratic oscillations of boundary logarithms and their phases.

## Normalization and prior results

Let $PW_\pi^p$ consist of entire functions of exponential type at most $\pi$ with finite $p$th power integral on the real line. Throughout, $p>0$. Set
$$
 \mathcal C_p=\sup_{0\ne f\in PW_\pi^p}
 \frac{|f(0)|^p}{\int_{\mathbb R}|f|^p},\qquad
 I_p=\frac{\pi p}{\mathcal C_p},\qquad
 c_0=\lim_{p\downarrow0}\frac{2\mathcal C_p}{p}.
$$
Under $F(z)=f(z/(\pi p))$, the number $I_p$ is the infimum of $\int_{\mathbb R}|F|^p$ for entire functions of type at most $1/p$ with $F(0)=1$. All integrals without a domain below are over the real line.

[Brevig, Chirre, Ortega-Cerda and Seip, Theorem 1.3](https://arxiv.org/pdf/2210.13922#page=4) treat the limit and give bounds. The question just after Conjecture 3.4 in [Ortega-Cerda's ICM lecture, Section 3](https://epubs.siam.org/doi/full/10.1137/25M1804261) asks for its analytic value. [Ortega-Cerda, Radchenko and Seip](https://arxiv.org/abs/2612.21879) report uniqueness and evenness of the point-evaluation minimizer for all positive exponents and strict increase of the exponent times its minimum power integral. Their conformal maps describe a fixed positive exponent. We do not claim those results here. The [discussion after their equation (1.9)](https://arxiv.org/pdf/2612.21879#page=4) explicitly points to a calculation of the limiting constant by conformal methods. The authors leave the endpoint analysis, including Conjecture 9.10, outside the scope of that paper. We make no priority claim.

## Continuous input and the second term

With the even weight $w$, gap endpoint $a$ and counting function $N$ constructed in the appendix, set
$$
 J=\int w,\qquad J_{\rm out}=\int_{|X|>a}w(X)\,dX.
$$
We prove
$$
 \begin{aligned}
 I_p&=J+\frac{\pi^2}{24}J_{\rm out}p^2+o(p^2),\\
 \frac{2\mathcal C_p}{p}&=c_0\left(1-\frac{\pi^2J_{\rm out}}{24J}p^2+o(p^2)\right).
 \end{aligned}
$$
The main point is to transfer the unavoidable mean square error of rounding zero counts to the real part of an analytic logarithm. The negative logarithmic tail of a minimizer requires a separate argument.

Here are the precise inputs. Write $W=\log w$, $d\gamma=dx/(1+x^2)$ and $\mathcal P_y(x)=y/(\pi(x^2+y^2))$. The appendix proves $w\,dx\asymp d\gamma$, $N(t)=t/\pi+O(1)$ at infinity and $N'(t)>0$ continuously on $t>a$. Extend $N$ by zero in the gap and oddly to the left, obtaining $N_o$. For $\Im z>0$ the function
$$
 \mathcal W(z)=\int_a^\infty K(z,t)\,dN(t),\qquad K(z,t)=\log(1-z^2/t^2)
$$
has boundary values $W-i\pi N_o$, with the logarithm zero at zero. It is continuous on compact subsets of the closed upper half-plane. Since its expression through $g$ gives $\mathcal W(z)+iz=O(\log(2+|z|))$, odd harmonic reflection after subtraction of the boundary Poisson integral gives
$$
 \Re\mathcal W(x+iy)=y+(\mathcal P_y*W)(x).
$$
The appendix proves $\int w(p\log|F|-W)\ge0$ for all admissible $F$ of type at most $1/p$. We also need
$$
 \int w(x)\log|1-x^2/t^2|\,dx=0\qquad (t\ge a).
$$
In the appendix's measure identity take the boundary function $\log|1-a^2(1+y^2)/t^2|$. Its Poisson extension at $r$ equals $\log|1-a^2(1-r^2)/t^2|$ by factoring into two linear terms whose zeros lie on the boundary. This includes a double zero when $t=a$. The extension vanishes at $r=1$, proving the identity.

## Two local lemmas

Suppose $Z_j$ is analytic on the upper half-plane with locally $L^2$ horizontal boundary limits for each $j$ and $|Z_j(x+iy)|\le C_R/y$ for $|x|\le R$, $0<y\le1$. Then $\int\chi Z_j^2$ is bounded for every smooth compactly supported test function $\chi$. If $Z_j\to0$ locally uniformly in the interior, the integral tends to zero. Indeed, take a smooth cutoff $\eta$ equal to one near zero and vanishing at heights at least 1. Put
$$
 \widetilde\chi(x+iy)=\eta(y)(\chi(x)+iy\chi'(x)-y^2\chi''(x)/2).
$$
Its $\bar\partial$ derivative is $O_\chi(y^2)$. By Cauchy-Green, starting at height $\epsilon$ and passing to the limit, the boundary integral equals $2i\int_{\Im z>0}(\bar\partial\widetilde\chi) Z_j^2\,dx\,dy$. The asserted bounds and convergence follow by domination.

More generally, suppose there is an interior locally uniform limit and boundary weak $L^2$ limits $Z_j=A_j+iB_j\rightharpoonup A+iB$ on compact intervals. Then for real $\chi$,
$$
 \int\chi[(A_j-A)^2-(B_j-B)^2]\to0 .
$$
The previous argument applied to $Z_j-Z_k$ gives $\int\chi(Z_j-Z_k)^2\to0$ as $j,k\to\infty$. On a subsequence with $\int\chi(Z_j-A-iB)^2\to l$, first let $k$ and then $j$ tend to infinity on that subsequence. The centered cross term vanishes by weak convergence, so $2l=0$. Take real parts.

For nonnegative smooth $\chi$ supported compactly on the two exterior rays, any real $b\in L^2_{\rm loc}$, real constants $d_p$ and integer-valued measurable functions $n_p$, we have
$$
 \liminf_{p\downarrow0}\int\chi\left[\pi(N_o/p-n_p-d_p)-b\right]^2
 \ge\frac{\pi^2}{12}\int\chi .
$$
Replace the square by $\pi^2$ times the squared distance from $N_o/p-d_p-b/\pi$ to the integers. Approximate the continuous periodic squared distance uniformly by trigonometric polynomials. After changing variables to $N_o(x)$, each nonzero frequency vanishes by the Riemann-Lebesgue lemma. The shift $d_p$ introduces only a unit factor and the multiplier from $b$ has modulus one. The mean is $\int_{-1/2}^{1/2}u^2\,du=1/12$. For $b=d_p=0$ and nearest-integer rounding, equality holds in the limit.

## The midpoint product

Set $t_j=N^{-1}((j-1/2)p)$ and $P_p(z)=\prod_{j\ge1}(1-z^2/t_j^2)$. Its counting function $n_p(t)=t/(\pi p)+O_p(1)$ for $t\ge a$ ensures convergence. On $|z|=R$,
$$
 \log|P_p(z)|\le\int_a^\infty\frac{2R^2 n_p(t)}{t(t^2+R^2)}\,dt
 \le R/p+O_p(\log(2+R)).
$$
Thus it has the required type and $P_p(0)=1$. Define $V_p=p\log P_p-\mathcal W$ with boundary values $u_p+i\psi_p$. The logarithm is normalized at zero. Integrating by parts gives
$$
 V_p(z)=-\int_a^\infty E_p(t)\partial_t K(z,t)\,dt,\qquad
 E_p(t)=p\lfloor N(t)/p+1/2\rfloor-N(t).
$$
We have $|E_p|\le p/2$. For fixed $z$ the argument of $t^2-z^2$ varies monotonically by at most $\pi$. Thus $|\Im V_p|\le\pi p/2$ and $|V_p(i)|\le C_a p$ by direct integration. The derivative $1/(t-z)+1/(t+z)-2/t$ has tail $O_z(t^{-3})$ and absolute integral at most $C_R/y$ for $|x|\le R$, $0<y\le1$. The bounded periodic rounding error has mean zero. After truncating both ends and changing variables to $N(t)$ we get $V_p/p\to0$ pointwise by periodic averaging, then locally uniformly by normality.

The real parts of $e^{\pm V_p/(2p)}$ are positive harmonic and at least $1/\sqrt2$ times their moduli. Map $i$ to the disk center and apply the mean value formula and Fatou's lemma. We obtain
$$
 \int e^{|u_p|/(2p)}\,d\gamma\le C_a,\qquad \int w u_p=0.
$$
For the second identity first truncate the product and continuous phase at $N^{-1}(mp)$. The error vanishes at both ends of these $m$ cells, so the exponential estimate holds uniformly in $m$. For finite truncations integrate the zero logarithmic moment against both measures. Fubini follows from uniform local integrability of logarithms and integrable logarithmic growth at infinity on bounded $t$ intervals. The boundary errors converge almost everywhere by the integrable kernel tail and in $L^1(w\,dx)$ by uniform integrability, proving the identity.

Apply the first lemma to $V_p/p$. At each fixed $p$ only finitely many logarithmic singularities occur on any compact interval and their horizontal boundary limits exist in local $L^2$. Hence $\int\chi(u_p^2-\psi_p^2)=o(p^2)$. The exponential estimate and phase bound control $(u_p^2-\psi_p^2)/p^2$ in $L^2(d\gamma)$. Approximate $w(x)(1+x^2)$ there by smooth compactly supported functions to replace $\chi$ by $w$. The phase divided by $p$ vanishes on the gap and elsewhere equals $\pi$ times the nearest-integer error of $N_o/p$ almost everywhere. The second lemma, exhaustion of the rays and boundedness give
$$
 \int w u_p^2=\frac{\pi^2}{12}p^2J_{\rm out}+o(p^2).
$$
For $p\le1/4$, $|u|^3e^{|u|}\le C p^3 e^{|u|/(2p)}$. We can therefore integrate the exponential expansion. The trial integral is finite and
$$
 I_p\le\int w e^{u_p}=J+\frac{\pi^2}{24}p^2 J_{\rm out}+o(p^2).
$$

## Phase control for minimizers

Now let $F_p$ minimize $I_p$ in the type $1/p$ normalization. Existence follows from the fixed-type bound and normality. Taking the real part on the line via entire reflection would strictly improve any minimizer that is not real there. A nonreal conjugate pair of zeros could be replaced by changing its normalized quadratic factor $|1-x/z_0|^2$ to $(1-x\Re(1/z_0))^2$. This strictly decreases the modulus almost everywhere, preserves normalization and does not increase type. Thus all zeros are real. Translation and normalization give $\|F_p\|_\infty=1$. Dilation shows the type is exactly $1/p$.

Normalize $\log F_p$ to vanish at zero in the upper half-plane. The nonnegative harmonic function $y-p\log|F_p(x+iy)|$ has a Herglotz representation. Its boundary measure is absolutely continuous with density $-p\log|F_p|$ in the Poisson normalization, since horizontal convergence is locally in $L^1$ even at isolated logarithmic singularities. A positive linear term $cy$ would give $p\log|F_p(x+iy)|\le(1-c)y$ and, by real symmetry, a smaller type. Thus
$$
 p\log|F_p(x+iy)|=y+(\mathcal P_y*(p\log|F_p|))(x).
$$
Redefine $V_p=p\log F_p-\mathcal W$ up to an imaginary constant chosen to make $V_p(i)$ real. Denote the new boundary values by $u_p+i\psi_p$. Subtraction gives
$$
 V_p(z)=\frac1{\pi i}\int
 \left(\frac1{x-z}-\frac{x}{1+x^2}\right)u_p(x)\,dx .
$$
For $D(u)=e^u-1-u$ the comparison and trial bound give
$$
 0\le\int w D(u_p)\le I_p-J=O(p^2).
$$
On $|u|\le1$ this function dominates a positive multiple of $u^2$, and outside it dominates a positive multiple of $|u|$. Thus $\int |u_p|\,d\gamma=O(p)$. In particular $|V_p(x+iy)|\le C_Rp/y$ on $|x|\le R$, $0<y\le1$. Its real part is bounded above on closed compact sets uniformly in $p$ by the exponential type bound and continuity of $\mathcal W$.

Let $n_p(x)$ now count the zeros of $F_p$ between zero and $x$, with multiplicities and a negative sign on the left. Crossing a real zero from the upper half-plane decreases the argument by $\pi$ per multiplicity as $x$ increases. For a real constant $d_p$ this gives
$$
 \psi_p=\pi N_o-\pi p(n_p+d_p).
$$
In fact $\psi_p\to0$ uniformly on compact intervals, allowing either one-sided value at a jump. To prove this, pair the imaginary part of the integral representation at height $y$ with a smooth compactly supported $\chi$. Up to a constant the paired kernel is
$$
 \int\chi(t)\left(\frac{x-t}{(x-t)^2+y^2}-\frac{x}{1+x^2}\right)\,dt .
$$
For bounded $x$ subtract $\chi(x)$ in the odd term on $|x-t|\le1$. For large $x$ the leading terms cancel. The kernel is bounded by $C_\chi/(1+x^2)$ uniformly for $0<y\le1$. Thus $\psi_p=O(p)$ distributionally. The functions $\psi_p-\pi N_o$ are nonincreasing with continuous distributional limit $-\pi N_o$. Sandwich each value by nonnegative smooth averages on its two sides and use a finite mesh on compact intervals to get the asserted uniform convergence.

## Recovering the quadratic cost

The estimate for $D$ gives only linear control far down the negative tail. To obtain a local square bound for $\psi_p/p$, first put
$$
 Z_p=(e^{V_p/2}-1)/p=A_p+iB_p .
$$
It extends continuously by its limiting value at zeros and satisfies the growth bound in the first lemma, by the upper bound for $\Re V_p$ and the integral formula for the exponential increment. Thus $|\int\chi(A_p^2-B_p^2)|\le C_\chi$ for nonnegative smooth compactly supported $\chi$. Uniform phase convergence gives
$$
 |A_p|\le |e^{u_p/2}-1|/p+o(1)|B_p|.
$$
The first summand is locally bounded in $L^2$ since $(e^{u/2}-1)^2\le D(u)$. Squaring and absorbing the term with coefficient $o(1)$ gives the same bound for $B_p$. On $u_p\ge-1$, $|\psi_p|/p\le C|B_p|$. On any compact interval the exceptional set $u_p<-1$ has measure $O(p^2)$ and $\sup|\psi_p|=o(1)$. Hence $\psi_p/p$ is locally bounded in $L^2$.

Fix $0<t<1$ and put $Z_{p,t}=(V_p/p)e^{tV_p/2}$. It has the same interior growth bound and extends continuously by zero at the real zeros. Since $u^2e^{tu}\le C_t D(u)$ on the whole line, the real boundary factor $u_p e^{tu_p/2}/p$ is locally bounded in $L^2$. We have, with errors tending to zero in local $L^2$,
$$
 \Re Z_{p,t}=u_p e^{tu_p/2}/p+o(1),\qquad
 \Im Z_{p,t}=\psi_p/p+o(1).
$$
The trigonometric factors can be removed by uniform phase convergence. In the second equation removing $e^{tu_p/2}$ costs $O_t(\delta)$ in local norm on $|u_p|\le\delta$. The complement has local measure $O_\delta(p^2)$ and the exponential is bounded above there, so the cost is $o_\delta(1)$ by uniform phase convergence. Send $p$ to zero before $\delta$.

Take a nonnegative smooth test function compactly supported on the exterior rays and a sequence attaining the lower limit below. Extract a further subsequence with an interior locally uniform limit for $Z_{p,t}$ and local weak $L^2$ boundary limit $A+iB$, by normality and diagonal extraction. The two local lemmas and the phase formula imply
$$
 \begin{aligned}
 \liminf_{p\downarrow0}\int\chi u_p^2e^{tu_p}/p^2
 &=\int\chi A^2+\liminf_{\rm subsequence}\int\chi(\psi_p/p-B)^2\\
 &\ge\frac{\pi^2}{12}\int\chi .
 \end{aligned}
$$
The estimate holds for each fixed $t$, even though the subsequence may depend on it. Approximation from below by $0\le\chi\le w$ on the exterior gives the global lower bound $\pi^2J_{\rm out}/12$ for the weighted lower limit. Finally
$$
 D(u)=u^2\int_0^1(1-t)e^{tu}\,dt.
$$
Tonelli and Fatou now give $\liminf_{p\downarrow0}(I_p-J)/p^2\ge\pi^2 J_{\rm out}/24$. The trial bound proves the expansion, and inversion gives the result for the evaluation constant. The same comparison forces $\int w u_p=o(p^2)$ for any minimizers. The correction gives strict comparison for $p$ and $\lambda p$ at each fixed $\lambda>1$ for all sufficiently small $p$. It supplies no threshold uniform in $\lambda$ near 1.

## Numerical value of the correction

The following spectral reduction, also used in [companion note PC-ESP-01-A228](../../articles/PC-ESP-01-A228/paper.md), permits an independent reading of the interval certificate. We retain the notation of that reduction within this part. The expansion above uses only the continuous comparison at the end of the paper.

## The scalar equation

For $0<c<\pi/2$ use $d=d(c)=\lambda_1^1(c^2)$ in the [DLMF convention for spheroidal functions](https://dlmf.nist.gov/30.2#i). Write $y$ and $v$ for the even and odd solutions of
$$
 u''+\left(c^2+\frac{d}{1-x^2}\right)u=0,\qquad
 y(0)=1,\quad v'(0)=1,
$$
and $K(c)=\int_{-1}^1 y(t)\,dt$. The condition on $d$ means $y(1)=0$ and $y>0$ on $[0,1)$. Indeed $u=\sqrt{1-x^2}U$ gives
$$
 ((1-x^2)U')'+[d+c^2(1-x^2)-(1-x^2)^{-1}]U=0.
$$
The [regular endpoint condition](https://dlmf.nist.gov/30.3#i) and [zero count](https://dlmf.nist.gov/30.4#ii) select the indicated ground state. In the convention with $\chi-c^2x^2$, the parameter is $\chi=d+c^2$.

We will show that exactly one such $c$ satisfies
$$
 c^3K(c)^2=2\pi d(c).
$$
For this $c$ set
$$
 I=\int_0^1\left(\frac{v(x)}x\right)^2\frac{dx}{\sqrt{1-x^2}},\qquad
 b=-y'(1),\qquad B_0=\frac{b}{c^2K}.
$$
We prove $a=2c$ and $c_0=\pi/(2cI)$. Here $a$ and the functions $\zeta,g,G,w$ are defined in the continuous comparison proved in the appendix. We use only its conformal geometry to identify the scalar parameters. Its extremal argument is needed to pass from $G$ to $c_0$.

## Schwarzian of the boundary map

For $s$ in the first quadrant put
$$
 x=\sqrt{1-s^2},\qquad h(s)=\frac1{1-e^{-\zeta(s)}},\qquad T(x)=-i h(s).
$$
The root is positive on $0<s<1$ and maps the quadrant onto the fourth quadrant. Since $\Re e^{-\zeta}<1$ in $\Omega$, $T$ has negative imaginary part and is locally univalent. On $0<x<1$ its value $\cot\theta(s)$ increases from zero to infinity. On $x=-it$, $t>0$, it is purely imaginary and $h(\sqrt{1+t^2})$ increases from zero to 1. For $x>1$ write $\phi=\Im\zeta(i\sqrt{x^2-1})$. Then
$$
 T(x)=-\tfrac12\cot(\phi/2)-i/2
$$
in the meromorphic sense.

At $x=0$ the simple zero of $h^2$ in the $s$ coordinate gives an analytic odd extension in $x$, with $\alpha=T'(0)>0$. Reflect by $T(-\bar x)=-\overline{T(x)}$ across the negative imaginary axis. Along the real axis away from $\pm1$ the values on each arc are on a horizontal line. Reflection of the original map and its inverse across regular analytic arcs gives local univalence there, using the reciprocal coordinate at poles. Thus the Schwarzian
$$
 \{T,x\}=T'''/T'-\tfrac32(T''/T')^2
$$
has real boundary values and extends by reflection to an even holomorphic function off $\pm1$.

Near 1 in the lower half-plane put $L=T+(2\pi)^{-1}\log(1-x)$ with $0<\arg(1-x)<\pi$. It is real on both diameter segments and $\Im L\le1/2$ inside. Reflection gives a Laurent expansion with real coefficients $a_j$ in $x-1$. On $x=1+\rho e^{-it}$, $0<t<\pi$, integrate the nonnegative function $1/2-\Im L$ against $\sin t$. Only the constant and modes of order one contribute, so the integral is $O(\rho^{-1})$. Since $|\sin nt|\le n\sin t$, each fixed sine coefficient is $O_n(\rho^{-1})$. Orthogonality forces $a_{-n}=0$ for $n\ge2$. Without a pole $\Re T$ would tend to positive infinity from the right, contradicting the cotangent formula. The sign from the left now gives
$$
 T(x)=\frac{\ell}{1-x}-\frac1{2\pi}\log(1-x)+O(1),\qquad\ell>0 ,
$$
with analytic remainder. The double pole cancels in the Schwarzian, leaving at most a simple pole.

At infinity $\zeta(s(x))=iax-i\pi+O(x^{-1})$ in the fourth quadrant with a differentiable Laurent expansion by the squared local coordinate. The chain rule gives $\{T,x\}=\{\zeta(s(x)),x\}-(\zeta(s(x))')^2/2\to a^2/2$. Reflection, evenness and Liouville's theorem therefore give, for a real $d$,
$$
 \tfrac12\{T,x\}=c^2+\frac d{1-x^2},\qquad c=a/2 .
$$

## Matching the two ends

For these provisional parameters the differential equation and the initial values at zero imply
$$
 T=\alpha v/y,\qquad T'=\alpha/y^2,\qquad yv'-y'v=1.
$$
Indeed the quotient has the same Schwarzian and agrees through order two at zero. It has no pole on $[0,1)$, so $y>0$ there. Since $(1-x)^2 T'$ is analytic and nonzero at 1, $y$ has an analytic simple zero at 1. Evenness removes the other singularity and the equation continues $y$ to an entire function. This identifies the ground state. Expanding the equation and then matching the simple pole of $T'$ yields
$$
 y(x)=b(1-x)(1-\tfrac d4(1-x)+O((1-x)^2)),\qquad
 b^2=\pi\alpha d .
$$
In particular $d>0$.

Put $J_F(z)=\int_{-1}^1 y(t)e^{iczt}\,dt$. Integrate the differential equation after multiplication by $(1-t^2)e^{iczt}$, twice by parts. Both boundary terms vanish as $y(\pm1)=0$. This gives
$$
 (1-z^2)J_F''-4zJ_F'+[d-2+c^2(1-z^2)]J_F=0 .
$$
The even solution $y(z)/(1-z^2)$ obeys the same equation. Comparing at zero gives $y(z)=(1-z^2)J_F(z)/K$. See [Karoui and Souabni](https://arxiv.org/abs/1512.02614) for the related weighted finite Fourier transform. Three integrations by parts in $J_F$, retaining the first nonzero endpoint terms, give
$$
 y(z)=B_0(e^{icz}+e^{-icz})+O(e^{c|\Im z|}/|z|).
$$
For $x=-it$, the derivative of $h(\sqrt{1+t^2})$ with respect to $t$ is $\alpha/y(-it)^2$. Integration to infinity gives
$$
 1-h(\sqrt{1+t^2})\sim\frac{\alpha}{2cB_0^2}e^{-2ct}.
$$
The conformal expansion at the upper right end gives leading coefficient 1. Thus $\alpha=2cB_0^2$, which combined with $b^2=\pi\alpha d$ gives the scalar equation.

For two ground states the integrated Wronskian identity reads
$$
 (d_2-d_1)\int_0^1\frac{y_1y_2}{1-x^2}\,dx
 =-(c_2^2-c_1^2)\int_0^1 y_1y_2\,dx.
$$
Hence $d$ decreases strictly from 2 at zero, where $y=1-x^2$, to zero at $\pi/2$, where $y=\cos(\pi x/2)$. This comparison also excludes $c\ge\pi/2$ when $d>0$. For $0<c_1<c_2<\pi/2$ put $Y_j(\xi)=y_j(\xi/c_j)$. The potential $1+d_j/(c_j^2-\xi^2)$ is smaller for $j=2$ on $[0,c_1)$. Thus $(Y_1Y_2'-Y_1'Y_2)'>0$ there, and $Y_2>Y_1$ on the open interval since their initial data agree. Consequently $cK=2\int_0^cY\,d\xi$ increases strictly. The left side of the scalar equation increases while the right side decreases, proving uniqueness. The conformal construction gave existence.

## Recovery of the limiting profile

Consider $D(s)=(v(x)/x)^2=-h(s)^2y(x)^2/(\alpha^2x^2)$. It is real on both positive-axis intervals and analytic at 1 since $v$ is odd with $v'(0)=1$. Reflect into the right half-plane. The expansion of $T$ at $x=1$ gives continuity at $s=0$. On $s=i\tau$, $\tau>0$, continue $v$ from below to $x=\sqrt{1+\tau^2}$. Then
$$
 D(i\tau)e^{-\zeta(i\tau)}
 =\frac{y(x)^2}{4\alpha^2x^2\sin^2(\phi/2)}\ge0.
$$
Use continuity at a zero of the sine, where $T$ has a pole and $y$ a simple zero. Since $G(i\tau)e^{-\zeta(i\tau)}>0$, the quotient $D/G$ is continuous and real on the imaginary axis and reflects to an entire function.

At large $s$ in the closed first quadrant, $x=-is+O(1/s)$ and
$$
 1-e^{-\zeta(s)}=1+e^{-2cs}(1+O(1/s)).
$$
Outside disks of radius $\pi/(8c)$ centered at the zeros of $1+e^{-2cs}$ the latter leading expression stays uniformly away from zero by periodicity and decay in the real direction. The expansion of $y$ gives
$$
 D(s)=\frac{B_0^2}{\alpha^2}e^{2cs}s^{-2}(1+O(1/s)),\qquad
 G(s)=e^{-g(1)}e^{2cs}s^{-2}(1+O(1/s)).
$$
Reflection bounds $D/G$ off the disks in every quadrant. The maximum principle fills the disks. Liouville's theorem and the value 1 at $s=1$ yield $D=G$. Substituting $x=\sqrt{1-s^2}$ in the appendix formula proves $B=I$ and $c_0=\pi/(2cI)$.

## Certifying the parameters by a real recurrence

Put $k=c^2$ and $t=1-x$. Normalize the endpoint solution $P(t)=\sum_{n\ge0}p_nt^n$ by $p_0=0,p_1=1$ and take negative subscripts as zero. Multiplying the equation by $t(2-t)$ gives
$$
 2n(n+1)p_{n+1}=[n(n-1)-d]p_n-2kp_{n-1}+kp_{n-2},\qquad n\ge1.
$$
In each tested box $0<k<2$, $0<d<1$, the program checks $|p_n|\le1$ and $|p_n|\le4\rho^n$ for $n\le16$ with $\rho=3/5$. For $n\ge16$ the latter bound propagates by
$$
 \frac1{2\rho}+\frac2{n(n+1)\rho^2}+\frac1{n(n+1)\rho^3}<1.
$$
This also implies the first bound there. Write
$$
 S=P(1),\qquad D_1=P'(1),\qquad U_0=\sum_{n\ge0}\frac{p_n}{n+1},\qquad K=2U_0/S .
$$
After degree $N$ the error in each of $S,D_1,U_0,2U_0$ is at most $10(N+3)\rho^{N+1}$ by geometric summation. The program checks $\sum_{n\ge2}|p_n|<1$ with the tail included. Hence $P(t)>0$ for $0<t\le1$.

The script supplies two rational endpoints $c_L<c_R$ and a separate $d$ interval at each. For fixed $c$ it verifies $D_1>0$ at the lower endpoint of $d$ and $D_1<0$ at the upper one. Continuity gives a root. Positivity makes the even continuation of $P(1-x)/S$ the ground state. On each full $d$ interval the sign of $c^3K^2-2\pi d$ is negative at $c_L$ and positive at $c_R$, respectively. The strict comparisons proved above enclose $c$ and, by decreasing $d(c)$, enclose $d$ from the right box's lower endpoint to the left box's upper endpoint. Subsequent calculations use the enclosing rectangle.

All interval endpoints are scaled integers. Products use the four endpoint products rounded down and up, and interval division first verifies positivity before enclosing the reciprocal. Indices computed as ordinary numbers are exact integers within the safe range. The Machin identity $\pi=16\arctan(1/5)-4\arctan(1/239)$ is evaluated by alternating series with the first omitted term as an error bound. In the degree-256 version the scale is $10^{90}$, the arctangent length is 100 and the power tail allowance is $10^{-49}$. For $N=640$ these parameters are $10^{160}$, 145 and $10^{-120}$. Both arctangent tails before taking the linear combination are smaller than a single unit of their respective scales.

## A separate evaluation using the odd solution

At the center write $v(x)/x=\sum b_nx^{2n}$ with $b_0=1$ and negative indices zero. The equation gives
$$
 2n(2n+1)b_n=[(2n-1)(2n-2)-k-d]b_{n-1}+kb_{n-2}.
$$
Check $n=1$ separately and then use induction to get $|b_n|\le1$. At the endpoint put
$$
 v(1-t)=S\{Q(t)-\tfrac d2P(t)\log(2t)\}+C P(t),\qquad Q(t)=\sum q_n t^n ,
$$
where $q_0=1,q_1=0$ and $v(1)=1/b=S$ by the Wronskian. For $n\ge1$ use the recurrence for $p$ with $q$ in its place and add to the right side
$$
 \tfrac d2\big(2(2n+1)p_{n+1}-(2n-1)p_n\big).
$$
This is the contribution from differentiating the logarithm. The constant equation holds automatically. The initial check $|q_n|\le2$ through 16 extends by induction since
$$
 1+\frac6{n(n+1)}+\frac{6n+1}{4n(n+1)}<2\qquad(n\ge16).
$$
The series therefore solve the equation on $0<t<1$. The logarithmic solution and $P$ are independent by their endpoint values. These values fix the coefficient $S$ and matching at $x=t=1/2$ fixes $C$ since $P(1/2)>0$. At this point the geometric series bounds cover truncation within the stated allowances. The program checks $|C|<4, |S|<2$.

Use $x=u/2$ on the center half and $t=u/2$ on the endpoint half. Define
$$
 \begin{aligned}
 U(z)&=\sum b_n(z/4)^n,\quad W(z)=(1-z/4)^{-1/2},\\
 A(u)&=S Q(u/2)+C P(u/2),\qquad L(u)=-SdP(u/2)/2.
 \end{aligned}
$$
Then
$$
 \begin{aligned}
 I={}&\tfrac12\int_0^1 U(u^2)^2 W(u^2)\,du\\
 &+\tfrac12\int_0^1[A(u)+L(u)\log u]^2 u^{-1/2}W(u)(1-u/2)^{-2}\,du .
 \end{aligned}
$$
The additional integral $I_{\rm in}=\int_0^1(v(x)/x)^2\,dx$ uses the same two halves with $W(u^2)$ and $u^{-1/2}W(u)$ replaced by 1. In particular the mass inside the gap is $2aI_{\rm in}$ by the change $X=ax$. The mass outside is $2a(I-I_{\rm in})$. Both versions use the exact moments
$$
 \int_0^1u^{n+\delta-1}\log^j u\,du
 =\frac{(-1)^j j!}{(n+\delta)^{j+1}},\qquad
 \delta\in\{1/2,1\},\quad j=0,1,2 .
$$
Convolve through degree $N$, counting in $u^2$ at the center. The coefficients of $U,W$ are bounded by $4^{-n}$, those of $A,L$ by $8\cdot2^{-n}$ and $2^{-n}$ respectively. The remaining factor has coefficients $(n+1)2^{-n}$. At most $(n+1)^3$ index tuples contribute to a degree in four factors. Including the moments and the mixed term bounds the total omitted integral in either calculation by
$$
 1000\sum_{n>N}(n+1)^4 2^{-n}
 \le4000(N+2)^4 2^{-N-1}.
$$
This is below $10^{-49}$ for $N=256$ and $10^{-120}$ for $N=640$. The scripts enlarge the integrals accordingly before interval division.

## Numerical checks

Use **node spectral-integral.cjs** in the [A227 code directory](../../articles/PC-ESP-01-A227/code/README.md). This calculation uses $N=640$ and encloses $J=4cI$, $J_{\rm out}=4c(I-I_{\rm in})$, the coefficient of $p^2$ in $I_p$ and the relative decrease in $2\mathcal C_p/p$. Concretely the two positive coefficients lie in the respective intervals $[l,l+10^{-30}]$ with
$$
 \begin{aligned}
 l_{\rm integral}&=0.593480613786250911018723908246,\\
 l_{\rm relative}&=0.107859159902910540532239735345.
 \end{aligned}
$$
The script verifies agreement of the outward endpoints through 90 fractional digits. This precision concerns the coefficients only. We give no explicit rate for the $o(p^2)$ remainder.

## Appendix on the continuous extremal problem

For independent reading we include the underlying continuous comparison of [companion note PC-ESP-01-A225](../../articles/PC-ESP-01-A225/paper.md). Its $H$ and $M$ refer to the boundary transform. Its constant $B$ is the weighted integral denoted by $I$ in the spectral calculation.

## The domain and its phase

Let $Q$ be the first quadrant. In coordinates $\zeta=u+i\eta$ take the domain
$$
 \Omega=\{\eta>-\pi,\ u>f(\eta)\},\qquad
 f(\eta)=\begin{cases}
 0&\eta\ge0,\\
 \log\cos\eta&-\pi/2<\eta<0,\\
 -\infty&-\pi<\eta\le-\pi/2.
 \end{cases}
$$
Choose the map $\zeta:Q\to\Omega$ taking $0,1,\infty$ to the origin, the left end and the upper right end respectively. Translation to the right contracts any loop after moving it into the convex region $u>0$. The two ends give distinct prime ends. Vertical crosscuts separate the left channel and large quarter circles centered at $-i\pi$ separate the upper right end. The local coordinates below straighten each end to one point. All finite boundary points lie on locally simple arcs. Thus the [Caratheodory prime end theorem](https://content.ems.press/assets/public/full-texts/books/291/chapters/online-pdf/978-3-98547-572-8-chapter-5792.pdf) gives the indicated normalization. The positive imaginary axis maps to itself, $(0,1)$ to the curved arc and $(1,\infty)$ to the lower horizontal edge.

After changing signs the curved arc is $t+i\arccos(e^{-t})$. [Eremenko and Yuditskii, pp. 3 and 9](https://arxiv.org/pdf/math/0604324#page=3) use this arc in approximation of the sign function. The horizontal edge and the region determining the normalization here are different.

At the upper right end use $(\zeta+i\pi)^2$ and $s^2$. Schwarz reflection gives a locally univalent map at infinity in these coordinates, with a simple pole and positive leading coefficient. At the left end $\xi=1/(e^{-\zeta}-1)$ maps the boundary arcs to the negative imaginary and negative real axes. Locally $\xi$ ranges over the third quadrant and $\xi^2$ straightens it. Reflection again gives local univalence. Hence for some $a>0$,
$$
 \zeta(s)=as-i\pi+O(s^{-1})\quad(s\to\infty),\qquad
 \xi(s)^2\ \text{has a simple zero at }1.
$$
Define $\theta(t)=-\Im\zeta(t+i0)$ for $0<t<1$ and set $\theta(t)=\pi$ for $t>1$. On the first interval $\theta$ increases strictly from zero to $\pi/2$. Reflect by $\zeta(-\bar s)=-\overline{\zeta(s)}$. In the upper half-plane $\Im(\zeta-as)$ is bounded with boundary values $-\theta(|t|)$. The Poisson integral determines it and the imaginary axis fixes the additive real constant. Consequently
$$
 \zeta(s)=as-\frac{2s}{\pi}\int_0^\infty\frac{\theta(t)}{t^2-s^2}\,dt .
$$
In particular $\phi(y)=\Im\zeta(iy)$ increases strictly from zero. Dividing by $y$ and letting $y\downarrow0$ gives $(2/\pi)\int_0^\infty\theta(t)t^{-2}\,dt\le a$ by monotone convergence. Reflection of the map and its inverse shows $\phi'(y)>0$ at every $y>0$.

## The weight

For $\Re s\ge0$ put
$$
 g(s)=as-2\log(1+s)+\frac2\pi\int_0^1\frac{\theta(t)}{t+s}\,dt,\qquad
 G(s)=e^{g(s)-g(1)}.
$$
The preceding integrability bound gives continuity up to the axis, including a one-sided first derivative at zero. Define
$$
 w(X)=
 \begin{cases}
 G(\sqrt{1-X^2/a^2})& |X|\le a,\\
 |G(i\sqrt{X^2/a^2-1})|& |X|>a .
 \end{cases}
$$
The weight is positive and continuous with $w(0)=1$. Subtracting the representation of $\zeta$ and integrating the tail gives, in the first quadrant,
$$
 g(s)-\zeta(s)=\frac2\pi\int_0^1\frac{t\theta(t)}{t^2-s^2}\,dt-\log(1-s^2),
$$
where the logarithm is real on the imaginary axis. Therefore $\Im g(iy)=\phi(y)$ for $y>0$. Also $|G(iy)|\asymp(1+y^2)^{-1}$, so $w(X)\asymp(1+X^2)^{-1}$. Write
$$
 P_r b=\frac{2r}{\pi}\int_0^\infty\frac{b(y)}{r^2+y^2}\,dy,\qquad r>0 .
$$
The real part of $g(s)-as-g(1)$ grows at most logarithmically in the right half-plane. Its Poisson integral has the same growth and the difference extends by odd reflection to a sublinear harmonic function vanishing on the axis. Thus
$$
 \log G(r)=ar+P_r\log|G(i\,\cdot)|.
$$

## Boundary values of an auxiliary transform

Put $H(s)=\sqrt{1-s^2}G(s)$ with the positive branch on the imaginary axis, and $M=He^{-\zeta}$. Since $M(iy)=\sqrt{1+y^2}|G(iy)|$, reflect across the imaginary axis. For $0<r<1$ the arc equation gives
$$
 M(r+i0)=H(r)(1+i\tan\theta(r)).
$$
On $(1,\infty)$ the boundary value is purely imaginary. The simple zero of $\xi^2$ cancels the square root singularity at 1. Thus $M$ is bounded there, bounded at zero and $O(|s|^{-1})$ at infinity. The Poisson integral of its real part, with the imaginary constant fixed by decay, gives
$$
 M(s)=-\frac{2is}{\pi}\int_0^1\frac{H(r)}{r^2-s^2}\,dr,\qquad\Im s>0.
$$
In the comparison below take $R(r)=1$ and $\widetilde w=w$.

## A logarithmic lower bound

In what follows $R$ is smooth on $(0,1)$, continuous and positive on $[0,1]$. We use only that $\Im M(r+i0)>0$ on $(0,1)$ and that the transform above has density $H(r)R(r)$. Write
$$
 \begin{aligned}
 B&=\int_0^1 G(r)R(r)\frac{dr}{\sqrt{1-r^2}},\\
 d\mu(r)&=G(r)R(r)\frac{r\,dr}{\sqrt{1-r^2}},\qquad
 d\nu(y)=\frac{yM(iy)}{1+y^2}\,dy .
 \end{aligned}
$$
On the positive axis these are the inner and outer parts of $\widetilde w(X)\,dX/a$, where $\widetilde w$ equals $w$ times $R(\sqrt{1-X^2/a^2})$ inside the gap $|X|<a$ and equals $w$ outside. Substitution of the transform at $iy$ yields
$$
 \int P_r b\,d\mu(r)+\int b\,d\nu=B P_1 b .
$$
Indeed the combined factor is
$$
 \frac{r^2}{r^2+y^2}+\frac{y^2(1-r^2)}{(1+y^2)(r^2+y^2)}
 =\frac1{1+y^2}.
$$
Tonelli's theorem first gives the identity for nonnegative functions, then subtraction gives it whenever $P_1|b|<\infty$. In particular $\int\widetilde w=2aB$.

For $\Re q>0$ put
$$
 K(r,q)=\log\left|\frac{r+q}{r-q}\right|,\qquad
 D(q)=BK(1,q)-\int K(r,q)\,d\mu(r).
$$
This is the half-plane Green kernel evaluated at a real point. For $0<q<1$, differentiate the logarithmic potential in principal value, subtracting the locally smooth density at $q$. Combining the fractions and taking the imaginary boundary value of $M$ gives
$$
 \begin{aligned}
 D'(q)&=\frac{2B}{1-q^2}-2\,\mathrm{pv}\int_0^1
 \frac{r^2G(r)R(r)}{(r^2-q^2)\sqrt{1-r^2}}\,dr\\
 &=-\frac{2q^2}{1-q^2}\,\mathrm{pv}\int_0^1
 \frac{H(r)R(r)}{r^2-q^2}\,dr
 =\frac{\pi q}{1-q^2}\Im M(q+i0)>0 .
 \end{aligned}
$$
The density belongs to $L^{3/2}$, so the integrated logarithm is continuous even at the endpoints by local $L^3$ continuity of translated logarithms. Thus $D(0)=0$ and $D(q)\to+\infty$ at 1. Off the segment in the right half-plane, $D$ is harmonic, zero on the imaginary axis and uniformly small at infinity. Apply the minimum principle on truncated domains and then its strict form. We obtain $D(q)>0$ throughout the open half-plane, interpreting the value at 1 as infinite.

Now take any admissible $F$ with finite power integral. Plancherel-Polya boundedness and the Bernstein growth estimate give $|F(z)|\le C_F e^{|\Im z|/p}$. Set
$$
 A(s)=F(a\sqrt{1-s^2})F(-a\sqrt{1-s^2}),\qquad U(s)=\tfrac p2\log|A(s)|.
$$
Evenness of the product makes $A$ entire, with $A(1)=1$. Since $|1-s^2|\le1+|s|^2$, the imaginary part of the square root has modulus at most $\Re s$ in the right half-plane. Hence $e^{-2as/p}A(s)$ is bounded there. Half-plane factorization gives
$$
 U(r)-\log G(r)=P_r b-V(r),\qquad
 b(y)=U(iy)-\log|G(iy)|.
$$
Here $b$ is even with $P_1|b|<\infty$. To see the form of $V$, divide the bounded analytic function by its Blaschke product. Subtract its remaining logarithmic modulus from a constant upper bound and represent the resulting positive harmonic function by a boundary measure and a linear term. The absolutely continuous part gives the boundary logarithm, which is integrable against harmonic measure at 1. The omitted nonnegative terms in $V$ are the zero kernels $K(r,q)$ with weight $p/2$ per multiplicity, a multiple of $r$, and a positive mixture of $r/(r^2+t^2)$ from any singular part.

For each such term $\int V\,d\mu\le BV(1)$. For the zero kernels this was just proved. The linear kernel leaves $\int_0^1 HR\,dr$ and the boundary kernel leaves
$$
 \frac{t^2}{1+t^2}\int_0^1\frac{H(r)R(r)}{r^2+t^2}\,dr
$$
for $t\ne0$, with zero remainder by direct subtraction at $t=0$. Tonelli's theorem applies to the positive sums. Since $P_1b=V(1)$, the measure identity yields
$$
 \frac1{2a}\int\widetilde w(X)\log\frac{|F(X)|^p}{w(X)}\,dX
 =B V(1)-\int V\,d\mu\ge0 .
$$
The positive part is integrable by boundedness of $\widetilde w/w$ and $\log^+ t\le t$. The identity for the symmetrized logarithm then controls the negative part on both half-axes.

## Passing from a continuous phase to zeros

Define $N(t)=0$ on $[0,a]$ and $N(t)=\phi(\sqrt{t^2/a^2-1})/\pi$ above $a$. The phase integral gives $N(t)\le t/\pi$ and $N(t)=t/\pi-1+O(1/t)$ at infinity. Differentiating the integral for $\phi$ is justified by the integrable majorant $\theta(u)/u^2$. The derivative is bounded. Since the derivative of $\sqrt{t^2-a^2}$ decreases, the largest increment occurs next to $a$, giving
$$
 N(t+h)-N(t)\le C(h+\sqrt h),\qquad t\ge0,\ h>0.
$$
For $\Im z>0$ we claim
$$
 \mathcal W(z)=\int_a^\infty \log(1-z^2/t^2)\,dN(t)
 =g(\sqrt{1-z^2/a^2})-g(1).
$$
Use the logarithm real on the positive imaginary axis and the root with positive real part. The integral converges by $\int t^{-2}\,dN<\infty$ and extends continuously to the boundary. Indeed the integral of a local logarithmic singularity on a ball of radius $\epsilon$ is $O(\sqrt\epsilon(1+|\log\epsilon|))$ by the increment bound and layer integration. The imaginary boundary values on $X>a$ are $-\pi N(X)$ on both sides, since the root approaches the negative imaginary axis. The values agree by symmetry on the negative ray and vanish in the gap. Reflect the difference to an entire function. For $t>2|z|$ the logarithm is $O(|z|^2/t^2)$. Elsewhere split its real part into $\log|t-z|+\log|t+z|-2\log t$, using the local bound at distances below 1. This gives growth $O((1+|z|)\log(2+|z|))$ for the difference. It is therefore affine, real on both axes and zero at zero. This proves the claim, including
$$
 \log w(X)=\int_a^\infty\log|1-X^2/t^2|\,dN(t).
$$

Choose $t_j$ by $N(t_j)=jp$ for $j\ge1$ and let $F_p(z)=\prod_{j\ge1}(1-z^2/t_j^2)$. As $t_j\ge\pi jp$, the Euler product bounds its modulus by $\sinh(|z|/p)/(|z|/p)$. It is admissible in type and normalization. Write $dN_p=p\sum_j\delta_{t_j}$. Then $|N_p-N|\le p$.

For $X\ge0$ and $0<p<1/2$ define
$$
 \ell(t)=\log|1-X^2/t^2|,\quad L=\log(4(2+X)/p^2),\quad k=\max(\ell,-L).
$$
The variation of $k$ on $[a,\infty)$ is at most $2L+\log(1+X^2/a^2)$ by its two monotonicity intervals. Integration by parts bounds $\int\ell\,dN_p$ above by $\int k\,dN$ plus $p$ times this variation. For $v\ge L$, $\ell<-v$ implies $|t-X|\le2Xe^{-v}$. Thus
$$
 \int(k-\ell)\,dN\le C\int_L^\infty(Xe^{-v}+\sqrt X e^{-v/2})\,dv=O(p)
$$
uniformly. By symmetry for all real $X$ we get
$$
 |F_p(X)|^p\le w(X)\exp\{Cp(1+\log(1/p)+\log(2+|X|))\}.
$$
For small $p$ the right side is integrable. Using $e^u-1\le u e^u$ for $u\ge0$ and the quadratic decay of $w$ gives $I_p\le\int w+O(p\log(1/p))$.

## The value and stability

With $R=1$ the logarithmic bound and $\log t\le t-1$ imply $\int |F|^p\ge J:=\int w=2aB$. The product construction gives $\lim_{p\downarrow0} I_p=J$. In particular
$$
 c_0=\frac{\pi}{aB},\qquad B=\int_0^1\frac{G(r)}{\sqrt{1-r^2}}\,dr .
$$
The scalar inequality $t-1-\log t\ge(\sqrt t-1)^2$ also yields
$$
 \int (|F|^{p/2}-\sqrt w)^2\le \int|F|^p-J.
$$
Consequently every asymptotically optimal family has power densities converging in $L^1$ to $w$ by Cauchy-Schwarz. Equality for finite $p$ forces $|F|^p=w$ everywhere by continuity. There are then no real zeros and, by strict positivity of the Green remainder, $A$ has no zeros in the right half-plane. Any nonreal zero $z$ of $F$ would give such a zero through $s^2=1-z^2/a^2$. Hadamard factorization would now make $F$ the exponential of an affine polynomial, incompatible with integrability. The infimum is attained by normal families, since the fixed-type point bound controls real suprema of a minimizing sequence and Fatou's lemma applies. Hence $2\mathcal C_p/p<c_0$ for every fixed $p>0$.

## Additional arguments and certificates

### [A229](../../articles/PC-ESP-01-A229/paper.md)

### Eliminating the integral

As $x=\sqrt{1-s^2}\to0$ from the fourth quadrant, $T(x)=\alpha x+O(x^3)$ implies $e^{-\zeta(s)}=1+i/(\alpha x)+O(x)$. The function $M=xG e^{-\zeta}$ therefore tends to $i/\alpha$ as $s\to1$. Its Cauchy integral in the appendix at $s=1+i\epsilon$ tends to $2iI/\pi$, since $|r^2-(1+i\epsilon)^2|\ge1-r^2$ permits dominated convergence. Thus
$$
 I=\frac{\pi}{2\alpha},\qquad c_0=\frac{\alpha}{c}=2B_0^2=\frac{2b^2}{c^4K^2}.
$$
For $x>1$ write $X=ax$ and $\phi=\pi N(X)$. The boundary formula and the Wronskian yield
$$
 T(x)=-\tfrac12\cot(\phi/2)-i/2,\qquad
 T'(x)=\frac{\alpha}{y(x)^2},\qquad
 x^2 w(X)=\frac{y(x)^2}{4\alpha^2\sin^2(\phi/2)}.
$$
Differentiate the cotangent expression to get $d\phi/dx=1/(\alpha x^2 w(X))$. Continuity of the positive weight and analyticity of the phase extend the identity through the poles. Hence
$$
 \pi N'(X)=\frac{2}{c_0 X^2 w(X)}\quad(X>a),\qquad
 \int_{|X|>a}w(X)\,dX=\frac4{\pi c_0}\int_a^\infty\frac{dX}{X^2 N'(X)} .
$$
Since $w(a)=v(1)^2=1/b^2$ by the Wronskian, $N'(a+)=d/a$. The differentiated Laurent expansion gives $\pi N'(X)\to1$, so $w(X)\sim2/(c_0 X^2)$. On the gap, $v(x)=x-(c^2+d)x^3/6+O(x^5)$, giving the central curvature in the type-one scaling,
$$
 \beta=-(\log w)''(0)=G'(1)/a^2=\frac{c^2+d}{6c^2}.
$$

### [A229](../../articles/PC-ESP-01-A229/paper.md)

### Endpoint certificate and interpretation

For the selected eigenfunction $b=1/S$ and $K=2U_0/S$. The integral-free formula is
$$
 \boxed{\displaystyle c_0=\frac1{2c^4U_0^2}} .
$$
Thus the same recurrence that tests $P'(1)=0$ also gives the limiting value. The only spectral constraints to bracket are the derivative condition and the scalar equation. There is no numerical quadrature.

Run **node 139A-verify-short.cjs** in the [A229 code directory](../../articles/PC-ESP-01-A229/code/README.md) for $N=256$ or **node spectral-precision.cjs** for $N=640$. Both require only Node.js. The longer run verifies 90 common decimal places for $c,d,K,c_0,\beta$ by comparison of the two integer quotients after rescaling. To display shorter rigorous bounds, set
$$
 \begin{aligned}
 c_*&=1.141906025241765477340998633268404748378270268,\\
 \beta_*&=0.224734779463564726158534815550227371289957271 .
 \end{aligned}
$$
Both $c_0-c_*$ and $\beta-\beta_*$ lie strictly between zero and $10^{-45}$. The companion odd-solution computation uses the same spectral rectangle, so the agreement tests only the subsequent evaluation. The curvature here is for the logarithm of the continuous power profile.

## Attribution within the study

**A225 and A227.** The second coefficient in A227 uses the normalized limiting map and quantization convention of A225. The asymptotic statement provides no certified rate for the remainder.

**A225 and A229.** The expression without integrals in A229 starts from the map and phase in A225. The endpoint calculation evaluates the same constant.

**A227 and A228.** Selection of the prolate ground state and the integral involving the odd solution give the limiting profile in A227. The numerical precision in A228 concerns that evaluation. The quadratic remainder has its own estimate.

## Related material

These articles in the same volume share arguments or background with this study.

- [A017 · A conformal dual estimate for evaluation on the imaginary axis](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A017/paper.md)
- [A020 · Two trial estimates and the all-height comparison up to exponent 1/18](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A020/paper.md)
- [A021 · Convexity of the phase density and the all-height bound up to exponent 1/8](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A021/paper.md)
- [A236 · Endpoint asymptotics and the velocity of individual Paley-Wiener zeros](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A236/paper.md)
