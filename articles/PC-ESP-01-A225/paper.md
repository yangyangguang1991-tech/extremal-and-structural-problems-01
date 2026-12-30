# A conformal formula for the small-exponent limit of point evaluation

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544)  /  [Article record](README.md)  /  PC-ESP-01-A225

We express the limiting point-evaluation constant as $\pi/(aB)$, where a three-point normalized conformal map fixes $a$ and one real integral fixes $B$. The same construction gives a global logarithmic inequality and an $L^1$ limit for near-optimal power densities. No extremization remains in the formula. It need not reduce to a finite combination of elementary values.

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

Define $N(t)=0$ on $[0,a]$ and $N(t)=\phi(\sqrt{t^2/a^2-1})/\pi$ above $a$. The phase integral gives $N(t)\le t/\pi$ and $N(t)=t/\pi-1+O(1/t)$ at infinity. Differentiating the integral for $\phi$ is justified by the integrable majorant $\theta(u)/u^2$. The derivative is bounded. Since the derivative of $\sqrt{t^2-a^2}$ decreases, the largest increment of this square root occurs next to $a$, giving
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
