# Variation of weighted extremal zeros and their spacing

[Yang-Guang Yang](https://orcid.org/0000-0001-9236-7544) · W245 · First edition

The harmonic comparisons describe root motion as the power varies at fixed weight. The spacing argument also tracks changes in the weight.

## Scope of the combined argument

At $p=2+\alpha$ the displacement is zero and the sinc identity replaces the two strict inequalities. Differentiation in $p$ holds $\alpha$ fixed and differentiation in $\alpha$ holds $p$ fixed. Motion of an individual root does not determine the change of an adjacent gap.

## Articles and computations

The notation and programs in the main text follow A245. Each article below links to its complete argument, sources and reproduction instructions.

- [A245 · Monotone spacing and sharp bounds for the zeros of weighted extremizers](../../articles/PC-ESP-01-A245/README.md) · [Full text](../../articles/PC-ESP-01-A245/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A245/code/README.md)
- [A244 · Motion of individual positive zeros with the exponent](../../articles/PC-ESP-01-A244/README.md) · [Full text](../../articles/PC-ESP-01-A244/paper.md) · [Code and evidence](../../articles/PC-ESP-01-A244/code/README.md)

## Main text

Minimize $\int |F(x)|^p|x|^\alpha\,dx$ at $F(0)=1$ and type at most $\pi$, where $p>0$ and $\alpha>-1$. The positive zeros $\tau_j=\tau_j(p,\alpha)$ increase strictly with $\alpha$ and decrease strictly with $p$. Put $d=(2+\alpha)/(2p)-1/2$ and $\Delta_j=\tau_{j+1}-\tau_j$.

- For $p<2+\alpha$ one has $j<\tau_j<j+d$, and $\Delta_j$ decreases strictly to 1.
- At $p=2+\alpha$ one has $\tau_j=j$, with the normalized sinc extremizer.
- For $p>2+\alpha$ one has $j+d<\tau_j<j$, and $\Delta_j$ increases strictly to 1.

The slope in the model coordinate has a signed Stieltjes representation. This fixes the strict sign of the first inverse-power correction. We include the exponent comparison from [companion note PC-ESP-01-A244](../../articles/PC-ESP-01-A244/paper.md) and the complete construction of the weighted map.

[Brevig, Chirre, Ortega-Cerda and Seip, Conjecture 9.8](https://arxiv.org/pdf/2210.13922#page=58) ask for strict decrease of each unweighted positive zero as the exponent increases. Their inequalities near (9.4) address the location of the zeros. [Bondarenko, Ortega-Cerda and Seip](https://arxiv.org/abs/2610.19132) study high-index asymptotics. [Ortega-Cerda, Radchenko and Seip, Theorem 1.4](https://arxiv.org/pdf/2612.21879#page=3) give all-order expansions in the unweighted problem with $p=2$ covered by the explicit sinc function. Their [Section 6](https://arxiv.org/pdf/2612.21879#page=15) develops the periodic comparison map. We use a shift, a rotation and the composition in the inverse direction to compare distinct parameters. A high-index expansion by itself does not control every fixed index.

## The periodic comparison map

Use $m=1+\alpha>0$, $P=\pi p$, $\kappa=\pi/2$, $l=-m\pi/2$, $\beta_p=\kappa-P/2$, $c=(\kappa-l)/P=(m+1)/(2p)$ and $d=c-1/2$. In this comparison translate the extremal map of the appendix to $w_p=\omega-m\pi/2=u+iv$. Let $D_{p,m}$ be the first quadrant image and $Z_p=w_p^{-1}$. The axis is $u=l$. The lower arcs have centers $\kappa+nP$, $n\ge0$, and equation $v=\log\cos r$ with $r=u-\kappa-nP$. With $b=\min(P/2,\pi/2)$ they use $-b<r<b$ except that the first arc begins at $-\pi/2$. Endpoints with finite height are included in the boundary. On open arcs
$$
 \arg Z_p'(u+iv)=r
$$
since the rightward tangent has derivative $1-i\tan r$ and the inverse moves to the right on the real line.

For $t$ in the upper half-plane put
$$
 \begin{aligned}
 I_p&=\int_{-1/2}^{1/2}|\cos\pi s|^p\,ds,\\
 U_p^0(t)&=\int_{-1/2}^{1/2}\pi\cot(\pi(s-t))|\cos\pi s|^p\,ds,\\
 w_p^0(t)&=-i(\log U_p^0(t)-\log\pi-p\log\cos\pi t).
 \end{aligned}
$$
Use $0<\arg U_p^0<\pi$ and the logarithm of cosine real on the imaginary axis. Integrate by parts and use
$$
 (\tan\pi s-\tan\pi t)\cot(\pi(s-t))=1+\tan\pi s\tan\pi t .
$$
The odd integral vanishes, and the endpoint terms vanish because $p>0$. Thus
$$
 (U_p^0)'=-p\pi\tan(\pi t)U_p^0-p\pi^2I_p,\qquad
 (w_p^0)'=ip\pi^2 I_p/U_p^0.
$$
The latter derivative has positive real part. The map is univalent, $w_p^0(0)=\kappa$ and
$$
 w_p^0(t+1)=w_p^0(t)+P,\qquad w_p^0(-\bar t)=2\kappa-\overline{w_p^0(t)}.
$$
The cotangent and cosine expansions at height $y=\Im t\to\infty$ give
$$
 w_p^0(t)=\kappa+Pt+i\gamma_p+O_p(e^{-2\pi y}),\qquad
 (w_p^0)'(t)=P+O_p(e^{-2\pi y})
$$
for real $\gamma_p$, uniformly in the real coordinate.

Let $D_p^0$ denote this map's image. The lower arcs repeat in both directions with period $P$ and $-b<r<b$. Indeed the derivative of $U_p^0/(\pi\cos^p\pi t)$ is $-p\pi I_p/\cos^p\pi t$. At half-integers the integrable, logarithmic and power singularities give precisely the endpoint alternatives detailed for the extremal map in the appendix. Each horizontal line has full real image range by periodic translation. Along a fixed real image coordinate the image height increases to infinity by the derivative and the expansion. On the real boundary, for integers $n$ and $|s|<1/2$,
$$
 \begin{aligned}
 w_p^0(n+s)&=\kappa+nP+r_p(s)+i\log\cos r_p(s),\\
 \tan r_p(s)&=\pi p I_p\int_0^s(\cos\pi v)^{-p}\,dv .
 \end{aligned}
$$
This follows by integrating the quotient derivative starting at zero, where the quotient is $i$. The function $r_p$ is odd and its upper endpoint value is $b$.

## A common argument for the roots

Write $u_p^0=\Re w_p^0$ and
$$
 \mathcal T_p=\{t:\Im t>0,\ u_p^0(t)>l\},\qquad
 X_p(t)=Z_p(w_p^0(t)).
$$
This composition is defined on all of $\mathcal T_p$. To see the inclusion of images, for $p<1$ observe that $\log\sin u\le\log\cos(P/2)$ on $0<u<\beta_p$ along the extra part of the initial arc. For $p\ge1$ the negative adjacent model arc ends at $\pi-P\le0$. The actual domain contains every vertical line between $l$ and zero, including zero. In particular
$$
 \begin{aligned}
 D_p^0\cap\{u>\beta_p\}&=D_{p,m}\cap\{u>\beta_p\} &&(p\le m+1),\\
 D_p^0\cap\{u>l\}&=D_{p,m} &&(p\ge m+1).
 \end{aligned}
$$
For the second identity $\pi-P=2\beta_p\le l$. Every horizontal section of $\mathcal T_p$ is a rightward half-line containing the positive real coordinates, and $u_p^0(-1/2+iy)=\beta_p$. Thus the part $\Re t>-1/2$ of the upper half-plane lies in $\mathcal T_p$ if $p\le m+1$. For $p\ge m+1$ the inclusion reverses.

On $t>-1/2$ the composition extends to real boundary values even at positive half-integers. For $p<1$ corresponding finite corners coincide. For $p\ge1$ the unbounded lower channels over the positive roots coincide, and the inverse has the same limit throughout each channel by the appendix. The open central model arc on this interval also lies on the actual arc, including when $p>m+1$. Schwarz reflection now makes $X_p$ real analytic on $(-1/2,\infty)$ with strictly positive derivative. The first nonzero Taylor term at a real point must be positive linear because the upper half-disk maps into the upper half-plane. Consequently
$$
 X_p(j-1/2)=\tau_j(p,\alpha),\qquad j\ge1 .
$$
At the left endpoint $X_p(-1/2+)$ is positive for $p<1$, corresponding to $u=\beta_p$ on the initial arc, and zero for $p\ge1$.

## Normalization at infinity

The derivative limit in the appendix gives $Z_p'(l+iv)\to1/P$. Every point of the upper half-plane in the image coordinate belongs to the full image. Apply distortion on the disk of radius $v/2$ around $l+iv$, normalizing the univalent inverse at its center. The normalized derivative tends to one at bounded horizontal displacements as their relative size tends to zero. Hence the derivative limit is uniform on bounded $u$ ranges. Integration from the axis gives
$$
 \Re Z_p(u+iv)=(u-l)/P+o(1)\qquad (v\to\infty).
$$
For bounded $\Re t$ and large positive $\Im t$, the periodic expansion gives $\Re X_p(t)=\Re t+c+o(1)$ and $X_p'(t)\to1$.

Reflect $X_p$ to the right half-plane. Its positive real part has the representation for $x>0$
$$
 \Re X_p(x+iy)=a x+\frac1\pi\int_{\mathbb R}
 \frac{x\Re X_p(is)}{x^2+(s-y)^2}\,ds .
$$
There is no singular measure at a finite boundary point because the function extends there. The boundary values are bounded and tend to $c$ at both ends. The Poisson term tends uniformly to $c$ as $|x+iy|\to\infty$, by first discarding the uniformly small boundary error outside a fixed compact set, whose Poisson mass tends to zero. Its gradient tends to zero on $1+iy$ by interior estimates. Thus $X_p'(1+iy)\to1$ yields $a=1$. Since $u_p^0-P\Re t$ is bounded by monotonicity on horizontal lines and translation by one, $\Re t$ is bounded below on $\mathcal T_p$. The remaining approach to infinity therefore has bounded real coordinate. We have proved
$$
 \Re X_p(t)=\Re t+c+o(1)\qquad (|t|\to\infty,\ t\in\mathcal T_p)
$$
uniformly, as well as the Poisson representation with $a=1$.

## How the periodic map varies

We need three comparisons for $0<p<q$,
$$
 \begin{aligned}
 u_p^0(t)&>u_q^0(t) &&(\Re t<0,\ \Im t>0),\\
 \Im w_p^0(t)&\ge\Im w_q^0(t) &&(t\in\mathbb R\setminus(\mathbb Z+1/2)),\\
 V_p(y)&\le V_q(y) &&(y\ge0),\qquad w_p^0(iy)=\kappa+iV_p(y).
 \end{aligned}
$$
The beta integral gives $A=pI_p=2\Gamma((p+1)/2)/(\sqrt\pi\Gamma(p/2))$, with $0<A'/A\le1/p$ by strict log convexity of Gamma and decrease of $I_p$. We claim $0<\partial_p r_p(s)\le\pi$ for $0<s<1/2$. Put $b_0=\operatorname{arsinh}(\tan\pi s)$, $T=\tan r_p(s)$. Changing variables gives
$$
 T=A\int_0^{b_0}\cosh^{p-1}v\,dv,\qquad
 \partial_p r_p(s)=\frac{T A'/A+\int_0^T\log\cosh b_0(t)\,dt}{1+T^2},
$$
where $b_0(t)$ is the inverse of the first relation. Positivity is immediate. For $p\ge1$, $b_0(t)\le t/A$ and the derivative is at most $1/(2p)+1/(2A)\le1/2+\pi/4$.

For $p<1$ put $M=\tan(\pi p/2)$. At $T=M$ the numerator equals $\pi(1+M^2)/2$ by differentiation of the endpoint formula, legitimate since the extra endpoint logarithm is integrable for fixed $p<1$. The numerator is increasing and convex with value zero at zero. For $p\le1/2$ the upper bound at $M\le1$ suffices. For $1/2\le p\le5/6$ the chord bound is $\pi T(M+1/M)/2$ and $M+1/M\le4$.

For $5/6<p<1$ put $\delta=1-p$. If $T\ge M/\sqrt2$, use the endpoint bound. Otherwise for $0\le t\le T$,
$$
 \frac{\delta t}A\le\frac2{\pi A\sqrt2}\le\frac6{5\sqrt2}<0.85
$$
by $M\le2/(\pi\delta)$ and $A\ge5/(3\pi)$. Also $\cosh^{-\delta} b_0(t)=1-(\delta/A)\int_0^t\tanh b_0(v)\,dv\ge1-\delta t/A$. Since $-\log(1-u)\le5u/2$ up to $0.85$ by convexity and the endpoint bound, $\log\cosh b_0(t)\le5t/(2A)$. The derivative is therefore at most $1/(2p)+5/(4A)\le3/5+3\pi/4<\pi$.

By oddness of $r_p$ and the translation increment $n\pi p$, $u_p^0(t)$ is nondecreasing in $p$ on positive real non-half-integers. Indeed $n\pi$ offsets any negative derivative on an arc with $n\ge1$. The height decreases with $|r_p|$. The harmonic difference $u_q^0-u_p^0$ is bounded below in the first quadrant by the bounded periodic deviations, vanishes on the imaginary axis and has nonnegative boundary values almost everywhere. Map to the disk and apply Fatou to the difference plus a sufficiently large constant. The minimum principle gives strict positivity since the difference is nonconstant. Reflection gives the first comparison and $\mathcal T_q\subset\mathcal T_p$.

On the imaginary axis the formula for the derivative reduces to
$$
 V_p'(y)=\frac{\pi p I_p}{\mathcal P_y W_p^0(0)},\qquad W_p^0(s)=|\cos\pi s|^p ,
$$
where $\mathcal P_y$ denotes periodic Poisson averaging. The numerator strictly increases in $p$ and the denominator decreases. Since $V_p(0)=0$, this proves the last comparison.

The other symmetry line satisfies $w_p^0(-1/2+iy)=\beta_p+iB_p(y)$, with
$$
 (w_p^0)'(-1/2+iy)=B_p'(y)=\frac{\pi p I_p}{\mathcal P_y W_p^0(-1/2)}>0.
$$
The range of $B_p$ starts at $\log\cos(P/2)$ for $p<1$ and at negative infinity otherwise, ending at positive infinity. We also have $B_p''<0$. Indeed the denominator averages $|\sin\pi s|^p$ at zero using the probability kernel
$$
 K_y(s)=\frac{\sinh(2\pi y)}{\cosh(2\pi y)-\cos(2\pi s)}.
$$
Direct differentiation makes $\partial_y\log K_y(s)$ strictly increasing in $|s|$ up to $1/2$. Its mean under $K_y(s)\,ds$ is zero. Its covariance with $|\sin\pi s|^p$ is strictly positive, as seen by integrating the product of differences against two independent copies. This proves the asserted sign.

## Signs of the derivative arguments

Suppose $p<m+1$, equivalently $l<\beta_p$. On $D_{p,m}$ define a continuous function by the following two expressions,
$$
 B(w)=\begin{cases}
 \arg Z_p'(w),&u\le\beta_p,\\
 \arg Z_p'(w)+\arg(w_p^0)'((w_p^0)^{-1}(w)),&u>\beta_p .
 \end{cases}
$$
The right expression is defined by the domain identity and uses the sum of two arguments in $(-\pi/2,\pi/2)$. It is the corresponding continuous argument of $X_p'$ in the model coordinate. The interface inside the domain is the image of $-1/2+iy$ under $w_p^0$. On it the added argument vanishes, and the right horizontal derivative minus the left one is
$$
 -\partial_v\log|(w_p^0)'((w_p^0)^{-1}(w))|
 =-B_p''(y)/B_p'(y)^2>0
$$
by the Cauchy-Riemann equations. Thus the distributional Laplacian is a positive measure on the interface. The function is subharmonic.

On the left boundary $Z_p'>0$. Any finite lower arc to the left of the interface has argument $u-\kappa<0$. On the right the argument is zero by reflection of $X_p$ across $t>-1/2$, including at the finite corners there. Since the chosen sum is in $(-\pi,\pi)$ it tends to zero when the product tends to a positive real number. Only the lower endpoint $w_*$ of the interface for $p<1$ may be exceptional. To control it and infinity choose $w_e$ outside the closure at distance at least one, and add to $B$
$$
 \epsilon\log\frac{|w-w_*|}{C|w-w_e|^2},\qquad C\ge1+|w_e-w_*|.
$$
This is nonpositive and tends to negative infinity at both exceptional ends. In the absence of $w_*$ subtract $\epsilon\log|w-w_e|$. The maximum principle and then $\epsilon\downarrow0$ give $B\le0$. The strict jump excludes constancy. Thus $\arg Z_p'<0$ on the left part, and
$$
 \arg X_p'(t)<0\qquad(\Re t>-1/2,\ \Im t>0).
$$
In particular $\partial_v\Re Z_p>0$ in the left part and along $\kappa+iv$ for $v>0$, the latter by using $t=iy$ where the periodic derivative is positive real.

For $p>m+1$ we have $\beta_p<l<0$. On the periodic image let $A_0=\arg((w_p^0)^{-1})'$. This bounded harmonic function is zero on the symmetry lines $u=\beta_p,\kappa$ and equals $u-\kappa<0$ on the finite lower arc between them. The same barrier and the strict maximum principle give $A_0<0$ between the lines. In the actual image $B=\arg Z_p'-A_0$ is harmonic by the domain identity. Its left boundary value is $-A_0>0$, and the other finite boundary values vanish. By the minimum principle with the same barrier we have
$$
 \arg X_p'(t)>0\qquad(t\in\mathcal T_p).
$$
For $p=m+1$ the two images agree to the right of their common line $l=\beta_p$. The last difference has zero boundary values and is identically zero by the two barriers. Consequently $X_p'$ is constant positive by analyticity. Normalization and reflection give $X_p(t)=t+1/2$. The roots are $j$ and the even product gives $F(z)=\sin(\pi z)/(\pi z)$.

## Comparison of two exponents

Fix $0<p<q$ and use their common weight parameter. On $\mathcal T_q\subset\mathcal T_p$ consider
$$
 D(t)=\Re(X_p(t)-X_q(t)).
$$
At infinity its limit is $(m+1)(1/p-1/q)/2>0$. On the left boundary inside the upper half-plane, $u_q^0=l$ gives $\Re X_q=0$, hence $D\ge0$. At any real point $t>-1/2$ both maps have real reflection. A global nonpositive minimum there would become an interior minimum after even reflection of the real parts, impossible by the positive limit at infinity and connectedness. The domain is connected because each horizontal section is a rightward half-line containing the positive real coordinates.

If $q\ge m+1$, the domain is contained in $\Re t>-1/2$. At any accessible endpoint $-1/2$ the periodic height tends to negative infinity and the horizontal cluster values on approach within the domain lie in $[l,0]$. Thus $\Re X_q\to0$ by the central channel of the actual map. This proves $D>0$ in this case, including the reflected real points.

For $q<m+1$ use a second harmonic function
$$
 A(w)=\Re(Z_p(w)-Z_q(w))
$$
on the common region $E$ of the actual domains with $l<u<\kappa$. In that region the only finite lower boundary is the same curve $v=\log\sin u$ for $0<u<\kappa$. The left boundary has $A=0$. Reflection across the common curve excludes a global negative minimum there. Indeed in a local analytic parameter the two inverses are both real on the boundary, so their real difference reflects evenly. At the lower infinite end $A\to0$, while its upper limit inferior is nonnegative by the uniform normalization.

At the right interface of $E$ write $v=V_p(y)$, $y\ge0$. Since $V_q(y)\ge V_p(y)$ and $\Re Z_q$ is nondecreasing vertically there,
$$
 A(\kappa+iV_p(y))\ge D(iy).
$$
This transfers any common negative minimum on that edge to an interior or reflected point of the model.

Conversely consider real $t\le-1/2$ where the two periodic images $w_j=w_j^0(t)$, $j=p,q$, have finite limits. At $\Re w_q=l$ we have $D\ge0$. Otherwise at an accessible point with $\Re w_q>l$ the phase comparisons give
$$
 l<\Re w_q\le\Re w_p\le\beta_p,\qquad \Im w_q\le\Im w_p .
$$
Both points lie in the closure of $E$. Move vertically from $w_q$ to height $\Im w_p$ and then horizontally to $w_p$. The path stays in the closure because $\log\sin u$ increases for $0<u<\kappa$. Along this path $\Re Z_p$ is nondecreasing by the left argument sign and $\Re Z_p'>0$. Thus $D(t)\ge A(w_q)$, transferring a common negative minimum to an interior or reflected point of $E$ away from its right interface. When $q<1$ the same argument applies at finite half-integer corners by continuity. When $q\ge1$ there can be several accessible negative half-integer channels if $l$ is far to the left. Each has height tending to negative infinity and horizontal cluster values in $[l,0]$ on approach from $\mathcal T_q$. Then $\Re X_q\to0$ and the lower limit of $D$ is nonnegative.

A negative joint infimum would be attained at a finite point by these endpoint limits and continuity elsewhere. The two interface comparisons and reflection exclude every possible such point. Hence $D\ge0$ and strict positivity follows from the strong minimum principle, also at real $t>-1/2$. Substituting $t=j-1/2$ proves strict decrease of every positive zero with the exponent. This two-parameter comparison does not require differentiability of a moving zero.

## Curvature and spacing

Set $\varepsilon=\operatorname{sgn}(m+1-p)$ and assume $\varepsilon\ne0$. The harmonic function $\arg X_p'$ vanishes on the reflected real interval. At each $t>-1/2$ there is an upper half-disk in the comparison domain. By the strict signs above, Hopf's lemma and the Cauchy-Riemann equations give
$$
 \frac{X_p''(t)}{X_p'(t)}
 =\partial_y\arg X_p'(t+iy)\big|_{y=0},\qquad
 \varepsilon X_p''(t)<0 .
$$
Thus $X_p'$ is strictly monotone and its limit is 1 by the asymptotic for $X_p$. In particular $\varepsilon(X_p'-1)>0$. Integrate over successive unit intervals to obtain the directions and monotonicity of the gaps. Integrating from $-1/2$ to $j-1/2$ and using the left endpoint value gives $\varepsilon(\tau_j-j)>0$. The strictly monotone difference $X_p(t)-t$ tends to $c$, giving $\varepsilon(j+d-\tau_j)>0$.

Write $b_0(y)=\Re X_p(iy)$ for $y\ge0$. Since $b_0'=-\Im X_p'(iy)$ and the lifted argument lies in $(-\pi,\pi)$, $d\mu=\varepsilon\,db_0$ is a finite positive measure charging every open subinterval of $(0,\infty)$. Integration by parts in the Poisson formula yields
$$
 \begin{aligned}
 X_p(x)&=x+c-\frac{2\varepsilon}{\pi}\int_0^\infty\arctan(y/x)\,d\mu(y),\\
 \varepsilon(X_p'(\sqrt s)-1)&=\frac2\pi\int_0^\infty\frac{y}{s+y^2}\,d\mu(y),\qquad x,s>0 .
 \end{aligned}
$$
The second expression is a Stieltjes function and its derivatives alternate strictly in sign.

## Varying the weight

Fix $p$ and let $0<m_1<m_2$. The second actual domain extends farther to the left with all the same boundary arcs on the right. The composition $H=Z_{p,m_2}\circ w_{p,m_1}$ maps the first quadrant into itself and has real reflection on the positive ray, including at its roots by the common corner or channel limits. Thus $H$ is analytic on the right half-plane with positive real part. The derivative and bounded-horizontal-coordinate estimates at the upper end give
$$
 H'(1+iy)\to1,\qquad \Re H(iy)\to(l_1-l_2)/P>0\qquad(y\to+\infty).
$$
Indeed $\Re w_{p,m_1}(1+iy)$ stays bounded by horizontal integration of its derivative. On the imaginary axis away from zero the real boundary values of $\Re H$ are strictly positive because the first symmetry line lies inside the second domain. They tend to zero at zero by the central channel behavior. The half-plane representation therefore consists of a nonnegative multiple of $\Re z$, the Poisson average of these bounded values and at most a nonnegative atom at zero. Both the Poisson term and any atom have vanishing gradient along $1+iy$ at infinity by the same interior estimate as before. Hence the linear coefficient is one. It follows that $H(x)>x$ for $x>0$. In particular $H(\tau_j(p,m_1-1))=\tau_j(p,m_2-1)$ proves strict increase with the weight exponent.

## Odd inverse powers and the sign of the first correction

Let $Y(z)=X_p(z-c)$ for sufficiently large $z$ in the right half-plane, using real reflection below. When $\Re(z-c)$ is bounded and the imaginary part large, the full inverse $Z_p$ extends the definition across its symmetry line because the actual full image contains the high half-plane. The preceding normalization gives bounded real part for $Y-z$ throughout this exterior region. Since $\Re w_p^0(-c+iy)=l+O(e^{-2\pi y})$ and the inverse derivative stays bounded there, $r(y)=\Re Y(iy)$ is even and $O(e^{-2\pi|y|})$ at infinity. For sufficiently large $T$ set
$$
 C(z)=\frac1\pi\int_{|y|>T}\frac{r(y)}{z-iy}\,dy
 =\frac{2z}\pi\int_T^\infty\frac{r(y)}{z^2+y^2}\,dy .
$$
Its real part is bounded and has boundary values $r$ for $|y|>T$. Local continuity of the Cauchy boundary values follows by subtracting the density at the point, since $r$ is locally analytic there. Now $Y-z-C$ is purely imaginary on the exterior part of the imaginary axis and extends by reflection to the exterior of a disk. It is real symmetric and odd with bounded real part, hence removable at infinity. For the latter assertion, exponentiate the function and its negative, remove both bounded singularities and take a local logarithm.

This gives a convergent odd Laurent expansion for the reflected remainder. Along the positive real axis a finite geometric expansion of the kernel of $C$ gives odd inverse powers to every order with remainder bounded by a finite even moment of $|r|$. Therefore $Y(x)-x$ has an all-order expansion in odd inverse powers. By the positive representation and monotone convergence,
$$
 \lim_{x\to\infty}x\varepsilon(x+c-X_p(x))
 =\frac2\pi\int_0^\infty y\,d\mu(y)=B>0.
$$
Finiteness follows from the just-proved expansion, and strict positivity holds for noncritical parameters. Evaluating $Y(j+d)=\tau_j$ and differencing proves
$$
 \begin{aligned}
 \tau_j&=j+d-\frac{\varepsilon B}{j+d}+O_{p,m}(j^{-3}),\\
 \tau_{j+1}-\tau_j&=1+\frac{\varepsilon B}{(j+d)^2}+O_{p,m}(j^{-3}).
 \end{aligned}
$$
Only the reflected remainder was asserted to have a convergent series. The expansion of the full composition is asymptotic.

## Appendix on the weighted extremal map

The map used above follows from the first variation in [companion note PC-ESP-01-A233](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A233/paper.md). We include the construction, the limiting geometry and the uniqueness argument.

For the unweighted case, [Brevig, Chirre, Ortega-Cerda and Seip](https://arxiv.org/pdf/2210.13922#page=4) establish real zeros and local count bounds. [Ortega-Cerda, Radchenko and Seip, Theorems 1.1 and 1.2](https://arxiv.org/pdf/2612.21879#page=2) prove uniqueness, evenness and the derivative inequality by conformal methods. Their work also proves simplicity for all positive exponents. We make no claim of priority for these conclusions or for use of a conformal map.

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

## Attribution within the study

**A244 and A245.** The fixed-weight argument precedes motion in the weight and the spacing law in A245. The sign analysis includes negative half-integer channels.

## Related material

These articles in the same volume share arguments or background with this study.

- [A233 · A direct first variation and conformal uniqueness for power weights](https://github.com/yangyangguang1991-tech/extremal-and-structural-problems-01/blob/main/articles/PC-ESP-01-A233/paper.md)
