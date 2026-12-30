# Two-sided integer enclosures for the small-exponent Paley-Wiener limit

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A226

We prove
$$
 1.14190602524176547<c_0<1.14190602524176549 .
$$
A trigonometric polynomial supplies the phase and a second weight gives a quadratic bound on the residual. This calculation does not require the numerical solution of a conformal mapping problem. The continuous comparison and the zero construction from [companion note PC-ESP-01-A225](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A225/paper.md) are proved below with the modified density.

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

## A finite phase

The command **node verify-137.cjs** uses the vector of 48 decimal integers stored in the script. Divide these by $10^{16}$ to define $q_1,\ldots,q_{48}$. No fitting step is required. Write $m=2k+1$, with sums from $k=0$ to $48$ unless restricted. Put
$$
 \begin{aligned}
 q_0&=\pi/2-\sum_{k=1}^{48}(-1)^k q_k,\qquad
 a=1+\sum(-1)^k m q_k,\qquad \sigma=\sum q_k,\\
 Q(r)&=\sum q_k U_{m-1}(r),\qquad S(r)=\sum q_k T_m(r).
 \end{aligned}
$$
Use Chebyshev polynomials of the second and first kinds respectively. With $v=\sqrt{1-r^2}$, set $\theta(r)=\pi/2-vQ(r)$ on $[0,1)$ and $\theta(r)=\pi$ on $(1,\infty)$. Integer intervals verify
$$
 q_0>1,\quad 2<a<3,\quad \sum_{k>0}m^2|q_k|<1/2,\quad
 \sum m|q_k|e^{0.08m}<1.9.
$$
Since $|T_m(r)|\le mr$ for odd $m$ by the multiple-angle sine bound, $v\theta'(r)=\sum m q_kT_m(r)>0$ for $0<r<1$. The phase starts at zero, is $O(r^2)$ there and tends to $\pi/2$ at 1. Substitution $r=\sin u$ and the finite cosine expansion of $\sin(mu)/\sin u$ give $\int_0^1 T_m(r)/(rv)\,dr=(-1)^k\pi/2$. Integrating by parts and including the jump at 1 yields
$$
 \frac2\pi\int_0^\infty\frac{\theta(t)}{t^2}\,dt=a.
$$
Define
$$
 \zeta(s)=as-\frac{2s}{\pi}\int_0^\infty\frac{\theta(t)}{t^2-s^2}\,dt,\qquad
 \phi(y)=\Im\zeta(iy).
$$
Then $\phi(y)/y$ increases strictly from zero to $a$, its derivative being positive on the open ray. Also $\phi(y)=ay-\pi+O(1/y)$ at infinity. We need no univalence assumption for this choice.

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

## Correcting the inner weight

For odd $m$ and $0<r<1$ one has
$$
 \frac r\pi\,\mathrm{pv}\int_{-1}^1
 \frac{\sqrt{1-t^2}U_{m-1}(t)}{t^2-r^2}\,dt=-T_m(r).
$$
Indeed the Cauchy transform of $\sqrt{1-t^2}\,dt/\pi$ with denominator $z-t$ equals $z-\sqrt{z^2-1}$, using the branch decaying after subtraction. Multiplication by $U_{m-1}$ gives the $m$th power of this transform by the three-term recurrence and orthogonality. Split the displayed kernel into two simple fractions and take boundary real parts. Applying this identity to $\zeta$ gives $\Re\zeta(r+i0)=ar-\operatorname{atanh}r-S(r)$.

Define
$$
 R(r)=\frac{\sin(vQ(r))}{v}(1+r)e^{S(r)-ar},\qquad
 H(s)=\sqrt{1-s^2}G(s),\qquad M(s)=H(s)e^{-\zeta(s)}.
$$
Use the positive root on the imaginary axis. The continuous endpoint value of $R$ at 1 is positive since $Q(1)=\sum m q_k>0$. The phase bound gives positivity elsewhere. On $(0,1)$ the boundary values satisfy $\Re M=HR$ and $\Im M>0$. Integrating the constant part $\pi/2$ of $\theta$ in the formula for $g-\zeta$ gives, after reflection,
$$
 M(s)=\frac{i e^{-g(1)}}s
 \exp\left(-\frac2\pi\int_0^1
 \frac{t\sqrt{1-t^2}\,Q(t)}{t^2-s^2}\,dt\right).
$$
After $u=t^2$ the density apart from the factor $1/2$ is $\sqrt{1-u}\,Q(\sqrt u)$. At zero its constant part $\pi/2$ cancels the pole of the prefactor after exponentiation. Its remainder is $O(u)$ there and the full density vanishes at 1 with a square root. These endpoint estimates give a bounded transform, with real part zero on both outer rays. Since $M(iy)=\sqrt{1+y^2}|G(iy)|$ and $M$ decays at infinity, the Poisson representation is
$$
 M(s)=-\frac{2is}{\pi}\int_0^1\frac{H(r)R(r)}{r^2-s^2}\,dr,\qquad \Im s>0.
$$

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

Let $F$ be entire of type at most $1/p$, with $F(0)=1$ and $\int |F|^p<\infty$. Plancherel-Polya boundedness and the Bernstein growth estimate give $|F(z)|\le C_F e^{|\Im z|/p}$. Set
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

## From a small residual to two bounds

Apply $\log u\le u-1$ to $u=|F|^p/\widetilde w$. The logarithmic comparison gives $\int|F|^p\ge\int\widetilde w-\int\widetilde w\log(\widetilde w/w)$. Using $R\log R-R+1\le(R-1)^2$ and the product upper bound we obtain
$$
 \int w-\int_{|X|<a}w(R-1)^2\le\frac{2\pi}{c_0}\le\int w .
$$
Here $R$ is evaluated at $r=\sqrt{1-X^2/a^2}$. The two representations of $M$ at $1+i0$ give $2B/\pi=\exp(L-g(1))$ with $L=(2/\pi)\int_0^1 tQ(t)/\sqrt{1-t^2}\,dt$. Dominated convergence along $1+i\epsilon$ follows from $|r^2-(1+i\epsilon)^2|\ge1-r^2$. The expansion of $\sin(mu)/\sin u$ with $t=\cos u$ gives $\int_0^1 U_{2k}(t)/\sqrt{1-t^2}\,dt=\pi/2$ and
$$
 g(1)=a-\log 2-\sigma+L,\qquad
 L=\frac2\pi\sum_k q_k\left(2\sum_{j<k}\frac{(-1)^j}{2j+1}+\frac{(-1)^k}{2k+1}\right).
$$
With $r=\sin z$ set
$$
 C=\int_0^{\pi/2}rG(r)(1-R(r))\,dz,\qquad
 W=\int_0^{\pi/2}rG(r)(1-R(r))^2\,dz .
$$
Since $\int w=2aB+2a C$, our numerical target is
$$
 a e^{\sigma-a}+\frac a\pi(C-W)\le\frac1{c_0}\le a e^{\sigma-a}+\frac a\pi C .
$$
For $0<r<1$ write $J_j=\int_0^{\pi/2}\cos(ju)/(r+\cos u)\,du$. The half-angle substitution and the cosine recurrence give
$$
 \begin{aligned}
 J_0&=\log((1+v)/r)/v,\qquad J_1=\pi/2-rJ_0,\\
 J_{j+1}&=2\sin(j\pi/2)/j-2rJ_j-J_{j-1}\quad(j\ge1),\\
 g(r)&=ar-\log(1+r)-\log r-\pi^{-1}\sum q_k(J_{m-1}-J_{m+1}).
 \end{aligned}
$$
For the last equation use $2\sin u\sin(mu)=\cos((m-1)u)-\cos((m+1)u)$. This eliminates nested quadrature.

## Controlling the integrations

We omit $0\le z<10^{-10}$. The moment identity for $\theta$ gives $g'(0)=0$ and direct differentiation gives $g''>0$ for positive real arguments, hence $G(r)\le1$ on $[0,1]$. On this short interval $|S(r)|\le1.9r$ and $v>0.99$, so $0<R<2$. Each omitted integral has modulus at most $5\cdot10^{-21}$.

Starting at $l=10^{-10}$, advance by $\min(l,1/16)$ and end the last of the 54 panels at $\pi/2$. Each center $b$ and half-length $h$ satisfies $h<1/31$ and $b>2.9h$. Use $z=b+h\xi$ on and inside the Bernstein ellipse $\xi=(4e^{it}+4^{-1}e^{-it})/2$. Then $0<\Re z<\pi$ and $|\Im z|<0.08$. Consequently $\Re r>0$ and $|r|,|\cos z|\le1.01$. Put $v=\cos z$, removing the singularity of $\sin(vQ)/v$ at $v=0$. The cosine formula for $T_m(\sin z)$ and the $m$ exponentials for $U_{m-1}(\sin z)$ give $|S|,|Q|<1.9$ by the weighted sum check. Thus
$$
 |R|\le1.9e^{1.01\cdot1.9}\,2.01 e^{1.9}<300,\qquad
 \Re g(r)\le3.03+\frac2\pi\int_0^1\frac{\theta(t)}t\,dt\le3.03+a-2<5.
$$
As $g(1)>0$, both integrands are analytic there and bounded by $10^8$.

Use the first Fejer rule with $n=56$ and $\alpha_j=(2j+1)\pi/(2n)$ for $0\le j<n$. Its nodes and weights on $[-1,1]$ are
$$
 x_j=\cos\alpha_j,\qquad
 w_j=\frac2n\left(1-2\sum_{l=1}^{n/2-1}\frac{\cos(2l\alpha_j)}{4l^2-1}\right).
$$
Discrete cosine orthogonality and $\int_{-1}^1 T_{2l}(x)\,dx=2/(1-4l^2)$ give exactness through degree 55. Weights sum to 2 and are positive since $2\sum_{l\ge1}(4l^2-1)^{-1}=1$. The Laurent expansion on the ellipse bounds Chebyshev coefficient $j>0$ by $2\cdot10^8\,4^{-j}$. Multiplying the sum of the tail from 56 by twice the total length gives error below $10^{-23}$. Widen each final integral by $10^{-20}$ to cover this and the omitted segment.

## Arithmetic certificate

A midpoint $m$ and radius $r$ denote $[(m-r)/D,(m+r)/D]$ with $D=10^{132}$. The script uses BigInt except for exact integer indices. It propagates the three product error terms with an allowance for truncation. In division with numerator $(x,r_x)$, denominator $(y,r_y)$ and $|y|>r_y$, set $m$ to $Dx/y$ truncated toward zero. Bounding the change of the quotient from its center gives the safe radius
$$
 2+\left\lfloor\frac{D r_x+(|m|+1)r_y}{|y|-r_y}\right\rfloor .
$$
The Machin formula $\pi=16\arctan(1/5)-4\arctan(1/239)$ and binary range reduction for $\log x=2\operatorname{atanh}((x-1)/(x+1))$ use 126 odd terms with argument at most $0.35$ in modulus. The tails are bounded by $0.35^{253}/(1-0.35^2)$. For $\exp$ divide the argument by 8, check modulus at most 1, use degree 80 and square three times. For sine use degree 117 at real arguments of modulus at most 4. The initial Taylor errors $3/81!$ and $4^{118}/118!$ and the odd-series tails are each below the allowance $10^{-108}$ applied before reconstruction.

The program bounds each arithmetic radius for $C,W$ by $10^{-23}$ before quadrature allowances. It checks positivity before taking reciprocals and compares untruncated integer endpoints. Useful diagnostic values are $a\simeq2.6307090501171112$, $C\simeq-4.4258881\cdot10^{-12}$ and $W\simeq2.4517453\cdot10^{-18}$. The trial value of $a$ belongs to the finite vector. It need not equal the conformal scale. The two diagnostics printed as truncated decimals are for inspection only.
