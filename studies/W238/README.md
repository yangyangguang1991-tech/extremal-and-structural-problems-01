# Zero separation, finite parts and interpolation at small exponents

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · W238 · First edition

The position of the real roots enters a finite-part estimate. Reproduction on Schwartz functions uses a separate endpoint argument, and the positive translated test applies below exponent one.

## Scope of the combined argument

In the lower comparison the error vanishes quadratically. After multiplication by the singular weight it is of order $\lvert x\rvert^p$ near zero, which is locally integrable for $p>0$. At $p=1$ the triangle inequality suffices. Interpolation uses its own exponent. The outer gap integral omits the central gap.

## Articles and computations

The notation and programs in the main text follow A238. Each article below links to its complete argument, sources and reproduction instructions.

- [A238 · Gap integrals, edge amplitudes and complete interpolation at small exponents](../../articles/PC-ESP-01-A238/README.md) · [Full text](../../articles/PC-ESP-01-A238/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A238/code/README.md)
- [A234 · Zero separation and reproducing formulas at all positive exponents](../../articles/PC-ESP-01-A234/README.md) · [Full text](../../articles/PC-ESP-01-A234/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A234/code/README.md)
- [A235 · Finite-part identities and uniform density of zeros in the nonconvex range](../../articles/PC-ESP-01-A235/README.md) · [Full text](../../articles/PC-ESP-01-A235/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A235/code/README.md)

## Main text

For $0<p<1$ we compute the integral of the reciprocal power density with an inverse-square weight on each complete gap between zeros away from zero. This identifies the amplitude of every translated sine limit and the leading constant in the Fourier edge law. A separate exponent $q$ governs finite completions of the zero set for interpolation. We give the exact open interval for completions and a quantitative obstruction for $q\le1$.

## Normalization and attribution

Let $\varphi(0)=1$ minimize $J=\int W$ on the line, where $W=|\varphi|^p$ and the competitors are entire of exponential type at most $\pi$. Write $Z=Z(\varphi)$, $d(x)=\operatorname{dist}(x,Z)$, $s=2/p$ and let $a_n$ denote the ordered positive zeros. We use evenness from [Ortega-Cerda, Radchenko and Seip, Theorem 1.1](https://arxiv.org/pdf/2612.21879#page=2). Their [Theorems 1.3 and 1.4](https://arxiv.org/pdf/2612.21879#page=3) establish analytic continuation after removal of edge powers and all-order asymptotics of the zeros. Their (3.1) and (3.2) give our $R$ and its equation. Their (3.15) and Lemma 3.5 imply the outer-gap identity. By (6.1) and (7.3), $\rho=\alpha_p$. Their (7.7) and (7.14) give the edge law and its derivative asymptotics. We give local proofs without the full zero asymptotics. Compare [Bondarenko, Ortega-Cerda and Seip](https://arxiv.org/pdf/2610.19132#page=2) for the convex range and [Brevig et al., Section 9.3](https://arxiv.org/pdf/2210.13922#page=58) for the conjectures. In particular Conjectures 9.12 and 9.13 are posed for $p>1$. The variation and density estimates from [companion note PC-ESP-01-A235](../../articles/PC-ESP-01-A235/paper.md) appear in the appendix. Compare also [companion note PC-ESP-01-A237](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A237/paper.md) and [companion note PC-ESP-01-A239](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A239/paper.md) for the related power-weight arguments.

Set
$$
 A=\pi\tan(\pi p/2),\qquad I_u=\int_0^1(\sin\pi t)^u\,dt\quad(u>-1),\qquad
 \rho^p=\frac{JI_{-p}}{2A}=\frac J{\pi^2pI_p}.
$$
The last equality follows from $I_u=\Gamma((1+u)/2)/(\sqrt\pi\,\Gamma(1+u/2))$ and reflection. All constants below may depend on $p$.

## An exact integral over every outer gap

For $\Im z>0$ define
$$
 S(z)=J/z+\int\frac{W(t)}{t-z}\,dt,\qquad R(z)=z^2S(z).
$$
The appendix proves that $\varphi'\in L^p$, $W'\in L^1$ and the roots are real, simple and separated with bounded gaps. The entire variation
$$
 h_z(t)=\frac{t}{t-z}\left(\varphi'(t)-\frac{\varphi'(z)}{\varphi(z)}\varphi(t)\right)
$$
vanishes at zero, has a removable pole and belongs to the same space. Using $h_z$ and $ih_z$ and dominating the difference quotients by $C_z(|W'|+W)$ as in the appendix yields
$$
 0=\int\frac t{t-z}\left(W'(t)-p\frac{\varphi'(z)}{\varphi(z)}W(t)\right)\,dt .
$$
Integrating by parts and combining the imaginary parts of the kernels gives
$$
 \left(\frac S{\varphi^p}\right)'=-\frac J{z^2\varphi^p},\qquad
 \Im R(x+iy)=\int\frac{yt^2 W(t)}{(t-x)^2+y^2}\,dt .
$$
Take any analytic branch in the upper half-plane. On each open gap away from zero the first identity gives local analytic continuation from above. The second gives $\Im S=\pi W$ there. Write $T=\Re S/W$. As $\varphi^p/W$ is constant on each gap, $T'=-J/(x^2W)$. At a simple root $a$ the first derivative in the display is $O(|z-a|^{-p})$, so the primitive has one common limit from both sides. The upper argument drops by $\pi$ as we cross the root from left to right. Hence
$$
 T(a-)+i\pi=e^{i\pi p}(T(a+)+i\pi).
$$
This gives $T(a+) = A$ and $T(a-)=-A$. Therefore for consecutive roots $a,b$ with $ab>0$,
$$
 \int_a^b\frac{dx}{x^2W(x)}=\frac{2A}{J}.
$$
The gap containing zero is excluded because of the pole there.

The appendix gives $W(x)\asymp d(x)^p Q(x)$ with $Q(x)=\int W(t)/(1+(x-t)^2)\,dt$. Here we used bounded gaps to remove a truncation at 1. The kernel changes by bounded factors on a gap. In distant gaps $x^2\asymp a^2$ and $\int_a^b d^{-p}=2^p(b-a)^{1-p}/(1-p)\asymp1$. Thus $Q(a)\asymp a^{-2}$. Simplicity on compact intervals completes the estimate
$$
 W(x)\asymp d(x)^p/(1+x^2).
$$

## Limits under translation

Let $P_y$ denote normalized Poisson extension. The nonnegative harmonic function $\pi y-\log|\varphi(x+iy)|$ has no singular boundary measure. Off the zeros it extends continuously and at the discrete zeros its growth is logarithmic, excluding atoms. A positive linear term would contradict exact type by real symmetry. Thus
$$
 \log|\varphi(x+iy)|=\pi y+P_y(\log|\varphi|)(x).
$$
On the boundary $\log|\varphi(t)|=-s\log|t+i|+\log d(t)+O(1)$. The function $\log d$ is bounded above and has uniformly bounded absolute integral on each unit interval. The first logarithm extends to $\log|x+i(y+1)|$. Hence
$$
 |\varphi(z)|\le C(1+|z|)^{-s}e^{\pi|\Im z|}.
$$
A matching lower bound holds outside fixed small disks about the zeros. For $y$ bounded below by a positive number, sum the unit-interval bounds against the Poisson kernel. For $0<y<r/2$ at distance at least $r$ from $Z$, split off $|t-x|\le r/2$, where $d(t)$ has a positive lower bound, and sum the remaining tail. Reflect below.

Put $\epsilon_n=\operatorname{sgn}\varphi'(a_n)$ and $F_n(z)=\epsilon_n a_n^s\varphi(a_n+z)$. The upper bound gives normality. Any limit $F$ has $F(0)=0$, $F'(0)>0$ by the real estimate near a root. Hurwitz's theorem and the gap bounds give simple real zeros $r_k$, $k\in\mathbb Z$, with $r_0=0$, converging in order from the translated zeros. Passing to the limit at each fixed point gives
$$
 |F(t)|\asymp\operatorname{dist}(t,Z(F)),\qquad
 |F(x+iy)|\asymp e^{\pi|y|}\quad(|y|\ge1)
$$
with uniform constants and an exponential upper bound everywhere.

## Why a limit repeats after one gap

Choose powers positive immediately to the right of zero. With $R_n(z)=R(a_n+z)$, integration from the root gives
$$
 \frac{R_n(z)}{F_n(z)^p}=(1+z/a_n)^2
 \left(A+i\pi-J\int_0^z\frac{(1+w/a_n)^{-2}}{F_n(w)^p}\,dw\right).
$$
Near the initial point $C|w|^{-p}$ dominates uniformly by convergence of the derivatives. Along the chosen subsequence in the upper half-plane the quotient tends to $Q_*(z)=A+i\pi-J\int_0^z F(w)^{-p}\,dw$ and $R_n\to R_*=Q_*F^p$. Since $t^2W(t)$ is bounded, the positive kernel formula and dominated convergence yield $\Im R_*=\pi P_y(|F|^p)(x)>0$. Thus $Q_*$ has no interior zeros. On $(r_k,r_{k+1})$,
$$
 Q_*(t)=e^{ik\pi p}(T_*(t)+i\pi),\qquad T_*'=-J/|F(t)|^p.
$$
Continuity of the primitive through each root gives the same endpoint values $A,-A$ for $T_*$, excluding boundary zeros of $Q_*$.

Let $\Psi=-i\log Q_*$ with $\Re\Psi(0)=\arg(A+i\pi)$. Then $\Psi'=iJ/R_*$ has positive real part, so integration on segments gives univalence. The boundary image is a continuous periodic graph. On gap $k$ the real coordinate $u$ increases from $(1-p)\pi/2+k\pi p$ to $(1+p)\pi/2+k\pi p$ and the height is $L(u)=\log\sin(u-k\pi p)-\log\pi$. These intervals cover the line without overlaps of interiors.

We have $c\min(1,y^p)\le\Im R_*\le C$. For the lower bound integrate on $[x-y,x+y]$, where separation leaves a fixed proportion at distance at least $c_1\min(1,y)$ from the zeros. Thus $|\Psi'|\le C(1+y^{-p})$, integrable down to height zero. On every horizontal line the real coordinate still increases from negative to positive infinity, and convergence to the boundary values is uniform as $y\downarrow0$. Along the unique curve $x(y)+iy$ at real image coordinate $u$,
$$
 \frac{d}{dy}\Im\Psi=\frac{|\Psi'|^2}{\Re\Psi'}=\frac J{\Im R_*}\ge c_2>0 .
$$
Hence the image is the entire region above the graph.

The map $\Psi^{-1}\circ(\Psi+\pi p)$ is an upper half-plane automorphism. A finite real pole would send a vertical approach to height tending to infinity, impossible since the image height under $\Psi$ is at least $\min L+c_2 y$. A finite real fixed point is excluded by continuity and the nonzero translation. The automorphism is therefore translation by some $\ell>0$ and sends each $r_k$ to $r_{k+1}$. Hadamard factorization gives $F=C e^{dz}\sin(\pi z/\ell)$. Reality and boundedness on the line give $d=0$, and vertical growth forces $\ell=1$. The positive derivative gives $C>0$. Integration on $(0,1)$ yields $J C^{-p}I_{-p}=2A$. Thus all limits are $\rho\sin\pi z$. In particular $a_{n+1}-a_n\to1$ and $a_n^s|\varphi'(a_n)|\to\pi\rho$.

## The imaginary axis and the spectral edge

Put $g(t)=\log(|t|^s|\varphi(t)|)$. Its absolute integral on unit intervals is uniformly bounded. Changing variables linearly on successive positive gaps, the pointwise convergence just proved and domination by $C+|\log u|+|\log(1-u)|$ for $0<u<1$ give
$$
 \int_{a_n}^{a_{n+1}}g(t)\,dt\longrightarrow
 \int_0^1\log(\rho\sin\pi u)\,du=\log(\rho/2).
$$
The last identity follows from the double-angle formula. Since the gaps tend to 1 and $\varphi$ is even, the primitive of $g-\log(\rho/2)$ from zero is $o(|t|)$ at both ends. Integrating by parts against $Y/(\pi(t^2+Y^2))$ gives $P_Yg(0)\to\log(\rho/2)$. The integral of $|t|$ times the absolute kernel derivative is bounded independently of $Y$ and the derivative tends to zero on compact intervals. Now $P_Y(\log|t|)(0)=\log Y$ and $\varphi(iY)>0$ by reality, evenness and absence of nonreal zeros. Thus
$$
 e^{-\pi Y}Y^s\varphi(iY)\to\rho/2.
$$

Use $B(\xi)=\int\varphi(x)e^{-ix\xi}\,dx$ with inverse factor $1/(2\pi)$. The bound in the complex plane gives $\varphi\in L^1\cap L^2$, spectral support in $[-\pi,\pi]$ by Paley-Wiener, and continuity of $B^{(j)}$ for every integer $0\le j<s-1$. We will not assume the sign of the spectrum. Set $B_h(t)=h^{1-s}B(-\pi+ht)$. On $0\le t\le T$ take $D>T$ and the backward difference of order $k>s-1-j$ with step $Dh$ in the frequency variable. Only the term at the original point survives because all shifted points are outside the support. Its Fourier multiplier gives
$$
 |B_h^{(j)}(t)|\le C\int_0^\infty v^{j-s}\min(1,Dv)^k\,dv<\infty
$$
after $v=h|x|$. For a difference of two arguments there is an extra factor at most $2\min(1,|t-t'|v)$. Dominated convergence gives equicontinuity. Taking $T=1$ and replacing $h$ by $ht$ gives the global bound $C_j t^{s-1-j}$ for $t\ge0$, including zero by continuity.

Along any sequence $h\downarrow0$ one can extract a subsequence converging locally uniformly together with these derivatives. For $\lambda>0$ the inverse formula gives
$$
 \int_0^\infty e^{-\lambda t} B_h(t)\,dt=
 2\pi h^{-s}e^{-\pi\lambda/h}\varphi(i\lambda/h)
 \to\pi\rho\lambda^{-s}.
$$
The global bound permits passage under the integral. Uniqueness of Laplace transforms forces the common limit $\pi\rho t^{s-1}/\Gamma(s)$. Thus the full family and its indicated derivatives converge. At $t=1$ we obtain
$$
 B^{(j)}(-\pi+h)=(-1)^j B^{(j)}(\pi-h)
 \sim\frac{\pi\rho}{\Gamma(s-j)}h^{s-1-j},\qquad 0\le j<s-1.
$$
In particular the spectrum is positive and decreases toward each endpoint locally. No derivative of order $s-1$ across the endpoints is asserted when this order is integral. By Plancherel, the spectrum extended by zero is in $H^\beta(\mathbb R)$ exactly when $\beta<s-1/2$. For necessity integrate on the central portions of successive gaps using the two-sided real-axis estimate.

## Finite completions with a different sampling exponent

Adjoin any $m\ge0$ distinct new real points $B_0$ to $Z$, obtaining $\Lambda$. Put $G(z)=\varphi(z)\prod_{b\in B_0}(z-b)$. For $0<q<\infty$ let $PW_\pi^q$ have the same type constraint and finite unweighted $q$th power integral. Its subspace vanishing on $\Lambda$ consists of zero and
$$
 G P,\qquad P\text{ a nonzero polynomial},\qquad \deg P<s-m-1/q .
$$
Indeed boundedness on the line and the complex lower estimate outside small disks give the entire quotient growth $O((1+|z|)^{s-m})$. The maximum principle fills in the disks and Cauchy estimates give a polynomial. The real bound, with the middle of each gap for the reverse direction, gives exactly the strict cutoff. Equality leads to logarithmic divergence. In particular for $q=p$ and $B_0=\{0\}$ the dimension is $\lceil1/p\rceil-1$.

All roots are simple and the gaps remain bounded above and below. Consequently
$$
 w_q(x)=\left(\frac{|G(x)|}{\operatorname{dist}(x,\Lambda)}\right)^q
 \asymp(1+|x|)^{q(m-s)} .
$$
At roots use continuous limiting values. For $1<r<\infty$ this weight lies in $A_r$ precisely if $-1<q(m-s)<r-1$. For $A_1$ the upper inequality becomes $q(m-s)\le0$. On intervals farther from zero than their length, the maximum and minimum of the model weight are comparable. Other intervals lie in centered intervals of comparable size, where integration of the power and its reciprocal power gives the stated conditions, with logarithmic divergence of the average product at the excluded equalities. For $A_1$ compare the average with the infimum. With $m=1$ and $q=p$ the exponent is $p-2<-1$.

By [Lyubarskii and Seip, Theorem 1, condition (iii')](https://arxiv.org/pdf/math/9511212#page=5), for $1<q<\infty$ the sequence is complete interpolating for $PW_\pi^q$ exactly when
$$
 s-1/q<m<s+1-1/q .
$$
Indeed the sequence is real and separated. The symmetric truncations give $G$ up to a constant by the paired Hadamard product of $\varphi$, with the factor $z$ at zero if needed. Its type is exactly $\pi$. The remaining condition is $w_q\in A_q$. There is one possible count $\lceil s-1/q\rceil$ unless $s-1/q$ is integral, when neither endpoint is allowed.

## Failure of surjectivity for small sampling exponents

For $0<q\le1$ even surjectivity onto $\ell^q(\Lambda)$ fails for every finite completion. The general absence of complete interpolating sequences is discussed in [Lyubarskii and Seip, Section 1](https://arxiv.org/pdf/math/9511212#page=2). Gaps tend to one on both tails, so a finite completion has upper uniform density one. Thus non-surjectivity also follows from [Flornes, Theorem 2.2](https://ddd.uab.cat/pub/pubmat/pubmat_a1998v42n1/pubmat_a1998v42n1p103.pdf#page=2), which requires density below one. We quantify the cost of single-point data. Sampling is bounded by the Plancherel-Polya inequality. Indeed apply the submean inequality on disjoint small disks about the points and sum horizontal slices using the Poisson majorants for $|e^{\pm i\pi z}f(z)|^q$ in the respective half-planes. These majorants follow from the bounded analytic functions there and their boundary data. The fixed-type point bound and Bernstein growth give compact convergence of every Cauchy sequence in $PW_\pi^q$, and Fatou gives convergence in power integral to the entire limit. Thus the open mapping theorem for complete metrizable vector spaces would give solutions of uniformly bounded cost for each unit coordinate.

For a positive zero $\lambda\to\infty$ such a solution must be
$$
 f_\lambda(z)=\frac{G(z)P_\lambda(z)}{G'(\lambda)(z-\lambda)},\qquad
 P_\lambda(\lambda)=1 .
$$
The preceding division argument with one removed factor bounds the polynomial degrees independently of $\lambda$. For $1\le R\le\lambda/4$ the real bounds and their derivative limits give
$$
 \begin{aligned}
 \int_{\lambda+R}^{\lambda+2R}|f_\lambda|^q
 &\gtrsim R^{1-q}\int_1^2\operatorname{dist}(\lambda+Rt,\Lambda)^q
             |P_\lambda(\lambda+Rt)|^q\,dt\\
 &\gtrsim R^{1-q}.
 \end{aligned}
$$
The rescaled polynomial takes value 1 at zero. Its supremum on $[1,2]$ has a uniform positive lower bound by finite-dimensional norm equivalence, and its derivative is bounded by a fixed multiple of that supremum. Thus the modulus exceeds half the supremum on an interval of fixed positive length. Deleting small neighborhoods of the samples leaves a fixed positive portion there since only $O(R)$ samples meet the enlarged interval and each deleted neighborhood has rescaled length $O(1/R)$ times its radius. Summing disjoint dyadic shells costs at least a constant times $\lambda^{1-q}$ for $q<1$ and $\log\lambda$ for $q=1$, a contradiction.

## Appendix on separation and the real-axis estimate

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

For $p\ge1$ the distribution is tempered by boundedness of $\varphi$. The same variation works by the triangle inequality at $p=1$ and by ordinary $L^p$ differentiation and Holder's inequality above one. This completes the proof for every positive exponent. Separation here is qualitative.

## A positive test excludes long gaps

Return to $0<p<1$. Take a nonnegative real Schwartz function $k$ of type at most $\pi$, positive near zero, for example the square of the inverse Fourier transform of a nonzero even nonnegative smooth function compactly supported in $(-\pi/2,\pi/2)$. Suppose gaps of length $2R\to\infty$ have midpoints $c$. Put $\beta=(1-p)/p$. Reproduction gives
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

## Attribution within the study

**A234 and A235.** A234 gives the lower comparison and the endpoint argument for $p\ge1$. The positive translated test in A235 applies below one. The cited prior asymptotics of zeros imply qualitative separation.

**A234 and A238.** Both results use root separation. A234 includes the argument in the convex range. The edge amplitude calculation applies only to the stated derivative orders.

**A235 and A238.** A238 gives the finite-part and long-gap tests. The reciprocal integrals omit the central gap. The interpolation criterion uses a separate sampling exponent.
